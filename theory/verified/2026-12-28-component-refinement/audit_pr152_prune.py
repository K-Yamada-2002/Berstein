#!/usr/bin/env python3
"""Independent dyadic interval audit of the past-conditioned cut-free stopping lists.

The algorithm uses its own interval propagation, finite extremum search,
relative continuant matrices, integer upward powers, threshold and suffix
subdivision, and records all leaf coverages.  No repository code imported.
"""
from math import isqrt
from functools import lru_cache
from collections import Counter
import sys,json
N=1<<120
N2=N*N
Q=1<<40
DELTA=(N+10**17-1)//10**17
T2=isqrt(2*N2)-N
assert (T2+N)**2<2*N2<(T2+N+1)**2
RANGES=[(3,411500,421710),(3,431900,449010),(4,449000,452173)]
def floor(a,b):return a//b
def ceil(a,b):return -((-a)//b)
@lru_cache(None)
def domain(x):
    lo=floor(N,x+1);hi=ceil(N2,N+lo)
    assert 0<lo<hi<N
    assert lo*(x*N+hi)<=N2 and hi*(N+lo)>=N2
    return lo,hi
def past_step(r,k):
    a,b=r
    return floor(N2,k*N+b),ceil(N2,k*N+a)
def next_state(x,state,k,t,inner):
    r,w=state; a,b=w
    # z' is decreasing in z. Necessary outer image, or sufficient
    # inner range on which every value maps back to prior interval.
    if inner:
        low=ceil(N2,b)-k*N; high=floor(N2,a)-k*N
    else:
        low=floor(N2,b)-k*N; high=ceil(N2,a)-k*N
    lo,hi=domain(x)
    low=max(low,lo);hi=min(hi,high,t-k*N-r[int(inner)])
    if low>hi:return None
    return past_step(r,k),(low,hi)
@lru_cache(maxsize=250000)
def matrix(w):
    # independent right-to-left pre-multiplication; multiplier for
    # extending a continuant with ratio r is B*r+D.
    A,B,C,D=1,0,0,1
    for k in reversed(w):A,B,C,D=C,D,A+k*C,B+k*D
    return A,B,C,D
@lru_cache(maxsize=150000)
def cost_weight(x,r,w):
    A,B,C,D=matrix(w)
    b=B*r+D*N
    p=3 if x==3 else 4
    # Direct arbitrary-precision integer binary search, not floating estimate.
    target=Q**25*N**p
    factor=b**p
    l,h=0,Q
    while h-l>1:
        m=(h+l)//2
        if factor*m**25>=target:h=m
        else:l=m
    assert factor*(h-1)**25<target<=factor*h**25
    return h
class Budget(Exception):pass
def extremum(x,state,first,t,minimum,inner,stats):
    # Necessary minimum/maximum among all length-24 prefixes that survive.
    # Sufficient: any finite accepted prefix with true all-2 residual.
    n=0
    def descend(w,state):
        nonlocal n
        n+=1
        if n>1000:raise Budget
        r,u=state
        depth=len(w)
        done=inner and depth>0 and u[0]<=T2 and T2+1<=u[1]
        if (inner and depth>=17 and done) or (not inner and depth==24):return w
        if depth==24:return None
        if depth==0:ds=(first,)
        elif minimum == (depth%2==0):ds=range(x,0,-1)
        else:ds=range(1,x+1)
        for d in ds:
            v=next_state(x,state,d,t,inner)
            if v is not None:
                ans=descend(w+(d,),v)
                if ans is not None:return ans
        return w if done else None
    try:return descend((),state)
    finally:stats['extremum_visits']+=n
def leaf_bound(x,first,p,a,b,maxdepth,stats):
    J=domain(x)
    @lru_cache(None)
    def feasible(w):
        if not w:return J,J
        v=feasible(w[:-1])
        return None if v is None else next_state(x,v,w[-1],b+DELTA,False)
    start=feasible(p)
    if start is None:return 0,0,None
    r0=start[0]
    @lru_cache(None)
    def forced(w,d,minimize):
        v=feasible(w)
        if v is None:return None
        try:
            ideal=extremum(x,v,d,b+DELTA,minimize,False,stats)
            if ideal is None:return None
            bridge=extremum(x,(v[0],J),d,a,minimize,True,stats)
        except Budget:
            stats['fallback']+=1;return (d,)
        if bridge is None:return (d,)
        bridge=bridge+(2,)*24
        # The prefix cylinder shared by bounding one-sided continuations
        # contains every possible uncut continuation.
        common=tuple(k for k,_ in __import__('itertools').takewhile(lambda z:z[0]==z[1],zip(ideal,bridge)))
        assert len(common)>=1 and common[0]==d
        stats['forced_comparisons']+=1
        return common
    @lru_cache(None)
    def fan(w,d,L):
        # If either child cannot actually occur, no fork of this type.
        u=forced(p+w,d,True);v=forced(p+w,d+1,False)
        if u is None or v is None:return 0
        return stop(w+u,L)+stop(w+v,L)
    @lru_cache(None)
    def stop(w,L):
        if feasible(p+w) is None:return 0
        # Min between stopping now and advancing whichever actual next
        # branching pattern exists. Singletons considered first here.
        here=cost_weight(x,r0[0],w)
        if len(w)>=L:return here
        mx=0
        for d in range(1,x+1):
            mx=max(mx,stop(w+(d,),L))
            if mx>=here:return here
        for d in range(1,x):
            mx=max(mx,fan(w,d,L))
            if mx>=here:return here
        return mx
    last=None
    for L in (0,*range(2,maxdepth+1)):
        last=fan((),first,L)
        if last<Q:return last,L,r0
    return last,-1,r0
def verify(x,first,lower,upper):
    # Cover closed threshold range including dyadic exterior rounding.
    leaves=[];stats=Counter();maxpast=11;maxhalves=32
    def rec(p,a,b,z):
        steps=min(10 if x==3 else 7,2+z//2+len(p))
        v,L,r=leaf_bound(x,first,p,a,b,steps,stats)
        if L>=0:
            assert v<Q
            leaves.append([p,a,b,z,v,L])
            stats['maxpast']=max(stats['maxpast'],len(p))
            stats['maxhalves']=max(stats['maxhalves'],z)
            stats['maxhorizon']=max(stats['maxhorizon'],L)
            stats['maxweight']=max(stats['maxweight'],v)
            return
        if z>=maxhalves and len(p)>=maxpast:
            raise RuntimeError(('unclosed_leaf',x,first,p,a,b,v))
        # Same coverage alternatives but a different dyadic grid and a
        # suffix-width heuristic with an independently rounded dyadic past width.
        if len(p)<maxpast and ((x==4 and not p) or z>=maxhalves or (b-a)*1000<(r[1]-r[0])*(400 if first==3 else 85)):
            for d in range(1,x+1):rec((d,)+p,a,b,z)
        else:
            middle=(a+b)//2
            assert a<middle<b
            rec(p,a,middle,z+1);rec(p,middle,b,z+1)
    rec((),lower*N//100000,ceil(upper*N,100000),0)
    assert leaves
    return dict(alphabet=x,first=first,lower=lower,upper=upper,leaf_count=len(leaves),**stats),leaves
if __name__=='__main__':
    jobs=[(x,d,l,h)for x,l,h in RANGES for d in range(1,x)]
    if len(sys.argv)==2:jobs=[jobs[int(sys.argv[1])]]
    for j in jobs:
        r,leaves=verify(*j)
        print(json.dumps(r),flush=True)
        with open('independent-leaves-%d-%d-%d.json'%(j[0],j[1],j[2]),'w') as f:json.dump({'N':N,'Q':Q,'summary':r,'leaves':leaves},f,separators=(',',':'))
