"""Sharp directed guards on infinite words and on both sides of the fixed digit 3."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from families import H, FAMILIES, ROOTS, REF, EXACT

HERE = Path(__file__).resolve().parent
WIDTH = HERE.parent/"2026-12-20-width"
sys.path.insert(0,str(HERE.parent/"2026-12-29-paths"))
from reader import G, best, bounds, compare

sys.path.insert(0,str(WIDTH))
from maxima import expression


def language(bans):
    """Automaton of longest matched prefixes, trimmed in both directions."""
    bans = set(bans)
    assert bans and all(w and set(w)<=set("123") and "3" in w for w in bans)
    pref = {w[:k] for w in bans for k in range(len(w))}
    rows = {}
    for s in pref:
        if any(w in s for w in bans):
            continue
        row = {}
        for d in "123":
            u = s+d
            if any(u.endswith(w) for w in bans):
                continue
            row[d] = next(u[k:] for k in range(len(u)+1) if u[k:] in pref)
        rows[s] = row
    live = set(rows)
    while True:
        ends = {t for s in live for t in rows[s].values()}
        nxt = {s for s in live & ends if live.intersection(rows[s].values())}
        if nxt==live:
            break
        live = nxt
    return {s:{d:t for d,t in rows[s].items() if t in live} for s in sorted(live)}


def paths(g):
    out = defaultdict(list)
    for x,row in g.items():
        for d,y in row.items():
            out[0,x].append((d,(0,y)))
            out[1,y].append((d,(1,x)))
    assert len(out)==2*len(g)
    return out


def prepare(g,arcs):
    """Start a stem after a left-infinite string of twos."""
    anchor, = [s for s,row in g.items() if row.get("2")==s]
    assert not anchor.strip("2")
    def reach(d):
        dist = {anchor:0}
        todo = [anchor]
        for v in todo:
            for _,(_,j) in arcs[d,v]:
                if j not in dist:
                    dist[j] = dist[v]+1
                    todo.append(j)
        assert dist.keys()==g.keys()
        return max(dist.values())
    outward = reach(0)
    pad = reach(1)
    def read(w):
        v = anchor
        for d in w:
            v = g[v][d]
        return v
    return read,pad,outward


def arms(g,arcs):
    # Both continuations are unconstrained beyond the matched 3 edge.
    for i,row in g.items():
        if "3" in row:
            yield best(arcs,[(1,i)]),best(arcs,[(0,row["3"])])


def starts(arcs,read,crossed=None):
    def chain(w,end):
        nonlocal tag
        for c in reversed(w):
            tag += 1
            arcs[tag].append((c,end))
            end = tag
        return end
    tag = 0
    fixed = []
    for u,v in ROOTS:
        for a,b in ((u,v),(v,u)):
            i,j = read(a),read(b)
            after = (0,j)
            # While reading a past, crossing the mark is optional.
            # For a backwards path, entering b has consumed the central 3.
            boundary = tag
            right = chain(b,after)
            if crossed is not None:
                crossed.update(range(boundary+1,tag+1))
            suffix = chain(a[::-1][1:]+"3",right)
            arcs[1,i].append((a[-1],suffix))
            for k,c in enumerate(a):
                if c=="3":
                    inward = chain(a[:k][::-1]+"3"+b,after)
                    forward = chain(a[k+1:],(0,i))
                    fixed.append((best(arcs,[inward]),best(arcs,[forward])))
    return fixed


@lru_cache(maxsize=2048)
def outer(arm):
    return G.q.enclosure(tuple(list(map(int,s)) for s in arm))


def bracket(pair):
    (l,h),(a,b) = map(outer,pair)
    return 3+l+a,3+h+b


def equivalent(pair,ref):
    return any(all(compare(x,y)==0 for x,y in zip(pair,p)) for p in (ref,ref[::-1]))


def evaluate(pairs,ref):
    lo,hi = bracket(ref)
    count,ties,runner = 0,0,F(0)
    for pair in pairs:
        count += 1
        u,v = bracket(pair)
        if v>=lo:
            assert equivalent(pair,ref), (pair,ref)
            ties += 1
        else:
            runner = max(runner,v)
    return dict(tests=count,ties=ties,other_upper=G.q.decimal_bound(runner,22,True))


def guard(key,words):
    g = language(words)
    arcs = paths(g)
    read,pad,length = prepare(g,arcs)
    ref = REF[key]
    base = evaluate(arms(g,arcs),ref)
    assert base["ties"]>0
    fixed = evaluate(starts(arcs,read),ref)
    upper = evaluate(arms(g,arcs),ref)
    assert upper["ties"]>0 and fixed["ties"]==0
    assert fixed["tests"]==sum((u+v).count("3") for u,v in ROOTS)
    return dict(vertices=len(g),edges=sum(map(len,g.values())),to_twos=pad,from_twos=length,
                bilateral=base,after_stem=upper,in_stem=fixed)


def inputs():
    assert len(ROOTS)==len(set(ROOTS))==20
    assert sorted(H)==sorted(json.loads((WIDTH/"hazel.json").read_text())["bans"])
    data = {}
    for key,ref in REF.items():
        (x,p),(y,q) = ref
        assert expression([x,y],[p,q])==EXACT[key]
        l,h = bounds(*ref)
        assert F("4.3")<l<=h<F("4.312") and (l,h)==bracket(ref)
        data[key] = dict(tails=ref,exact=EXACT[key],lower=G.q.decimal_bound(l,48),
                         upper=G.q.decimal_bound(h,48,True))
    return data


def check():
    data = inputs()
    for key,(base,initial,largest) in FAMILIES.items():
        data[key]["models"] = {name:guard(key,base+tuple(filter(bool,w)))
                               for name,w in {key:initial,**largest}.items()}
    return data


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
