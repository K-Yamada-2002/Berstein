"""Greedy endpoints, terminal states, and rounded normalized coordinates."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("assertions required")
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-30-chambers"))
from field import matrix
from corner import model,follow,hulls,Q,bounds,stop
from images import nextstep

GRAPHS={"cp35":(34,90),"nine":(7,14)}
WORD=("231113","1333")
T=10**12


def endpoint(g,I,i,w,high):
    j=follow(g,i,w)
    hi=high^(len(w)%2==1)
    while not (hi and j in I):
        assert len(w)<100
        d=(min if hi else max)(d for d,k in enumerate(g[j],1) if k>=0)
        j=g[j][d-1]
        w+=str(d)
        hi=not hi
    return I.index(j),w


def greedy(g,I):
    for u,i in enumerate(I):
        j=i
        high=True
        for d in WORD[u]:
            a=(min if high else max)(k for k,j1 in enumerate(g[j],1) if j1>=0)
            assert str(a)==d
            j=g[j][a-1]
            high=not high
        assert j==i and high
    paths=[endpoint(g,I,i,"",hi) for i in range(len(g)) for hi in (0,1)]
    return [sum(k==u for k,w in paths) for u in (0,1)],max(len(w) for k,w in paths)


def enclosure(m,h):
    a,b=bounds(m,h)
    return (F(a-2,Q),F(a+2,Q)),(F(b-2,Q),F(b+2,Q))


def stretch(y,v):
    assert 0<=y<v
    return y*v/(v-y)


def integer(a,b):
    assert a<=b
    return a*T//1,b*T//1+1


class Anchor:
    def __init__(self,g,h,I,u):
        self.g,self.h,self.I,self.u=g,h,I,u
        self.i=I[u]
        a,b,c,d=matrix(WORD[u])
        D=(a+d)**2-4
        assert D==(10400,2805)[u] and a*d-b*c==1
        s=isqrt(D*Q**2)
        self.d,self.D=F(s,Q*c),F(s+1,Q*c)
        (l,L),(p,P)=enclosure(matrix(""),h[self.i])
        self.p,self.P=p,P
        self.r=stretch(p-L,self.D)
        self.R=stretch(P-l,self.d)
        assert 4<self.d and 0<self.r<self.R<1
        self.e,self.E=F(4)/(a+d+F(s+1,Q))**2,F(4)/(a+d+F(s,Q))**2
        assert self.e>(F(98,10000),F(188,10000))[u]**2
        assert self.E<F(1,2000)

    def raw(self,low,high):
        return (stretch(max(0,self.p-high),self.D)/self.R,
                stretch(max(0,self.P-low),self.d)/self.r)

    def cylinder(self,m,j):
        x,y=enclosure(m,self.h[j])
        a,b=integer(*self.raw(*y))
        c,d=integer(*self.raw(*x))
        assert a<=b<c<=d
        return a,b,c,d

    def ticks(self,w):
        return self.cylinder(matrix(w),follow(self.g,self.i,w))

    def outside(self):
        # Forcing one more cycle.
        d=T
        w=""
        for c in WORD[self.u]:
            i=follow(self.g,self.i,w)
            for k,j,m in nextstep(self.g,i,matrix(w)):
                if k!=c:
                    d=min(d,self.cylinder(m,j)[0])
            w+=c
        assert d>0
        floor=int(F(d,T)*10**6/self.E)
        assert floor>(4380000,2290000)[self.u]
        return floor

    def derivative(self,w,other):
        j=follow(self.g,self.i,w)
        assert j==other.i and len(w)%2
        a,b,c,d=matrix(w)
        l=(a*other.P+b)/(c*other.P+d)
        h=(a*other.p+b)/(c*other.p+d)
        assert h<self.p
        return (other.r/self.R/(c*other.P+d)**2/(1-(self.p-h)/self.D)**2,
                other.R/self.r/(c*other.p+d)**2/(1-(self.P-l)/self.d)**2)


def anchors(name):
    g,_=model(name)
    h=hulls(g)
    I=GRAPHS[name]
    return [Anchor(g,h,I,u) for u in (0,1)]
