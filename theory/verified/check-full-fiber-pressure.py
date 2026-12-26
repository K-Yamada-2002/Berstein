#!/usr/bin/env python3
"""Independent coarse pressure bounds for the reconstructed 144-state left core.

NumPy is used ONLY to discover a trial vector. Every term/sign of the
certificate is verified with rational or integer arithmetic.
"""
from fractions import Fraction as F
import json,sys
import numpy as np
G=json.load(open(sys.argv[1]))['core_adjacency']
B=int(sys.argv[2]) if len(sys.argv)>2 else 512
assert len(G)==144 and sum(x>=0 for row in G for x in row)==199
S=10**10
Vscale=10**10
# Exact possible next bin indices, inclusive at boundaries.
cells={}
for i in range(B):
    for d in (1,2,3):
        lo=F(B,d*B+i+1);hi=F(B,d*B+i)
        left=max(0,(B*lo.numerator+lo.denominator-1)//lo.denominator-1)
        right=min(B-1,B*hi.numerator//hi.denominator)
        ids=list(range(left,right+1))
        assert ids and all(F(j,B)<=hi and F(j+1,B)>=lo for j in ids)
        if left: assert F(left,B)<lo
        if right+1<B: assert F(right+1,B)>hi
        cells[i,d]=lo,hi,ids
def rounded(x,e,up):
    n,m=e.numerator,e.denominator
    target=S**m*x.numerator**n;den=x.denominator**n
    a,b=0,S+1
    while b-a>1:
        c=(a+b)//2
        if c**m*den<=target:a=c
        else:b=c
    assert a**m*den<=target<(a+1)**m*den
    return a+int(up)
def trial(s,upper):
    expo=2*s
    weights=[[rounded(cells[i,d][int(upper)],expo,upper) for i in range(B)] for d in (1,2,3)]
    # padded next-bin indices; duplicates are harmless for min/max.
    M=max(len(row[2]) for row in cells.values())
    cids=np.array([[(cells[i,d][2]+[cells[i,d][2][-1]]*M)[:M] for i in range(B)] for d in (1,2,3)])
    fweights=np.asarray(weights,dtype=float)/S
    sources=[];targets=[]
    for d in range(3):
        src=[i for i,row in enumerate(G) if row[d]>=0]
        sources.append(np.asarray(src));targets.append(np.asarray([G[i][d] for i in src]))
    f=np.ones((len(G),B))
    for steps in range(1,1001):
        q=np.zeros_like(f)
        for d in range(3):
            nxt=f[targets[d]][:,cids[d]]
            bound=(nxt.max if upper else nxt.min)(axis=2)
            q[sources[d]]+=bound*fweights[d]
        # Damped normalized iteration, to avoid any periodic oscillation.
        q=(q+f)/2
        q/=q.max()
        if steps%20:
            f=q;continue
        fv=np.maximum(1,np.rint(f*Vscale)).astype(np.int64).tolist()
        slack=None
        for i,row in enumerate(G):
            for bin in range(B):
                total=0
                for d,j in enumerate(row,1):
                    if j<0:continue
                    z=weights[d-1][bin]*(max if upper else min)(fv[j][k] for k in cells[bin,d][2])
                    total+=z
                diff=(S*fv[i][bin]-total) if upper else (total-S*fv[i][bin])
                slack=diff if slack is None else min(slack,diff)
        if slack>0:
            return dict(s=str(s),direction='upper' if upper else 'lower',steps=steps,minimum_slack=str(slack),
                        min_vector=min(map(min,fv)),max_vector=max(map(max,fv)))
        f=q
    raise RuntimeError("no exact sign after iterations")

print(json.dumps(dict(bins=B,weight_scale=S,vector_scale=Vscale,
    lower=trial(F(61,250),False),upper=trial(F(49,200),True)),indent=2))
