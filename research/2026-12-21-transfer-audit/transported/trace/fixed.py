"""Exact rational transport along two recorded donor paths."""
from dataclasses import dataclass
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys

Q=1<<40
@dataclass(frozen=True)
class I:
    l:F
    h:F
    def __post_init__(self):
        assert self.l<=self.h
    def __add__(self,b):
        return I(self.l+b.l,self.h+b.h)
    def __neg__(self):
        return I(-self.h,-self.l)
    def __sub__(self,b):
        return self+(-b)
    def __mul__(self,b):
        z=[i*j for i in (self.l,self.h) for j in (b.l,b.h)]
        return I(min(z),max(z))
    def __truediv__(self,b):
        assert b.l>0
        return self*I(1/b.h,1/b.l)
    def narrow(self,b):
        l=max(self.l,b.l); h=min(self.h,b.h)
        return I(l,h) if l<=h else None
    def report(self,scale=10**12):
        return [self.l*scale//1,-((-self.h*scale)//1)]

def p(x):return I(F(x),F(x))
one=p(1)
def dy(l,h):return I(F(l,Q),F(h,Q))
def matrix(f,x):
    a,b,c,d=f
    return (p(a)*x+p(b))/(p(c)*x+p(d))
def following(f,r):
    a,b,c,d=f
    return (p(c)+p(a)*r)/(p(d)+p(b)*r)

data=Path(sys.argv[1]).read_text().splitlines()
n,w,d,T,q=map(int,data[0].split()); assert (n,w,d,T,q)==(52,24,96,40,Q)
states=[list(map(int,s.split())) for s in data[1:n+1]]
cuts=list(map(int,data[n+1].split()))
partial,second=[list(map(int,ln.split())) for ln in data[n+2:n+4]]
def axes(i):
    z=states[i]
    return dy(*z[5:7]),dy(*z[7:9])
def normalize(r,x,m,M):
    return ((x-m)/(M-m))*((one+r*M)/(one+r*x))
def chartrow(r):
    g,k=divmod(r,w); i,u=divmod(g//2,n)
    return i,u,g%2,k-w
def crange(k):
    a=dy(cuts[w*T+k*T],cuts[w*T+(k+1)*T]) if k<0 else one/dy(cuts[w*T-(k+1)*T],cuts[w*T-k*T])
    return a

def word_for(i,j,f,length):
    def loop(s,g,ds):
        if len(ds)==length:
            if g==f and j in (s,partial[s],second[s]):return ds
            return None
        a,b,c,d=g
        for digit,k in enumerate(states[s][:3],1):
            if k<0:continue
            ans=loop(k,(b,a+b*digit,d,c+d*digit),ds+(digit,))
            if ans is not None:return ans
        return None
    z=loop(i,(1,0,0,1),())
    assert z is not None
    return ''.join(map(str,z)) or '-'
def step(row,k,X,Y,sign,s,t,r,height,A,B):
    i,j,S,_=chartrow(row); assert S==sign
    u,d1,f=X; v,d2,g=Y
    def ends(base,child,r,f,n):
        m,M=axes(base); a,b=axes(child)
        if n%2:a,b=b,a
        return normalize(r,matrix(f,a),m,M),normalize(r,matrix(f,b),m,M)
    x0,x1=ends(i,u,s,f,d1); y0,y1=ends(j,v,t,g,d2)
    pwidth=x1-x0; qwidth=y1-y0
    ratio=r*qwidth/pwidth
    if sign:y0,y1=one-y1,one-y0
    start=(x0+r*y0)/(one+r)
    width=(pwidth+r*qwidth)/(one+r)
    z=(height-start)/width
    parity=sign^((d1+d2)&1)
    rev=bool((d1&1) ^ (parity and k>=0))
    if rev:z=one-z
    z=z.narrow(I(F(A,d),F(B,d)))
    s,t=following(f,s),following(g,t)
    ok=(crange(k).l<=ratio.l and ratio.h<=crange(k).h)
    exactrow=((2*(u*n+v if k<0 else v*n+u)+parity+1)*w+(k if k<0 else -1-k))
    trace={'row':row,'child':exactrow,'words':[word_for(i,u,f,d1),word_for(j,v,g,d2)],'ratio_raw':ratio.report(),'claimed_k':k, 'bin_valid':ok,'normalized_height':z.report() if z else None,'child_shapes':[a.report() for a in ((s,t) if k<0 else (t,s))]}
    return trace,((s,t,ratio) if k<0 else (t,s,one/ratio)),z

