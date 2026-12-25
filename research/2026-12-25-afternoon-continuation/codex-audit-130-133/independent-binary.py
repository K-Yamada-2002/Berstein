#!/usr/bin/env python3
"""Alternative exact pressure bounds at s=.55 for binary and avoid13/31."""
from fractions import Fraction as F
from functools import lru_cache
import json
M=80;Q=2**36;N=64
@lru_cache(maxsize=None)
def weight(d,x,upper):
    # weight=(d+x)^(-11/10); integer floor/ceil via tenth powers
    a=(1/(d+x))**11;T=a.numerator*Q**10;D=a.denominator
    l,h=0,Q+1
    while h-l>1:
        j=(l+h)//2
        if j**10*D<=T:l=j
        else:h=j
    assert l**10*D<=T<h**10*D
    return h if upper else l
def possible(lo,hi):
    # Include every closed bin intersecting the closed image.
    return [j for j in range(M) if F(j,M)<=hi and F(j+1,M)>=lo]
cells={}
for i in range(M):
    a,b=F(i,M),F(i+1,M)
    for d in (1,2,3):
        cells[i,d]=(weight(d,b,False),weight(d,a,True),possible(1/(d+b),1/(d+a)))
# lower on avoid13/31, upper on full digits1/2.
L={(last,i):Q for last in (1,2,3)for i in range(M)}
U={i:Q for i in range(M)}
for n in range(N):
    nextL={}
    for last,i in L:
        s=0
        for d in (1,2,3):
            if abs(last-d)==2:continue
            lo,_,ids=cells[i,d]
            s+=lo*min(L[d,j]for j in ids)//Q
        nextL[last,i]=s
    nextU={}
    for i in U:
        s=0
        for d in (1,2):
            _,hi,ids=cells[i,d]
            s+=-(-(hi*max(U[j]for j in ids))//Q)
        nextU[i]=s
    L,U=nextL,nextU
assert min(L.values())>Q and max(U.values())<Q
assert 3+2/(2+F(5,19))<4
print(json.dumps(dict(mesh=M,rounds=N,scale=Q,lower=min(L.values()),upper=max(U.values())),indent=2))
