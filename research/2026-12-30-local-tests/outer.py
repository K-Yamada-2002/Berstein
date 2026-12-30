"""Outer restrictions at 4.128 and separation using only two forbidden words."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-30-overhang"))
from models import words
from ties import (Z, PAIRS, BLOCK, UNIT, matrix, act, conjugate, multiply, model,
                  follow)


CUTS = ("31*1","21*1","132*12","232*123")
LIMIT = F(4128,1000)
BOUND = ("3131","333132")
J = F(1,4),F(4,5)


def raw(w):
    lo,hi = J
    for c in w[::-1]:
        lo,hi = 1/(int(c)+hi),1/(int(c)+lo)
    return lo,hi


def outer():
    tests = []
    banned = []
    for pattern in CUTS:
        u,v = pattern.split("*")
        tests.append(3+raw(u[::-1])[0]+raw(v)[0])
        s = u+"3"+v
        banned.extend((s,s[::-1]))
    assert min(tests)>LIMIT

    def least(w):
        return min((raw(x)[0],x) for y in product("123",repeat=7-len(w))
                   for x in [w+"".join(y)] if not any(v in "3"+x for v in banned))
    x,a = least("1333")
    y,b = least("2")
    assert 3+x+y>LIMIT
    return dict(direct=list(map(str,tests)),arms=[a,b],height=str(3+x+y))


@lru_cache(None)
def interval(w):
    t = multiply(Z,matrix(w))
    a,b = sorted(act(t,x) for x in J)
    return a.floor(),b.floor()+1


def isolation(u,v):
    p = (conjugate(u)[0]+conjugate(v)[0]).floor()
    seen = set()
    dist = []
    visits = 0

    def walk(x,y):
        nonlocal visits
        visits += 1
        a,b = interval(x)
        l,h = interval(y)
        gap = max(a+l-p-1,p-b-h)
        if gap>UNIT//10**12:
            dist.append(gap)
            return
        for s,t in ((u,v),(v,u)):
            if x.startswith(s) and y.startswith(t):
                seen.add((s,t))
                return
        assert len(x)+len(y)<48
        if b-a>=h-l:
            for digit in "123":
                if not ("33"+x+digit).endswith(BOUND):
                    walk(x+digit,y)
        else:
            for digit in "123":
                if not ("33"+y+digit).endswith(BOUND):
                    walk(x,y+digit)
    walk("","")
    assert seen=={(u,v),(v,u)}
    return dict(nodes=visits,discarded=len(dist),distance=str(F(min(dist),UNIT)))


def main():
    c,i = model("cp35")
    assert {"131","3132"}<=set(words("cp35")) and c.memory<=10
    assert Z[0]>2*Z[2]  # inverse has no pole on [0,2]
    assert all(follow(c,i,w)==i for w in (BLOCK,*PAIRS[0],*PAIRS[2],"2"*18+"33"))
    assert all(w.endswith("33") for w in (BLOCK,*PAIRS[0],*PAIRS[2]))
    assert min(act(Z,x) for x in J)>-1 and max(act(Z,x) for x in J)<2
    a,_ = interval(BLOCK)
    # At the fourth digit the two forbidden factors force 3.
    assert a<=0 and all(("33"+BLOCK[:3]+d).endswith(BOUND) for d in "12")
    return dict(outer=outer(),rows={k+1:isolation(*PAIRS[k]) for k in (0,2)})


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(main(),indent=2))
