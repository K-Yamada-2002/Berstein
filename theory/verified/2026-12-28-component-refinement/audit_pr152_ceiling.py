#!/usr/bin/env python3
"""Independent exact guard + pressure upper vectors for refined component ceilings."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import json
Q=1<<48
MESH=96
STEPS=40
SPECS=[(3,'131 2313 3132 21323 32312','4.116','0.660'),
       (3,'1312 2131 1313 3131','4.218','0.679'),
       (3,'1313 3131','4.32','0.697'),
       (4,'14 24 41 42 343 434 334 433 31313','4.52173','0.705')]
@lru_cache(None)
def matrix(w):
    a,b,c,d=1,0,0,1
    for k in reversed(w):
        k=int(k);a,b,c,d=c,d,a+k*c,b+k*d
    assert a*d-b*c==(-1)**len(w)
    return a,b,c,d
def guards(x,bans,threshold):
    J=F(1,x+1),F(x+1,x+2)
    D='1234'[:x]
    @lru_cache(None)
    def hull(w):
        a,b,c,d=matrix(w);p,r=((a*z+b)/(c*z+d)for z in J)
        return min(p,r),max(p,r)
    assert all(J[0]<=hull(k)[0]<hull(k)[1]<=J[1]for k in D)
    def low(w):
        return max(int(k)+hull(w[:i][::-1])[0]+hull(w[i+1:])[0]for i,k in enumerate(w))
    out=[]
    for w in bans:
        v=low(w);checks=1
        if v<=threshold:
            # Cover all 2+2-letter contexts. For each occurrence,
            # at least one position of the extended word exceeds the cap.
            vals=[low(''.join(t[:2])+w+''.join(t[2:]))for t in product(D,repeat=4)]
            v=min(vals);checks=len(vals)
        assert v>threshold
        out.append([w,str(v),checks])
    return out
def upper_weight(z,s):
    p,r=(2*s).as_integer_ratio()
    a=z.numerator**p*Q**r;b=z.denominator**p
    lo,hi=0,Q
    while hi-lo>1:
        m=(hi+lo)//2
        if m**r*b>=a:hi=m
        else:lo=m
    assert (hi-1)**r*b<a<=hi**r*b
    return hi
def pressure(x,bans,s):
    D='1234'[:x]
    P={''}|{w[:k]for w in bans for k in range(1,len(w))}
    states=sorted(P)
    transitions={}
    for i,u in enumerate(states):
        row={}
        for k in D:
            w=u+k
            if any(w.endswith(b)for b in bans):continue
            row[int(k)]=states.index(max((v for v in P if w.endswith(v)),key=len))
        transitions[i]=row
    # Positive linear interpolation operator with upward rounded weights.
    specs=[]
    for i in range(MESH+1):
        row={}
        r=F(i,MESH)
        for k in range(1,x+1):
            z=1/(k+r);u=z*MESH
            j=u.__floor__();l=min(j+1,MESH);theta=u-j
            assert 0<=j<=l<=MESH and theta>=0 and theta<=1
            assert (1-theta)*j+theta*l==u
            row[k]=(j,l,theta.numerator,theta.denominator,upper_weight(z,s))
        specs.append(row)
    def step(v):
        out=[]
        for i,u in enumerate(states):
            row=[]
            for sp in specs:
                total=0
                for k,j in transitions[i].items():
                    m,n,t,d,w=sp[k]
                    y=(d-t)*v[j][m]+t*v[j][n]
                    total+=-(-(w*y)//(Q*d))
                row.append(total)
            out.append(row)
        return out
    v=[[Q]*(MESH+1)for _ in states]
    for _ in range(STEPS):v=step(v)
    w=step(v)
    assert all(0<b<a for r,s0 in zip(v,w)for a,b in zip(r,s0))
    ratios=[-(-(b*Q)//a)for r,s0 in zip(v,w)for a,b in zip(r,s0)]
    assert max(ratios)<Q
    # Store no giant vector; deterministic exact regeneration.
    return dict(states=len(states),mesh=MESH,steps=STEPS,scale=Q,upper_ratio=max(ratios),min_slack=min(a-b for r,s0 in zip(v,w)for a,b in zip(r,s0)))
def main():
    out=[]
    for x,b,t,s in SPECS:
        bans=b.split();th=F(t);ss=F(s)
        out.append(dict(alphabet=x,threshold=t,s=s,necessary=guards(x,bans,th),pressure=pressure(x,bans,ss)))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
