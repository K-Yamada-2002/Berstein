"""Generate raw radius-16 decision trees for an unchanged published tail rule."""
import json,sys
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
case=Path(sys.argv[1]); out=case/'trees.json'; atomic=case.name=='atomic'
B=['313','12131213121' if atomic else '312131213']
cap=Q('4.47197' if atomic else '4.468395306')
R=16
rows=json.loads((case/'chain.json').read_text())['chain']
roots=list(dict.fromkeys((l,r) for _,_,l,r,*_ in rows))
def legal(w):return not any(b in w for b in B)
@cache
def bounds(w):
    l,h=Q(1,4),Q(4,5)
    for d in reversed(w): l,h=1/(int(d)+h),1/(int(d)+l)
    return l,h
def propose(a,b,k):
    fixed={-i:d for i,d in enumerate(a,1)}|{0:'3'}|{i:d for i,d in enumerate(b,1)}
    def next(l,r):
        w=l[::-1]+'3'+r
        if k is None:
            if not legal(w):return '.'
        else:
            i=k-len(l); j=-i
            if any(fixed.get(i+n,c)!=c for n,c in enumerate(w)):return '.'
            if j<0 or j>=len(w):
                if not legal(w):return '.'
            elif not legal(w[:j]) or not legal(w[j+1:]):return '.'
        x,y=bounds(l);u,v=bounds(r)
        if 3+y+v<=cap:return '.'
        if len(l)==len(r)==R or 3+x+u>cap:raise ValueError((a,b,k,l,r,3+x+u,3+y+v))
        left=len(r)==R or len(l)<R and y-x>=v-u
        return ('L' if left else 'R')+''.join(next(l+c,r) if left else next(l,r+c) for c in '123')
    return next('','')
far=propose('','',None)
near={a+':'+b:{k:propose(a,b,k) for k in range(-R,R+1) if k} for a,b in roots}
print(case.name,'roots',len(near),'far',len(far),'max near',max(len(x) for y in near.values() for x in y.values()),flush=True)
out.write_text(json.dumps(dict(radius=R,cap=[cap.numerator,cap.denominator],far=far,near=near,bans=B)))
