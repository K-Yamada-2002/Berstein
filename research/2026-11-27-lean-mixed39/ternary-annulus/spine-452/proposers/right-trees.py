import json
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
D=Path(__file__).resolve().parent
B=['31313','13131']; R=16
@cache
def cf(w):
    l,h=Q(1,4),Q(4,5)
    for d in reversed(w): l,h=1/(int(d)+h),1/(int(d)+l)
    return l,h
def legal(w):return not any(b in w for b in B)
def tree(a,b,k,cap):
    f={-i:d for i,d in enumerate(a,1)}|{0:'3'}|{i:d for i,d in enumerate(b,1)}
    def visit(l,r):
        w=l[::-1]+'3'+r
        if k is None:
            if not legal(w):return '.'
        else:
            i=k-len(l); j=-i
            if any(f.get(i+n,c)!=c for n,c in enumerate(w)):return '.'
            if j<0 or j>=len(w):
                if not legal(w):return '.'
            elif not legal(w[:j]) or not legal(w[j+1:]):return '.'
        x,y=cf(l);u,v=cf(r)
        if 3+y+v<=cap:return '.'
        if len(l)==len(r)==R or 3+x+u>cap:raise Exception((k,l,r,cap))
        left=len(r)==R or len(l)<R and y-x>=v-u
        return ('L' if left else 'R')+''.join(visit(l+c,r) if left else visit(l,r+c) for c in '123')
    return visit('','')
cases=[]
for (L,H,a,b),cs in zip(json.loads((D/'selected-positive.json').read_text()),['4.5195','4.52','4.5205','4.5205','4.5207'],strict=True):
    cap=Q(cs); far=tree('','',None,cap)
    near=[tree(a,b,k,cap) for k in range(-R,R+1) if k]
    print(a,b,cs,len(far),max(map(len,near)))
    cases.append(dict(a=a,b=b,cap=cs,far=far,near=near))
(D/'trees-positive.json').write_text(json.dumps(cases))
