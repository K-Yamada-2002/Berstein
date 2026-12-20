"""Exact finite hull screening at wave1s background B, not membership."""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from math import isqrt
import json,sys
d=Path('research/2026-12-20-width')
sys.path.insert(0,str(d.resolve()))
from chart import Chart,digits
B="1313 3131 21312 111312 213111 13121".split()
bans=tuple(sorted(set(B)|{w[::-1] for w in B}))
c=Chart(bans,419,208,'2.42',split=("11","12","21","111"),group='23')
s=10**45
x=isqrt(10*s*s)
lo,hi=(F(290)-21*F(x+1,s))/52,(F(290)-21*F(x,s))/52
@cache
def arm(w):
    p=digits(w)
    if c.lg.scan(p) is None:return None
    a,b=(c.lg.endpoint_outer(p, low, 45) for low in (True,False))
    return a[0],b[1]
wave=json.loads(Path(__file__).with_name('wave.json').read_text())
out={}
for group in wave['receipts'].values():
 for record in group['selected']:
    root=record['root']
    if not record['passed']:continue
    levels=[tuple(root.split('/'))]
    trace=[]
    for n in range(0,26):
        nxt=[]; total=0
        for w,v in levels:
            A,R=arm(w),arm(v)
            if A is None or R is None:continue
            total+=1
            if 3+A[0]+R[0]>hi or 3+A[1]+R[1]<lo:continue
            if A[1]-A[0]>=R[1]-R[0]:nxt.extend((w+d,v) for d in '123')
            else:nxt.extend((w,v+d) for d in '123')
        trace.append([total,len(nxt)//3])
        levels=nxt
        if not levels:break
    out[root]=trace
print(json.dumps(out,indent=2))
