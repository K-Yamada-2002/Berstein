"""Rational outer covers of a fixed small window for broad and periodic roots."""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from math import isqrt
import json,sys
d=Path('research/2026-12-20-width')
sys.path.insert(0,str(d.resolve()))
from chart import Language
B="1313 3131 21312 111312 213111 13121".split()
bans=tuple(sorted(set(B)|{w[::-1] for w in B}))
context=Language((1,2,3),[tuple(map(int,w)) for w in bans])
s=10**35
x=isqrt(10*s*s)
lo,hi=(F(290)-21*F(x+1,s))/52,(F(290)-21*F(x,s))/52
window=(hi+F(1,10**9),lo+F(1,10**8))
@cache
def arm(w):
    p=tuple(map(int,w))
    if context.scan(p) is None:return None
    a,b=(context.endpoint_outer(p, low, 28) for low in (True,False))
    return a[0],b[1]
def frontier(root,tol):
    todo=[tuple(root.split('/'))]; out=[]; checked=0;maxdepth=0
    while todo:
        w,v=todo.pop()
        A,R=arm(w),arm(v)
        if A is None or R is None:continue
        checked+=1; assert checked<=150000
        a,b=3+A[0]+R[0],3+A[1]+R[1]
        if a>window[1] or b<window[0]:continue
        if b-a<=tol:
            out.append((max(a,window[0]),min(b,window[1])))
            maxdepth=max(maxdepth,len(w)+len(v))
        elif A[1]-A[0]>=R[1]-R[0]:todo.extend((w+d,v) for d in '123')
        else:todo.extend((w,v+d) for d in '123')
    return out,[checked,len(out),maxdepth]
def gaps(pieces):
    right=window[0]; excluded=[]
    for a,b in sorted(pieces):
        if right<a:excluded.append((right,a))
        right=max(right,b)
    if right<window[1]:excluded.append((right,window[1]))
    return sorted(excluded,key=lambda p:p[1]-p[0],reverse=True)
roots=('1121/1211','1132/1213')
out={}
for tol in (F(1,10**9),F(1,10**10)):
    both=[]; res={}
    for root in roots:
        hulls,counts=frontier(root,tol); both.extend(hulls)
        miss=gaps(hulls)
        res[root]=dict(counts=counts,gaps=len(miss),maxgap=[[str(a),str(b)] for a,b in miss[:1]])
    miss=gaps(both)
    res['union']=dict(gaps=len(miss),maxgap=[[str(a),str(b)] for a,b in miss[:1]])
    out[str(tol)]=res
print(json.dumps(out,indent=2))
