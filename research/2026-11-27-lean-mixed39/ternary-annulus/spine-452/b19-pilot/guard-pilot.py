"""Generate raw radius-16 decision trees for an unchanged published tail rule."""
import json,sys
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
case=Path(sys.argv[1]); out=case/'trees.json'; atomic=case.name=='atomic'
B='1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213,31113121212131113121212,1312121213111312121'.split(','); rev=[b[::-1] for b in B]
cap=Q('4.373473241263')
R=int(sys.argv[2])
roots=[('11133','12132')]
def legal(w,bans):return not any(b in w for b in bans)
@cache
def bounds(w):
    l,h=Q(1,4),Q(4,5)
    for d in reversed(w): l,h=1/(int(d)+h),1/(int(d)+l)
    return l,h
def propose(a,b,k,reverse=False):
    fixed={-i:d for i,d in enumerate(a,1)}|{0:'3'}|{i:d for i,d in enumerate(b,1)}
    def next(l,r):
        w=l[::-1]+'3'+r
        if k is None:
            if not legal(w,rev if reverse else B):return '.'
        else:
            i=k-len(l); j=-i
            if any(fixed.get(i+n,c)!=c for n,c in enumerate(w)):return '.'
            if j<0:
                if not legal(w,B):return '.'
            elif j>=len(w):
                if not legal(w,rev):return '.'
            elif not legal(w[:j],rev) or not legal(w[j+1:],B):return '.'
        x,y=bounds(l);u,v=bounds(r)
        if 3+y+v<=cap:return '.'
        if len(l)==len(r)==R or 3+x+u>cap:raise ValueError((a,b,k,l,r,3+x+u,3+y+v))
        left=len(r)==R or len(l)<R and y-x>=v-u
        return ('L' if left else 'R')+''.join(next(l+c,r) if left else next(l,r+c) for c in '123')
    return next('','')
far=propose('','',None); far_rev=propose('','',None,True)
print('bulk',len(far),len(far_rev),flush=True)
near={a+':'+b:{k:propose(a,b,k) for k in range(-R,R+1) if k} for a,b in roots}
print(case.name,'roots',len(near),'far',len(far),'max near',max(len(x) for y in near.values() for x in y.values()),flush=True)
out.write_text(json.dumps(dict(radius=R,cap=[cap.numerator,cap.denominator],far=far,far_rev=far_rev,near=near,bans=B)))
