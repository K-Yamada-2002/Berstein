"""Independent raw suffix graph and coarse dyadic/rational endpoint cap."""
from fractions import Fraction as F
from itertools import combinations
from independent import raw,A,B,outer
import json
from functools import lru_cache

def verify(bans):
    G=raw(bans)
    # Outward integer rounding of hulls; after 42 digits both true endpoints
    # are in rational brackets from [0,1].
    Q=10**12
    @lru_cache(None)
    def extreme(i,minimize):
        w=''
        for k in range(42):
            d=(max if minimize == (k%2==0) else min)(G[i])
            w+=d;i=G[i][d]
        a,b=outer(w)
        return F((Q*a).__floor__(),Q),F((Q*b).__ceil__(),Q)
    @lru_cache(None)
    def hull(d,j):
        m=extreme(j,True);M=extreme(j,False)
        return F(1)/(int(d)+M[1]),F(1)/(int(d)+m[0])
    worst=F(0);example=None;cases=0
    for state,row in G.items():
        kids=sorted(row,reverse=True)
        for k in range(2,len(kids)+1):
            for digits in combinations(kids,k):
                hs=[hull(d,row[d]) for d in digits]
                a,b=hs[0][0],hs[-1][1]; upper=F(0)
                for n in range(100):
                    lo,hi=F(n,100),F(n+1,100)
                    caps=[]
                    for (_,L),(R,_) in zip(hs,hs[1:]):
                        assert R>L
                        left=(L-a)/(R-L)*(1+hi*R)/(1+hi*a)
                        right=(b-R)/(R-L)*(1+lo*L)/(1+lo*b)
                        caps.append(min(left,right))
                    upper=max(upper,min(caps))
                cases+=1
                if upper>worst:worst=upper;example=[state,digits]
    assert worst<F("0.806")
    return dict(states=len(G),cases=cases,bound=str(worst),bound_float=float(worst),example=example)
print(json.dumps({'A':verify(A),'B':verify(B)},indent=2))
