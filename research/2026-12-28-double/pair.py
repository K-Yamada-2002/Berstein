"""Simultaneous continued fractions. Generalize theory/verified/check-full-fiber.py.

Default input is the list of 39 strings. No graph input.
The convention in a pair of words is (Y, X), with Y = m(X).
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
J = (F(2637,10000), F(3957,5000))
FULL = frozenset(json.loads(
    (HERE.parent / "2026-11-24-near-4p1/necessary-complete.json").read_text()))
ALPHABET = "123"
LOW, HIGH = F(41,10), F("4.10026")
assert len(FULL)==39 and FULL=={w[::-1] for w in FULL}


def digit(k):
    return (0,1,1,int(k))


def mul(a,b):
    return tuple(a[2*i]*b[j]+a[2*i+1]*b[2+j] for i in range(2) for j in range(2))


def inv(m):
    a,b,c,d = m
    return d,-b,-c,a


def det(m):
    a,b,c,d = m
    return a*d-b*c


def act(m,x):
    a,b,c,d = m
    return (a*x+b)/(c*x+d)


def norm(m):
    assert abs(det(m))==100 and gcd(*m)==1
    return m if next(t for t in m if t)>0 else tuple(-x for x in m)


@lru_cache(None)
def matrix(w):
    if not w:
        return (1,0,0,1)
    return mul(matrix(w[:-1]),digit(w[-1]))


@lru_cache(None)
def hull(w):
    return tuple(sorted(act(matrix(w),x) for x in J))


def window(w,j):
    assert w[j]=="3"
    return tuple(3+a+b for a,b in zip(hull(w[:j][::-1]),hull(w[j+1:])))


def peak(w):
    return max((window(w,j)[0],j) for j,k in enumerate(w) if k=="3")


assert all(J[0]<=hull(k)[0]<hull(k)[1]<=J[1] for k in ALPHABET)
assert min(peak(w)[0] for w in FULL)>F("4.10001")


@lru_cache(None)
def candidates():
    """Both X,Y and the two past fractions belong to [1/4,4/5]."""
    def intersects(a,b,c,d):
        if gcd(a,b,c,d)!=1:
            return False
        ends = 20*d+5*c, 20*d+16*c
        if max(ends)<100 or min(ends)>400:
            return False
        corners = list(product(((1,4),(4,5)),repeat=2))
        f = [c*i*j-a*i*q+d*j*p-b*p*q for (i,p),(j,q) in corners]
        g = [c*p*q+a*j*p-d*i*q-b*i*j for (i,p),(j,q) in corners]
        return min(f)<=0<=max(f) and min(g)<=0<=max(g)

    found = set()
    for c,d,a,T in product(range(-20,21),range(-11,37),range(-36,37),(-100,100)):
        k = a*d-T
        if (c and k%c) or (not c and k):
            continue
        for b in ((k//c,) if c else range(-45,46)):
            if abs(b)<=45 and intersects(a,b,c,d):
                found.add(norm((a,b,c,d)))
    return sorted(found)


def tail_ranges(rules):
    prefixes = {""}|{w[:i] for w in rules for i in range(1,len(w))}

    def advance(p,k):
        if any(w in p+k for w in rules):
            return None
        return max((z for z in prefixes if (p+k).endswith(z)),key=len)

    live = prefixes
    while True:
        keep = {p for p in live if any(advance(p,k) in live for k in ALPHABET)}
        if keep==live:
            break
        live = keep
    trans = {p:{k:advance(p,k) for k in ALPHABET if advance(p,k) in live}
             for p in live}

    def outer(p,low):
        word = ""
        for i in range(48):
            k = (max if low==(i%2==0) else min)(trans[p])
            word += k
            p = trans[p][k]
        return hull(word)[0 if low else 1]

    return trans,{p:(outer(p,True),outer(p,False)) for p in live}


def policy(bounds):
    @lru_cache(None)
    def side(p,q,m):
        a,b,c,d = m
        xlo,xhi = bounds[p]
        ylo,yhi = bounds[q]
        # P(X,Y)=0 meets a vertical segment iff P changes sign or touches zero.
        A,B = c*ylo-a,d*ylo-b
        C,E = c*yhi-a,d*yhi-b
        cuts = {xlo,xhi}
        for u,v in ((A,B),(C,E)):
            if u and xlo<-v/u<xhi:
                cuts.add(-v/u)
        X = sorted(cuts)

        def has(x):
            return (A*x+B)*(C*x+E)<=0

        parts = [(x,x) for x in X if has(x)]
        parts += [(x,y) for x,y in zip(X,X[1:]) if has((x+y)/2)]
        if not parts:
            return None
        left = min(x for x,_ in parts)
        right = max(y for _,y in parts)
        x = (left+right)/2
        # Only a scheduling choice, no test based on the midpoint removes paths.
        return int((c*x+d)**2<=100)
    return side


def reverse(graph):
    rev = {i:[] for i in graph}
    for i,row in graph.items():
        for k,s,j in row:
            rev[j].append((k,s,i))
    return rev


def trim(graph):
    live = set(graph)
    while True:
        keep = {i for i in live if any(j in live for _,_,j in graph[i])}
        if keep==live:
            return {i:[e for e in graph[i] if e[2] in live] for i in live}
        live = keep


def reach(g,i):
    found,stack = {i},[i]
    for j in stack:
        for _,_,v in g[j]:
            if v not in found:
                stack.append(v)
                found.add(v)
    return found


def runs(g,s):
    live = set(g)
    for n in range(12):
        live = {i for i in live if any(t==s and j in live for _,t,j in g[i])}
        if not live:
            return n
    raise AssertionError("too many consecutive reads")


def edges(g):
    return sum(map(len,g.values()))


def expand(g,nodes,s):
    """Zero or more reads on the other stream, then one on stream s."""
    stack,seen = list(nodes),set(nodes)
    for i in stack:
        for k,t,j in g[i]:
            if s==t:
                yield k,j
            elif j not in seen:
                seen.add(j)
                stack.append(j)


class Chart:
    def __init__(self,level,marked=False,*,factors=FULL,numerator=11,limit=10000):
        self.rules = frozenset(w for w in factors if peak(w)[0]>level)
        self.trans,bounds = tail_ranges(self.rules)
        moves = self.trans
        side = policy(bounds)
        V = [("","",m) for m in candidates() if side("","",m) is not None]
        if marked:
            V = [("","",norm((-10,numerator,0,10)))]
        roots = len(V)
        ids = {v:i for i,v in enumerate(V)}
        raw = {}
        for i,(p,q,m) in enumerate(V):
            s = side(p,q,m)
            assert s is not None
            row = []
            for k in moves[p if s else q]:
                if s:
                    z = (moves[p][k],q,norm(mul(m,digit(k))))
                else:
                    z = (p,moves[q][k],norm(mul(inv(digit(k)),m)))
                if side(*z) is None:
                    continue
                if z not in ids:
                    ids[z] = len(V)
                    V.append(z)
                    assert len(V)<limit
                row.append((k,s,ids[z]))
            raw[i] = row
        self.ids,self.vertices = ids,V
        live = self.live = trim(raw)
        self.bwd = trim(reverse(live))
        self.fwd = reverse(self.bwd)
        todo = set(self.fwd)
        parts = []
        while todo:
            i = min(todo)
            block = reach(self.fwd,i)
            # At these two levels the whole bi-infinite graph splits.
            assert block==reach(self.bwd,i) and block<=todo
            parts.append(block)
            todo -= block
        self.parts = sorted(parts,key=len,reverse=True)
        self.main = self.parts[0]
        self.stats = dict(rules=len(self.rules),candidates=len(candidates()),roots=roots,
            vertices=len(V),edges=edges(raw),live=len(live),
            core=len(self.fwd),core_edges=edges(self.fwd),
            runs=[runs(self.fwd,s) for s in (0,1)],
            components=[[len(t),sum(len(self.fwd[i]) for i in t)] for t in self.parts])

    @lru_cache(None)
    def best(self,back,i,s,low):
        """Extreme fractional tail, returned as (preperiod, period)."""
        graph = self.bwd if back else self.fwd
        seen,word,nodes = {},"",frozenset({i})
        for _ in range(500):
            state = nodes,len(word)%2
            if state in seen:
                start = seen[state]
                return word[:start],word[start:]
            seen[state] = len(word)
            choices = list(expand(graph,nodes,s))
            k = (max if low==(len(word)%2==0) else min)(d for d,_ in choices)
            nodes = frozenset(j for d,j in choices if d==k)
            word += k
        raise AssertionError("greedy tail did not close")

    def tail(self,back,i,s,low,w=""):
        u,v = self.best(back,i,s,low^(len(w)%2==1))
        return w+u,v
