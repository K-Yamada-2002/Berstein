"""Three guarded heights with a pair of eventually constant arms."""
from __future__ import annotations

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import sys
from pathlib import Path

from radical import Q

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-28-projective"))
from cover import Table, adj, forms, height, lc, multiply, orient, raw, words
from roots import intervals, value
sys.path.pop(0)


class Flexible(Table):
    def state(self,w):
        # A restriction on the tail after w. Inside w the three bans
        # are NOT assumed; all digit-3 sites are checked individually.
        assert w and set(w)<=set("123")
        return max((i for i,v in enumerate(self.labels) if w.endswith(v)),
                   key=lambda i: len(self.labels[i]))

    def __init__(self):
        base = Table()
        self.__dict__.update(base.__dict__)


HEADS = [("121322112","131113213"), ("1213221132133","131113212221311"),
         ("12132211321212133","13111321222122223")]
Z = Q(F(-3,2),F(1,2))
RHO = Z*Z
D = (1,-Z,1,1/Z)
N = 4


def geom(r, D=D):
    return multiply(adj(D),multiply((r,0,0,1),D))


def centre(a,b,Z=Z):
    return 3+value(raw(a),Z)+value(raw(b),Z)


def polynomial(t,a,b,hint,r,d,Z=Z,digit="3"):
    D = (1,-Z,1,1/Z)
    reverse,x,y,row,lo,hi = hint
    H = centre(a,b,Z)
    if reverse:
        a,b = b,a
    i,j,sg,k = t.decode(row)
    sign = (-1)**(len(a)+len(x))
    assert t.state(digit*4+x)==i and t.state(digit*4+y)==j
    assert (len(a)+len(b)+len(x)+len(y))%2==sg and (lo,hi) in t.rows[row]

    def arm(a,x,i):
        return multiply(multiply(raw(a),geom(r,D)),multiply(raw(x),adj(t.charts[i])))

    L,M = arm(a,x,i),orient(arm(b,y,j),1,(-1)**sg)
    P,R,G,W = forms(L,M,sign)
    total = lc(1,P,1,R)
    rad = lc(t.rho[j],P,t.rho[i],R)
    s,u = t.unit,t.grid
    # After applying the prefix maps each form should have sign (-1)^n.
    fs = [lc(s,R,-t.cuts[k],total),lc(t.cuts[k+1],total,-s,R),
          lc(1,rad,s,G),lc(1,rad,-s,G),height(total,G,W,2*lo-u,2*u),
          tuple(-e for e in height(total,G,W,2*hi-u,2*u))]
    return [p+q+z*(H-3-r*d) for p,q,g,z in fs]


def coefficients(t,a,b,hint,d,Z=Z,digit="3"):
    field = type(Z)
    samples = [polynomial(t,a,b,hint,field(j),d,Z,digit) for j in (0,1,-1,2)]
    for h,x,y,z in zip(*samples):
        assert h==0
        c2 = (x+y)/2
        c3 = (z-4*c2-x+y)/6
        yield x-c2-c3,c2,c3


def guaranteed(t,a,b,hint,Z=Z,digit="3",n=N,side=1):
    field = type(Z)
    extent = field(1)
    for _ in range(n):
        extent *= Z*Z
    def bounds(d):
        for x,y,z in coefficients(t,a,b,hint,side*d,Z,digit):
            for i,j in product((-1,1) if digit=="3" else (0,1),(0,1)):
                yield x+extent*(i*y+extent*j*z)
    lo,hi = field(0),field(1)
    for p,q in zip(bounds(0),bounds(1),strict=True):
        if p==q:
            assert p>0
        elif p<q:
            lo=max(lo,p/(p-q))
        else:
            hi=min(hi,p/(p-q))
    return lo,hi


def read(stem):
    for line in (HERE/stem).read_text().splitlines():
        turn,x,y,r,l,h = line.split()
        assert turn in ("A","B")
        yield turn=="B",x.strip("-"),y.strip("-"),int(r),int(l),int(h)


@lru_cache(None)
def hull(w):
    if not w:
        return F(1,4),F(4,5)
    x,y = hull(w[1:])
    return 1/(int(w[0])+y),1/(int(w[0])+x)


def window(w,j,k):
    return int(w[j])+hull(w[:j][::-1])[k]+hull(w[j+1:])[k]


def guard(t,a,b,hints):
    # The original heads, with N further 3s and completely arbitrary
    # ternary continuations thereafter.
    u,v = a+"3"*N,b+"3"*N
    w = u[::-1]+"3"+v
    high = max(window(w,i,1) for i,c in enumerate(w) if i!=len(u) and c=="3")
    # Free-tail positions beyond the first two have a legal 5-window.
    far = max(window(w,2,1) for w in words(5)
              if w[2]=="3" and all(s not in w for s in t.bans))
    assert far<F("4.38")
    extra = set(x for _,p,q,*_ in hints for x in (p,q))
    near = F(0)
    for x in extra:
        h = "3"*N+x
        steps = [(t.state(h),"")]
        for _ in range(6):
            steps = [(j,w+str(i)) for k,w in steps
                     for i,j in enumerate(t.edges[k],1) if j>=0]
        assert steps
        for _,w in steps:
            for i in range(N,len(h)+2):
                if (h+w)[i]=="3":
                    near = max(near,window(h+w,i,1))
    # Any letter of the run has a neighbor equal to 3.
    assert 3+F(4,13)+F(4,5)<F("4.38")
    return high,far,near
