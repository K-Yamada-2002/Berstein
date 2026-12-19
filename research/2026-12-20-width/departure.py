"""Check a bounded departure strategy on the already closed hazel table."""
from __future__ import annotations

from fractions import Fraction as F
from hashlib import sha256
import json
import lzma
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from chart import Chart, UNIT, digits, cf_matrix, cf_outer
from span import connect
from verify import Binding, GUARD, HERE, PY, background, periodic, run


def cycle(c, word):
    # At a cut just after any three consecutive letters the ordinary state
    # is known. A restriction either ends the match or preserves a phase.
    assert word == "1323"
    phases = {}
    for j in range(4):
        u = (word*3)[j:j+4]
        states = set(range(c.n))
        for d in digits(u[:3]):
            states = {c.edges[i][d-1] for i in states if c.edges[i][d-1]>=0}
        i, = states
        k = (j+3)%4
        assert phases.setdefault(i,k)==k
        t = c.partial[i]
        if t>=0 and c.edges[t][int(u[3])-1]>=0:
            assert phases.setdefault(t,k)==k
    active = {}
    for i,k in sorted(phases.items()):
        d = int(word[k])
        available = [a for a,j in enumerate(c.edges[i],1) if j>=0]
        assert d == (max(available) if k%2 else min(available))
        assert phases[c.edges[i][d-1]]==(k+1)%4
        t = c.partial[i]
        if t>=0 and c.edges[t][d-1]>=0:
            assert phases[t]==k
        active[str(i)] = d
    return active


def windows(c,cfg,bind):
    pairs = [line.split("/") for line in (HERE/"hazel-span.txt").read_text().splitlines()]
    assert len(pairs)==807 and all(len(pair)==2 for pair in pairs)
    margin = F(1,10**12)
    def slack(c,pair,level,radius):
        args = level-margin,radius,"/".join(pair),",".join(c.bans)
        py = json.loads(run(*PY,GUARD/"finite-guard.py",*args))
        assert py["passed"] and py["root"]==pair and F(py["threshold"])==args[0]
        assert py["bans"]==list(c.bans) and py["radius"]==radius
        assert py["bulk"]["passed"]
        assert {p["position"] for p in py["near"] if p["passed"]}==set(range(-radius,radius+1))-{0}
        return [py["bulk"]["cases"]+sum(t["cases"] for t in py["near"])]
    proof = connect(bind,pairs,F(cfg["upper"]),F("4.52005"),cfg["guard_radius"],slack)
    assert proof["entry_sha256"]==json.loads((HERE/"hazel-span.json").read_text())["continuation"]["entry_sha256"]
    return dict(count=len(pairs), max_prefix=max(len(w) for p in pairs for w in p),
                visits=proof["visits"][0], margin=str(margin),
                top="4.52005",last_bound=proof["last_bound"])


def data(tmp):
    cfg=json.loads((HERE/"hazel.json").read_text())
    rec=json.loads((HERE/"verification.json").read_text())["hazel"]
    assert cfg["group"]=="23" and cfg["shape_parts"]==16 and cfg["depth"]==8
    c=Chart(tuple(cfg["bans"]),cfg["width"],cfg["grid"],cfg["scale"],
            split=tuple(cfg["split"]),group=cfg["group"])
    chart=tmp/"chart"
    c.write(chart,cfg["ratio_parts"])
    raw=(HERE/"hazel.txt.xz").read_bytes()
    assert sha256(raw).hexdigest()==cfg["sha256"]
    text=lzma.decompress(raw)
    fixed=tmp/"rows"
    fixed.write_bytes(text)
    assert sha256(chart.read_bytes()).hexdigest()==rec["chart_sha256"]
    assert sha256(text).hexdigest()==rec["rows_sha256"]
    assert rec["closure"]["failures"]==0 and rec["states"]==c.n
    bind=Binding(c,text.splitlines())
    return cfg,c,bind,chart,fixed


def run_bound(c,bind,cfg,stats):
    layers=stats["layers"]
    assert stats["active"]==cycle(c,cfg["period"]) and layers
    assert stats["rows"]==422352 and stats["atoms"]==76932800
    assert layers[-1]["missing"]==layers[-1]["incomplete"]==0
    for j,t in enumerate(layers,1):
        assert t["layer"]==j and 1<=t["digits"]<=min(8,2*j+2)
    assert stats["weighted"] in (0,1)
    budget=(2*len(layers)+2 if stats["weighted"] else sum(t["digits"] for t in layers))
    # Start immediately before the move which appends the third letter.
    # At most its own eight digits and two whole turns are needed.
    total=8+2*max(8,budget)
    c0=F(bind.cuts[0],UNIT)
    smallest=min(t[2]-t[1] for t in c.ends)
    largest=max(t[3]-t[0] for t in c.ends)
    assert 0<smallest<=largest and 0<c0<1
    def q(w):
        return cf_matrix(digits(w))[2]
    p=cfg["period"]
    assert p[::-1] in p+p and "22" not in p+p
    def compatible(n):
        shortest=min(q((p*(n//4+2))[j:j+n]) for j in range(4))
        return c0*shortest*smallest <= 8*largest*q("3"*(total-n))
    n=max(j for j in range(total+1) if compatible(j))
    # For the actual tails the first two periodic letters are 23.
    # Immediately before reading the 3 the 2 either belongs to that
    # very move or is the last symbol already written.
    after_two={row[1] for row in c.edges if row[1]>=0}
    assert {c.edges[i][2] for i in after_two}=={30}
    after_two |= {c.partial[i] for i in after_two if c.partial[i]>=0}
    assert {c.edges[i][2] for i in after_two}=={30}
    narrow=min(c.ends[i][2]-c.ends[i][1] for i in after_two)
    assert all(t[3]*5<=4*UNIT for t in c.ends)
    def refined(j):
        shortest=min(q((p*(j//4+2))[i:i+j]) for i in range(4))
        return ((c0*shortest)**2 * narrow * smallest
                <= (2*F(9,5)**2*largest*q("3"*(total-j)))**2)
    m=max(j for j in range(total+1) if refined(j))
    roots=[w for pair in cfg["roots"] for w in pair]
    suffix=max(j for w in roots for j in range(len(w)+1) if w[len(w)-j:] in p*(len(w)+1))
    return dict(turn_budget=budget,total_budget=total,matched=n,entry_suffix=suffix,
                arm=suffix+2+n,after_two=m,from_23=max(n,1+m))


def loss(c,bind,cfg,bounds):
    # Previous ordinary-window checks and roots, with their exact lower guard.
    from verify import guards
    samples=periodic(c,cfg)
    assert background(cfg)==[13369,-452,10,2769]
    guard=F(cfg["lower"])-F(1,10**18)
    assert cfg["radius"]==9 and cfg["stems"]==["11231323","1211231323"]
    bind.chain(cfg["roots"],guard,F(cfg["upper"]))
    tests=guards(c,cfg,cfg["roots"])
    args=guard,9,"/".join(cfg["roots"][0]),",".join(c.bans)
    pads=json.loads(run(*PY,GUARD/"finite-guard.py",*args,status=1))["padding"]
    length=max(map(len,pads["pads"].values()))
    assert pads["separator"]>=2 and all(t["joins"]==pads["pairs"] for t in tests)
    assert pads["separator"]>=9 and length<=2
    assert all("22" not in w[:9] for w in samples)
    # Cut after a triple outside this cycle. The pairs in the cycle are
    # distinct, so a run of compatible overlapping triples follows the cycle.
    p=cfg["period"]
    assert len({(p+p)[j:j+2] for j in range(4)})==4
    longest=max(bounds["arm"],2+length+1)
    # The longer transient has four digits. For a rival in a saved arm
    # the outward side starts beyond the entrance and cannot cross 22.
    common=4+max(bounds["from_23"],2+length+1)
    gaps=[]
    for u,pre in zip(cfg["stems"],("11","1211")):
        w=u+cfg["period"]*(common+2)
        assert w[:common+5]==(pre+"2313"*(common+2))[:common+5]
        _,_,q,r=cf_matrix(digits(w[:common]))
        gaps.append(F(1,32*(q+r)**2))
    assert min(F(1,d+F(4,5))-F(1,d+1+F(1,4)) for d in (1,2))>F(1,32)
    b=3+sum(cf_outer(digits(w))[0] for w in samples)
    radius=min(min(gaps),b-guard,b-F("4.3118997824499431354047"),F(1,10**12))
    assert radius>0
    power=1
    while 4*F(1,10**power)>radius:
        power+=1
    return dict(roots=len(tests),joins=pads["pairs"],pad=length,between_marks=longest,
                common_prefix=common,epsilon_power=power)


def main():
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    with TemporaryDirectory() as temp:
        tmp=Path(temp)
        cfg,c,bind,chart,fixed=data(tmp)
        binary=tmp/"game"
        run(os.environ.get("CXX","c++"),"-O3","-std=c++17",HERE/"escape.cpp","-o",binary)
        stats=json.loads(run(binary,chart,fixed,1,4))
        bounds=run_bound(c,bind,cfg,stats)
        result=dict(strategy=stats,bounds=bounds,loss=loss(c,bind,cfg,bounds),
                    extension=windows(c,cfg,bind))
        print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
