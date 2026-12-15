"""Rational enclosures for gaps of the single five-ban entry and their witnesses."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
GUARD = HERE.parent / "2026-12-04-finite-guard"
ROOT = ("12211", "11132")
FIVE = set("111312 1313 213111 21312 3131".split())
RIDGE = set(json.loads((HERE.parent/"2026-12-15-wide-step"/"ridge.json").read_text())["bans"])
J = Q(1,4), Q(4,5)
ONE = (Q(1), Q(1))


def add(x,y):
    return x[0]+y[0], x[1]+y[1]


def sub(x,y):
    return x[0]-y[1], x[1]-y[0]


def mul(x,y):
    assert min(*x,*y) >= 0
    return x[0]*y[0], x[1]*y[1]


def div(x,y):
    assert y[0] > 0
    return mul(x,(1/y[1],1/y[0]))


def decimal(x, digits=14):
    scale = 10**digits
    k = x[0]*scale//1
    assert Q(k,scale) < x[0] <= x[1] < Q(k+1,scale)
    return f"{k//scale}.{k%scale:0{digits}d}"


def legal(w,bans=FIVE):
    return all(b not in w for b in bans)


def cf(w):
    lo,hi = J
    for d in map(int,w[::-1]):
        lo,hi = 1/(d+hi),1/(d+lo)
    return lo,hi


def children(w,upper=False):
    assert legal(w)
    order = "123" if (len(w)%2) != upper else "321"
    return [w+d for d in order if legal(w+d)]


def greedy(w,upper=False,depth=56):
    for _ in range(depth):
        w = children(w,upper)[0]
    return w


def arm_phase(arm,j):
    # After this prefix, the symbol four places back is the next digit.
    w = greedy(arm,False,j)
    period = w[-4:]
    assert greedy(w,False,4) == w+period and (w+period)[-5:] == w[-5:]
    r = cf(period[::-1]*14)
    base = cf(greedy(w)[len(w):])
    def offset(v,upper):
        t = cf(greedy(v,upper)[len(w):])
        return div(sub(base,t) if len(w)%2 else sub(t,base),add(ONE,mul(r,t)))
    first,*rest = children(w)
    previous = offset(first,True)
    ratios = []
    for v in rest:
        low,high = offset(v,False),offset(v,True)
        ratios.extend((div(low,previous),div(high,low)))
        previous = high
    return ratios


def rates(arm,index,trace):
    w = greedy(arm,False,index)
    block = w[-4:]
    a,b,c,d = 1,0,0,1
    for k in map(int,block):
        a,b,c,d = b,a+k*b,d,c+k*d
    assert a*d-b*c == 1 and a+d == trace
    assert children(w) == [w+i for i in "321"]
    phases = {j:arm_phase(arm,j) for j in range(12,16)}
    p = phases[index][0]
    assert all(z[1]<(Q("2.506") if arm==ROOT[0] else p[0]) for j,l in phases.items() for i,z in enumerate(l)
               if (j,i)!=(index,0))
    return p,dict(prefix=w,block=block,trace=trace,
                  ratios={j:[decimal(z,10) for z in l] for j,l in phases.items()},
                  max_floor=decimal(p))


def finite_gap(upper,js):
    # In distance from the selected corner the gap is (sum A, min B).
    end,inner,outer = (Q(3),Q(3)),[],[]
    for arm,j in zip(ROOT,js):
        base = cf(greedy(arm,upper))
        end = add(end,base)
        child,second,*_ = children(greedy(arm,upper,j),upper)
        near = cf(greedy(child,not upper))
        far = cf(greedy(second,upper))
        dist = lambda x: sub(base,x) if upper else sub(x,base)
        inner.append(dist(near))
        outer.append(dist(far))
    a,b = add(*inner),tuple(map(min,zip(*outer)))
    assert 0<a[1]<b[0]
    l,h = (sub(end,b),sub(end,a)) if upper else (add(end,a),add(end,b))
    return dict(corner=decimal(end,17),lower=decimal(l,17),upper=decimal(h,17))


def puncture(w):
    # The next four symbols 3111 would stay on the original minimum.
    # Change them to 3123 and attach nine 2s, then an arbitrary binary tail.
    v = w+"3123"+"2"*9
    assert w.endswith("311131113111") and w[::-1].startswith("11131113")
    assert not len(w)%2 and greedy(w,False,4) == w+"3111"
    assert legal(v,RIDGE) and legal(v[:-9]+"2"*10,RIDGE)
    assert all(len(b)<=10 and "3" in b for b in RIDGE)
    assert legal(w) and legal(v[len(w)+1:])
    assert v[len(w)]=="3" and v[len(w)+1:].startswith("123222222")
    assert 3+cf("11131113")[1]+cf("123222222")[1]<Q("4.34")
    r = cf(w[-4:][::-1]*14)
    base = cf(greedy(w)[len(w):])
    right = cf(greedy(w+"2")[len(w):])
    changed = cf(v[len(w):])
    loss = div(sub(base,changed),add(ONE,mul(r,changed)))
    rise = div(sub(right,base),add(ONE,mul(r,right)))
    ratio = div(loss,rise)
    assert Q(".05")<ratio[0]<=ratio[1]<Q(".052")
    return dict(replacement=v[len(w):],loss_window=["0.050","0.052"])


def repair():
    # Positions -7 and 0 are marked for window tests. No other 3 sees both.
    arm = "1221113123"
    assert arm.startswith(ROOT[0]) and arm[:6][::-1]=="111221" and arm[6:]=="3123"
    assert legal(arm[:6]) and legal(arm[7:]) and not legal(arm)
    assert 3+cf("111221")[1]+cf("123")[1]<Q("4.34")
    assert all(not b.startswith(arm[i:]) and not arm[i:].startswith(b)
               for b in RIDGE for i in range(7))
    known = {0:"3", **{-i:k for i,k in enumerate(arm,1)},
             **{i:k for i,k in enumerate(ROOT[1],1)}}
    assert all(known[j]!="3" for j in range(-8,2) if j not in (-7,0))
    return arm,ROOT[1]


def restarts():
    # In outward order. The two flanks lie wholly inside one arm.
    inward,outward = "111311131","123222222"
    before = inward[::-1]
    marker = before+"3"+outward
    assert len(before)==len(outward)==9
    assert max(map(len,RIDGE))==10 and legal(marker,RIDGE)
    assert legal(before) and legal(outward) and not legal(marker)
    assert inward.startswith("11131113")
    assert Q(3)+cf(inward)[1]+cf(outward)[1]<Q("4.34")
    assert all(legal(w+"2"*9+"1"+before) for w in ROOT)
    # Two equal-length spacers support arbitrary concatenations.
    spacers = ["11","31"]
    assert all(legal(outward+s+before) for s in spacers)
    assert all(legal(outward+s+marker+t+before,RIDGE) for s,t in product(spacers,repeat=2))
    assert legal(outward+"1"+before)
    # The special first mark can also reach the new marker.
    left,right = "1221113123"+"2"*10, "1113213223"+"2"*10
    assert left.startswith(repair()[0]) and right.startswith(ROOT[1])
    assert legal(left[7:]+"1"+before) and legal(right+"1"+before)
    center = add(cf(left),cf(right))
    assert Q("1.34309765932405")<center[0]<=center[1]<Q("1.34309765932407")
    return dict(marker=marker,minimum_separation=19,spacers=spacers,
                example_spacing=len(marker)+len(spacers[0]),inside_gap=[left,right])


def guards():
    checks = []
    with tempfile.TemporaryDirectory() as tmp:
        js = (GUARD/"check-directed.mjs").read_text()
        assert js.count("1n<<60n")==1
        wide = Path(tmp)/"wide.mjs"
        wide.write_text(js.replace("1n<<60n","1n<<96n"))
        for pair,bans,cutoff,radius in [
            ("/".join(ROOT),FIVE,"4.34",8),
            ("111221/123",FIVE,"4.34",8),
            ("11131113/123222222",FIVE,"4.34",8),
            ("/".join(ROOT),RIDGE,"4.343461952988399153",30)]:
            args = str(Q(cutoff)),str(radius),pair,",".join(sorted(bans))
            a,b = [json.loads(subprocess.check_output([*cmd,*args])) for cmd in
                   ([sys.executable,"-B",GUARD/"finite-guard.py"],["node",wide])]
            for check in a,b:
                assert check["passed"] and check["root"] == pair.split("/")
                assert Q(check["threshold"])==Q(cutoff) and set(check["bans"])==bans
                assert check["radius"]==radius
                assert {z["position"] for z in check["near"]}==set(range(-radius,radius+1))-{0}
            pads = a["padding"]
            assert set(pads["pads"]) == {w[:i] for w in bans for i in range(len(w))}
            assert pads["pairs"]==len(pads["pads"])**2
            checks.append(dict(pair=pair,ceiling=cutoff,radius=radius,joins=pads["pairs"],
                               ordinary_visits=[a["bulk"]["cases"],b["bulk"]["visits"]]))
    return checks


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert all(J[0]<=1/(k+x)<=J[1] for k,x in product((1,2,3),J))
    assert cf("1")[0]>cf("2")[1] and cf("2")[0]>cf("3")[1]
    assert len(RIDGE)==17 and all(not legal(w) for w in RIDGE)
    assert max(map(len,FIVE))==6
    assert all(children(w[:i]) for w in FIVE for i in range(len(w)))
    assert all(greedy(arm,False,12)==arm+v for arm,v in
               zip(ROOT,("1311"*3,"1311"+"2313"*2)))
    p,left = rates(ROOT[0],13,13)
    q,right = rates(ROOT[1],15,38)
    R = div(mul(p,q),add(p,q))
    assert Q("1.614")<R[0] and R[1]<Q("1.615")
    assert add(div(sub(p,R),sub(p,ONE)),div(sub(q,R),sub(q,ONE)))[1]<R[0]
    P,S,D = Q("2.607"),Q("4.241"),Q("1.585")
    assert p[1]<P and q[1]<S
    assert (P-D)/(P-1)+(S-D)/(S-1)<D
    assert 1/D-1/S < 1/Q("2.506")
    assert S*(1/D-1/P)<Q("1.049") and P*(1/D-1/S)<Q("1.031")
    assert Q(".05")>Q(".049") and 1-Q(".052")*Q("1.031")>1/D
    print(json.dumps(dict(repaired_pair=repair(),restarts=restarts(),enlarged_ratio_bound=str(D),
                          left=left,right=right,sharp_ratio_floor=decimal(R),
                          lower_gap=finite_gap(False,(4,2)),upper_gap=finite_gap(True,(5,4)),
                          witness=puncture(left["prefix"]),guards=guards()),indent=2))


if __name__ == "__main__":
    main()
