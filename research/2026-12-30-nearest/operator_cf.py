"""Positive polynomial tests on the signed forward-tail interval."""
from math import ceil, floor
from functools import lru_cache
from hashlib import sha256
from fractions import Fraction as F
from nearest import A, SIGN, D, J, reg
import json

C,R=F(1,3),F(3,25)
S=reg.poly.S
assert C-R<J[0]<J[1]<C+R


@lru_cache(None)
def columns(s,m,d,eps):
    p=2*s
    b=d+eps*C
    assert 0<p<2 and b>=F(7,3)
    y=reg.poly.leading(b,p)
    # Column k as a power series in x-C, through N.
    N=m+18
    col=[F(1)]
    for i in range(1,N+1):
        col.append(-eps*col[-1]*(p+i-1)/(b*i))
    mat=[]
    for k in range(m+1):
        a=[floor(min(y*z,(y+1)*z)) for z in col[:m+1]]
        err=max(ceil(max(y*z,(y+1)*z))-v for z,v in zip(col,a))
        tail=sum(abs(z)*(y+1)*R**h for h,z in enumerate(col) if h>m)
        # Cauchy on |x-C|=1 and a geometric sum.
        tail+=S*2*F(13,12)**k*R**(N+1)
        mat.append((a,err,ceil(tail)))
        h=F(0)
        new=[]
        for z in col:
            h=(z-eps*h)/b
            new.append(h-C*z)
        col=new
    return mat


@lru_cache(None)
def setup(s,m):
    mats=[columns(s,m,d,e) for d,e in zip(D,SIGN)]
    b=2*reg.poly.BITS+25
    mask=(1<<b)-1
    half=1<<(b-1)
    bias=sum(half<<(b*k) for k in range(m+1))
    pack=[[sum(v<<(b*k) for k,v in enumerate(a)) for a,e,t in mat] for mat in mats]
    unit=25**m
    weights=[3**j*25**(m-j) for j in range(m+1)]
    return mats,b,mask,half,bias,pack,unit,weights


def prove(rows,s,way,m,rounds):
    assert rows and way in (-1,1)
    mats,b,mask,half,bias,pack,unit,weights=setup(s,m)
    arcs=[[] for _ in rows]
    for i,row in enumerate(rows):
        for c,j in enumerate(row):
            if j>=0:
                arcs[j].append((i,c))
    # The output of iteration is only a proposal.
    g=[[S]+[0]*m for _ in rows]
    for _ in range(rounds):
        out=[]
        for j,ins in enumerate(arcs):
            t=bias
            for i,c in ins:
                t+=sum(x*y for x,y in zip(g[i],pack[c]))
            row=[]
            for v in g[j]:
                x=(t&mask)-half
                row.append(x>>reg.poly.BITS if rounds<=40 else (x+v*S)>>(reg.poly.BITS+1))
                t>>=b
            out.append(row)
        g=out
    margins=[]
    def lower(a):
        return unit*a[0]-sum(abs(x)*w for x,w in zip(a[1:],weights[1:]))
    for j,ins in enumerate(arcs):
        if lower(g[j])<=0:
            return None
        errs=0
        residual=[-x*S for x in g[j]]
        for i,c in ins:
            for x,(a,err,tail) in zip(g[i],mats[c]):
                errs+=abs(x)*(2*err+tail)
                for k,v in enumerate(a):
                    residual[k]+=x*v
        margin=lower([way*x for x in residual])-unit*errs
        if margin<=0:
            return None
        margins.append(margin)
    return dict(degree=m,steps=rounds,power=str(s),margin=str(min(margins)),
                polynomials=sha256(json.dumps(g,separators=(",",":")).encode()).hexdigest())
