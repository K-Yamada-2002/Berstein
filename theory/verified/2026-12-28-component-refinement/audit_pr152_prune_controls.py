#!/usr/bin/env python3
"""Independent rational bridge-safety diagnostics for dyadic prune arithmetic.

The prune module supplies candidate bridges only.  Direct matrix evaluations,
exact fixed-2 square-root brackets, and literal past suffixes judge safety.
Also verify a purposeful unsafe sufficient-cap mutation is caught.
"""
from fractions import Fraction as F
from math import isqrt
from random import Random
import json
import audit_pr152_prune as p
from collections import Counter
from functools import lru_cache
S=1<<240
R=isqrt(2*S*S)
assert R*R<2*S*S<(R+1)**2
TAIL=F(R-S,S),F(R+1-S,S)
rng=Random(152)
@lru_cache(None)
def matrix(w):
    a,b,c,d=1,0,0,1
    for k in w:
        a,b,c,d=b,a+k*b,d,c+k*d
    assert a*d-b*c==(-1)**len(w)
    return a,b,c,d
def hull(w,X):
    a,b,c,d=matrix(tuple(w));q,r=((a*z+b)/(c*z+d)for z in X)
    return min(q,r),max(q,r)
def direct(x,past,w):
    J=(F(1,x+1),F(x+1,x+2))
    caps=[]
    for i,k in enumerate(w):
        inn=hull(tuple(reversed(past+w[:i])),J)[1]
        out=hull(w[i+1:],TAIL)[1]
        caps.append(k+inn+out)
    return max(caps)
def weak(x,past,b):
    state=p.domain(x),p.domain(x)
    for k in past:
        state=p.next_state(x,state,k,b+p.DELTA,False)
        if state is None:return None
    return state
def check():
    counts=Counter();slack=None
    jobs=[]
    # Broad pasts, narrow recent contexts and thresholds throughout all ranges.
    for x,lo,hi in p.RANGES:
        for rep in range(220):
            past=tuple(rng.randrange(1,x+1)for _ in range(rng.randrange(0,12)))
            # Use genuinely exact parameter cells, then slight b inflation.
            t=rng.randrange(lo,hi+1)
            a=t*p.N//100000; b=min(hi,t+3)*p.N//100000
            for first in range(1,x+1):jobs.append((x,past,a,b,first, bool(first%2)))
    mutated=None
    for x,past,a,b,first,minimum in jobs:
        state=weak(x,past,b)
        if state is None:counts['necessary_empty']+=1;continue
        try:w=p.extremum(x,(state[0],p.domain(x)),first,a,minimum,True,counts)
        except p.Budget:counts['fallback']+=1;continue
        if w is None:counts['no_bridge']+=1;continue
        cap=direct(x,past,w);assert cap<=F(a,p.N),(x,past,w,cap,F(a,p.N))
        diff=F(a,p.N)-cap;slack=diff if slack is None else min(slack,diff)
        counts['accepted_directly_safe']+=1
    assert counts['accepted_directly_safe']>=100
    # Mutate only the sufficient cap: use lower r rather than upper.
    # Search broad low-context candidates; direct checker must find unsafe
    # bridge, even though wrong residual propagation accepts it.
    actual=p.next_state
    def unsafe_next(x,state,k,t,inner):
        if not inner:return actual(x,state,k,t,inner)
        r,w=state;a,b=w
        lo,hi=p.domain(x)
        low=max(lo,p.ceil(p.N2,b)-k*p.N)
        high=min(hi,p.floor(p.N2,a)-k*p.N,t-k*p.N-r[0])
        if low>high:return None
        return p.past_step(r,k),(low,high)
    p.next_state=unsafe_next
    try:
        for x,past,a,b,first,minimum in jobs:
            if len(past)>3:continue
            state=weak(x,past,b)
            if state is None:continue
            try:w=p.extremum(x,(state[0],p.domain(x)),first,a,minimum,True,counts)
            except p.Budget:continue
            if w is None:continue
            cap=direct(x,past,w)
            if cap>F(a,p.N):
                mutated=dict(x=x,past=past,cap=str(F(a,p.N)),word=w,violating_upper=str(cap))
                break
    finally:p.next_state=actual
    assert mutated is not None
    # Direct test of mutation uses an admissible extreme exterior endpoint
    # for the past restricted to J? The endpoint may be loose, so this proves
    # a universal-hull guard failed; not necessarily an actual unsafe CF past.
    # Validate actual binary/ternary periodic exterior separately if possible.
    x=mutated['x'];past=tuple(mutated['past']);w=tuple(mutated['word']);a=F(mutated['cap'])
    witness=None
    # Exact quadratic bounds with freely chosen periodic previous exterior.
    for cycle in [(1,x),(x,1),(1,),(2,),(3,)]:
        A,B,C,D=matrix(cycle)
        disc=(D-A)**2+4*B*C;s=isqrt(disc*S*S)
        E=((F(A-D)+F(s,S))/(2*C),(F(A-D)+F(s+1,S))/(2*C))
        for i,k in enumerate(w):
            l=hull(tuple(reversed(past+w[:i])),E)[0]+k+hull(w[i+1:],TAIL)[0]
            if l>a:
                witness=dict(period=cycle,index=i,lower=str(l));break
        if witness:break
    # If periodic witness absent, still a valid rejected conservative guard,
    # but do not claim true unsafe actual language membership.
    return dict(jobs=len(jobs),counts=counts,min_direct_slack=str(slack),
                mutation=mutated,actual_periodic_violation=witness)
if __name__=='__main__':print(json.dumps(check(),indent=2))
