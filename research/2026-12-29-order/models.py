"""Short high words, suffix presentations and competing shifts."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys
import json
from hashlib import sha256

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-rational-variation"))
import polynomial as poly

if not __debug__:
    raise SystemExit("enable assertions")

poly.terms = lru_cache(None)(poly.terms)
Q = F("4.1")
BELOW = F("4.09999")
CUT = {
    1:"3",
    2:"13 31",
    3:"213 312 313",
    4:"2132 2312",
    5:"12132 23121",
    6:"121321 123121",
    7:"1123121 1213211 1231212 1231213 2121321 3121321",
    8:"11123121 11213211 11231211 12132111 21213212 21231212 21231213 31213212",
    9:"112312112 121231213 211123121 211213211 212132122 212132123 "
      "212312133 221231212 312132121 313311213 321231212 331213212",
    "S":"112312112 121231213 121321112 211123121 211213211 212132122 "
        "212132123 212312133 221231212 312132121 321231212 331213212"
}


@lru_cache(None)
def hull(w):
    if not w:
        return F(263,1000),F(792,1000)
    a,b = hull(w[1:])
    return 1/(int(w[0])+b),1/(int(w[0])+a)


def shrink(u,v,t):
    # All emitted factors have certified excess over the cap.
    for x in range(len(u)+1):
        for y in range(len(v)+1):
            if 3+hull(u[:x])[0]+hull(v[:y])[0]>t:
                yield u[:x][::-1]+"3"+v[:y]
                break


@lru_cache(None)
def bad(t):
    a,b = hull("")
    assert 1/(3+b)>=a and 1/(1+a)<=b
    found = set()

    def visit(u,v):
        c,d = hull(u)
        e,f = hull(v)
        if 3+c+e>t:
            found.update(shrink(u,v,t))
        elif 3+d+f>t and 1+len(u)+len(v)<16:
            for z in "123":
                if d-c>=f-e:
                    visit(u+z,v)
                else:
                    visit(u,v+z)

    visit("","")
    ans = []
    for w in sorted(found|{v[::-1] for v in found},key=lambda w:(len(w),w)):
        if not any(v in w for v in ans):
            assert any(3+hull(w[:k][::-1])[0]+hull(w[k+1:])[0]>t
                       for k,z in enumerate(w) if z=="3")
            ans.append(w)
    return tuple(ans)


def forced(n,t=Q):
    return frozenset(w for w in bad(t) if len(w)<=n)


def choice(key,t=Q):
    n = 9 if key=="S" else key
    plus = frozenset(CUT[key].split())
    assert all(len(w)==n for w in plus)
    return forced(n,t)|plus


def reverse(bans):
    return frozenset(x[::-1] for x in bans)


def graph(bans):
    rows = poly.language(bans)
    labels = [0]*len(rows)
    while True:
        table,new = {},[]
        for row in rows:
            r = tuple(labels[j] if j>=0 else -1 for j in row)
            new.append(table.setdefault(r,len(table)))
        if labels==new:
            return list(table)
        labels = new


def image(rows,starts,d):
    return {j for i in starts if (j:=rows[i][int(d)-1])>=0}


def admits(rows,w):
    u = set(range(len(rows)))
    for d in w:
        u = image(rows,u,d)
    return bool(u)


def minimal(rows):
    live = set(range(len(rows)))
    todo = [("",live,live)]
    out = []
    for w,a,b in todo:
        assert len(w)<13
        for d in "123":
            x = image(rows,a,d)
            y = image(rows,b,d) if w else live
            assert x<=y
            if x!=y:
                if x:
                    todo.append((w+d,x,y))
                else:
                    out.append(w+d)
    return out


def paths(rows):
    arcs = {i:[] for i in range(-len(rows),len(rows))}
    for i,row in enumerate(rows):
        for d,j in enumerate(row,1):
            if j>=0:
                arcs[i].append((d,j))
                arcs[~j].append((d,~i))

    @lru_cache(None)
    def largest(v):
        S = {v}
        w = ""
        for k in range(64):
            d = (max if k%2 else min)(c for x in S for c,j in arcs[x])
            S = {j for x in S for c,j in arcs[x] if c==d}
            w += str(d)
        return w

    for i,row in enumerate(rows):
        for d,j in enumerate(row,1):
            if j>=0:
                u,v = largest(~i),largest(j)
                a,b = hull(u)
                c,e = hull(v)
                yield d+a+c,d+b+e,d,u,v


def connected(rows):
    assert rows
    for reverse_direction in (False,True):
        old = set()
        seen = {0}
        while seen!=old:
            old = seen
            seen = old|{(i if reverse_direction else j)
                        for i,r in enumerate(rows) for j in r
                        if j>=0 and (j if reverse_direction else i) in old}
        assert len(seen)==len(rows)
