"""Second traversal. Use affine half-spaces and the four evaluation formulas.

Reuses the one-step integer factors, but not regions.py or the cut recursion.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import gcd
from pathlib import Path
import json

from bounds import one_step
import planes as R
from planes import P, Q, G, Z, mul, add, sub, dot, S

MASKS,_ = R.load()
PRICE = one_step(11,50)
D = 10**12


def clip(cell, *constraints):
    hs,vs = cell
    for f in constraints:
        vals = [(v,dot(f,v)) for v in vs]
        if all(y>=0 for _,y in vals):
            continue
        if all(y<=0 for _,y in vals):
            return
        next_v = {v for v,y in vals if y>=0}
        for g,h in combinations(hs,2):
            x = R.meet(hs,g,h,f)
            if x:
                next_v.add(x)
        hs,vs = R.keep(hs+(f,),next_v)
    return hs,vs


def neg(x):
    return mul(-1,x)


def test(total,g,z,n,d):
    return sub(mul(d*d,z),mul(n,add(mul(d,total),mul(n,g))))


def walls(i,j,m):
    p,q,g,z = m
    h = add(p,q)
    r = add(mul(R.radii[i],q),mul(R.radii[j],p))
    return (sub(mul(500,q),mul(9,h)),sub(mul(500001,h),mul(1000000,q)),
            sub(r,mul(S,g)),add(r,mul(S,g)),
            test(h,g,z,-5000001,10000000),neg(test(h,g,z,5000001,10000000)))


def pieces(cell, state):
    i,j,s,m = state
    t = clip(cell,*walls(i,j,m))
    if not t:
        return
    p,q,g,z = m
    h = add(p,q)

    # Binary search splits, leaving the low angles as a separate piece.
    def segment(piece,lo,hi):
        if lo+1 < hi:
            mid = (lo+hi)//2
            f = sub(mul(S,q),mul(R.cuts[mid],h))
            left = clip(piece,neg(f))
            right = clip(piece,f)
            if left:
                yield from segment(left,lo,mid)
            if right:
                yield from segment(right,mid,hi)
            return
        if lo >= 0:
            for a,b in MASKS[i,j,s,lo]:
                u = clip(piece,neg(test(h,g,z,a-18,36)))
                if u:
                    yield u
                piece = clip(piece,test(h,g,z,b-18,36))
                if not piece:
                    return
        yield piece
    yield from segment(t,-1,12)


@lru_cache(None)
def step(i,j,s,d):
    return R.pull(i,j,s,str(d),"")


def compose(a,m):
    # a acts on (P+Q,Q,G,Z).
    x,y,g,z = m
    total = add(x,y)
    mat = tuple(add(add(mul(r,total),mul(t,y)),add(mul(u,g),mul(v,z)))
                for r,t,u,v in a)
    k = gcd(*(v for row in mat for v in row))
    return tuple(tuple(v//k for v in row) for row in mat)


def pay(node):
    i,j,s,_ = node
    if s<0:
        return 100
    if R.LABELS[i].endswith("3") and R.LABELS[j].endswith("3"):
        return 118
    if {R.LABELS[i],R.LABELS[j]} <= {"1","31"}:
        return 102
    return 100


@lru_cache(20000)
def moves(node):
    i,j,s,m = node
    options = []
    for d in (1,2,3):
        if any(v in R.LABELS[i]+str(d) for v in R.BANS):
            continue
        next_states = []
        for u,v,sign,a in step(i,j,s,d):
            w = u,v,sign,compose(a,m)
            next_states.append((w, PRICE[i][d-1]*pay(w), D*pay(node)))
        options.append(next_states)
    return options


def verify():
    stats = Counter()
    size = 0

    def visit(c,now,depth):
        nonlocal size
        if depth:
            size += 1
            assert size < 100000 and depth < 110
            stats["cases"] += 1
            stats["depth"] = max(stats["depth"],depth)
            stats["leaves"] = max(stats["leaves"],len(now))
            y = sum(cost for _,cost in now)
            if y<D:
                stats["cuts"] += 1
                stats["bound"] = max(stats["bound"],y)
                return

        node,w = max(now,key=lambda entry:entry[1])
        others = now.copy()
        others.remove((node,w))

        def choose(items,t,lst):
            if not items:
                if not lst:
                    return
                if not depth:
                    if len(lst)==1:
                        assert lst[0][1]<D
                        return
                    stats["forks"] += 1
                    stats["digits"] = max(stats["digits"],len(lst))
                    nonlocal size
                    size = 0
                visit(t,others+lst,depth+1)
                if not depth:
                    stats["max_cases"] = max(stats["max_cases"],size)
                return
            first,*rest = items
            choose(rest,t,lst)
            for u,a,b in first:
                charge = -((-w*a)//b)
                for new in pieces(t,u):
                    choose(rest,new,lst+[(u,charge)])

        choose(moves(node),c,[])

    for i in range(10):
        for j in range(10):
            m = P,Q,G,Z
            root = R.polytope(walls(i,j,m))
            for s in (-1,1):
                x = i,j,s,m
                for group in moves(x):
                    for _,a,b in group:
                        cost = -((-D*a)//b)
                        assert cost<D
                        stats["singleton"] = max(stats["singleton"],cost)
                for piece in pieces(root,x):
                    visit(piece,[(x,D)],0)
    return dict(stats)


if __name__ == "__main__":
    observed = verify()
    expected = json.loads(Path(__file__).with_name("result.json").read_text())
    print(json.dumps(observed,indent=2,sort_keys=True))
    assert observed == {k:v for k,v in expected.items()
                        if k not in ("chart","masks","units","exponent")}
