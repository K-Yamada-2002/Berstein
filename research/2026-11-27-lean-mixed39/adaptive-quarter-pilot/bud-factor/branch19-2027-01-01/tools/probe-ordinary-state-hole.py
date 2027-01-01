"""Find exact finite physical shape histories in the latest failed box.
Finite witnesses diagnose shape feasibility, not coupled ratio feasibility."""
from fractions import Fraction as F
from pathlib import Path
import json
ls=Path('chart52').read_text().split()
N,W,D,T,Q=map(int,ls[:5]);assert (N,W,D,T,Q)==(42,419,208,64,2**52)
rows=[list(map(int,ls[5+9*i:5+9*(i+1)])) for i in range(N)]
off=5+9*N+W*T+1
partial=list(map(int,ls[off:off+N]))
assert len(partial)==N
S=2**28
seeds=[([1]*6,F(8,13)),([1,2,3,1],F(10,13))]
def walk(st,word):
    for d in word:
        st=rows[st][d-1]
        if st<0:return None
    return st
def search(i,lo,hi):
    seen=0
    for limit in range(12,34):
        # a,b,c,d represent (a*x+b)/(c*x+d)
        def rec(p,a,b,c,d):
            nonlocal seen
            seen+=1
            l,h=sorted([F(b,d),F(a+b,c+d)])
            if h<lo or hi<l:return None
            for seed,s in seeds:
                x=(a*s+b)/(c*s+d)
                if not lo<=x<=hi:continue
                w=seed+p[::-1]
                for start in range(N):
                    last=walk(start,w)
                    if last is not None and (last==i or partial[last]==i):
                        return {'state':i,'start':start,'end':last,'word':''.join(map(str,w)),'shape':str(x),'reverse_suffix':''.join(map(str,p)),'length':len(w),'q':c*s.numerator+d*s.denominator}
            if len(p)>=limit:return None
            for t in (1,2,3):
                v=rec(p+[t],b,a+b*t,d,c+d*t)
                if v:return v
            return None
        v=rec([],1,0,0,1)
        if v:
            v['visited']=seen;return v
    return {'state':i,'visited':seen,'witness':None}
out=[]
for i,aa,bb in [(31,0,1),(5,166544425,166544426)]:
    l,h=rows[i][3:5]
    lo=F(l*(S-aa)+h*aa,Q*S);hi=F(l*(S-bb)+h*bb,Q*S)
    v=search(i,lo,hi);v.update(lower=str(lo),upper=str(hi));out.append(v)
print(json.dumps(out,indent=2))
