#!/usr/bin/env python3
"""Independent exact guard + pressure upper vectors for refined component ceilings."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import json,sys
from pathlib import Path
Q=1<<48
MESH=96
STEPS=80
LOWER="1113111 1121131113 1211131122 12211311122 13111311212 1312 1313 211131123 21211311131 2131 22111311221 2211311121 221131113 3111311211 311131122 311131123 3131 321131112 321131113".split()
UPPER="111113122 1113121 1213111 1313 211113122 2111312 212131122 212131123 2131112 2131113 21312 221131212 221131213 221311111 221311112 3111312 312131122 312131123 3131 321131212 321131213".split()
@lru_cache(None)
def matrix(w):
    a,b,c,d=1,0,0,1
    for k in reversed(w):
        k=int(k);a,b,c,d=c,d,a+k*c,b+k*d
    assert a*d-b*c==(-1)**len(w)
    return a,b,c,d
def guards(x,bans,threshold):
    J=F(263,1000),F(792,1000) if x==3 else F(x+1,x+2)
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
    live=set(range(len(states)))
    while True:
        dead={i for i in live if not any(j in live for j in transitions[i].values())}
        if not dead:break
        live-=dead
    remap={i:j for j,i in enumerate(sorted(live))}
    transitions={remap[i]:{d:remap[j] for d,j in transitions[i].items() if j in remap} for i in remap}
    states=[states[i] for i in remap]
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
    if not all(0<b<a for r,s0 in zip(v,w)for a,b in zip(r,s0)):
        print("failed exponent",s,"states",len(states),"max ratio",max(b/a for r,s0 in zip(v,w)for a,b in zip(r,s0)),file=sys.stderr)
        raise AssertionError("not a contraction")
    ratios=[-(-(b*Q)//a)for r,s0 in zip(v,w)for a,b in zip(r,s0)]
    assert max(ratios)<Q
    # Store no giant vector; deterministic exact regeneration.
    return dict(states=len(states),mesh=MESH,steps=STEPS,scale=Q,upper_ratio=max(ratios),min_slack=min(a-b for r,s0 in zip(v,w)for a,b in zip(r,s0)))
def main():
    defaults=("4.216372","0.674","4.31158","0.685")
    vals=sys.argv[1:] or defaults
    out=[]
    for label,threshold,s in zip(("lower","upper"),vals[::2],vals[1::2]):
        if label=="lower":
            bans=LOWER
            filename=Path(__file__).resolve().parent/"enumeration-hi.json"
        else:
            bans=UPPER
            filename=Path(__file__).resolve().parent/"enumeration.json"
        th=F(threshold);ss=F(s)
        extra=[w for w,v in json.loads(filename.read_text())["bans"].items() if F(v)>th]
        bans=sorted(set(bans+extra),key=lambda w:(len(w),w))
        bans=[w for w in bans if not any(u in w for u in bans if len(u)<len(w))]
        # guard evaluation with invariant (possibly looser) hull in original
        # method could fail some newly generated short windows; use exact
        # verified ternary hull .263,.792 for all necessary checks.
        out.append(dict(alphabet=3,threshold=threshold,s=s,necessary=guards(3,bans,th),pressure=pressure(3,bans,ss)))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
