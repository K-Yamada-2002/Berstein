"""Greedy guarded chain of inner-rounded convex hulls only, not Cantor coverage."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from functools import cache
from math import isqrt
import json,sys,subprocess
d=Path('research/2026-12-20-width')
sys.path.insert(0,str(d.resolve()))
from chart import Chart,digits,cf_matrix,ratio_cuts,UNIT
from bisect import bisect_right
B="1313 3131 21312 111312 213111 13121".split()
bans=tuple(sorted(set(B)|{w[::-1] for w in B}))
c=Chart(bans,419,208,'2.42',split=("11","12","21","111"),group='23')
@cache
def arm(w):
    p=digits(w)
    if c.lg.scan(p) is None:return None
    (ml,mh),(Ml,Mh)=(c.lg.endpoint_outer(p,low,36) for low in (True,False))
    return (mh,Ml,Ml-mh,Mh-ml)
@cache
def physical(w):
    p=digits(w)
    i=c.index.get(c.key(p))
    if i is None:return False
    _,_,d,r=cf_matrix(p)
    lo,hi=c.shapes[i]
    return lo*d<=r*UNIT<=hi*d

cuts=ratio_cuts(c.width,1,c.scale)
r={n:[(''.join(w),a) for w in product('123',repeat=n) if (a:=arm(''.join(w))) is not None and physical(''.join(w))] for n in (4,5,6,7)}
s=10**35;x=isqrt(10*s*s);front=(F(290)-21*F(x,s))/52+F(1,10**12)
stop=F('4.311899782449943136')
X=[]
for i,j in ((4,4),(4,5),(4,6),(4,7),(5,5),(5,6),(5,7),(6,6),(6,7),(7,7)):
 for ((w,(l,h,a,A)),(v,(m,M,b,B))) in product(r[i],r[j]):
  if i==j and v<w:continue
  if min(a,b)*10<max(A,B):continue
  if w!=v:
   lower,upper=(b/A,B/a) if a>=b else (a/B,A/b)
   k=bisect_right(cuts,UNIT*lower)-1
   if not 0<=k<c.width or upper*UNIT>cuts[k+1]:continue
  f,e=3+l+m,3+h+M
  if e>front and f<stop:X.append((e,f,w,v))
X.sort(reverse=True)
def survives(w,v,level,depth=20):
    active=[(w,v)]
    for k in range(depth):
        nxt=[]
        for a,b in active:
            A,R=arm(a),arm(b)
            if A is None or R is None:continue
            # Separate outward bounds for rejection (arm keeps inward bounds).
            x=c.lg.endpoint_outer(digits(a),True,36)[0]+c.lg.endpoint_outer(digits(b),True,36)[0]+3
            y=c.lg.endpoint_outer(digits(a),False,36)[1]+c.lg.endpoint_outer(digits(b),False,36)[1]+3
            if not x<=level<=y:continue
            if A[2]>=R[2]:nxt.extend((a+d,b) for d in "123")
            else:nxt.extend((a,b+d) for d in "123")
        active=nxt
        if not active:return 0
    return len(active)//3

selected=[]
rejected=[]
while front<stop:
    # Start a little inside the previous hull rather than only touching its upper bound.
    level=F(front*10**13//1,10**13)
    cand=[(right,left,w,v) for right,left,w,v in X if left<=level<=front<right]
    for right,left,w,v in cand[:24]:
        count=survives(w,v,level)
        if not count:
            rejected.append((w+'/'+v,str(level)))
            continue
        args=[str(level),'24',w+'/'+v,','.join(bans)]
        p=subprocess.run([sys.executable,'-B','-S',str(d.parent/'2026-12-04-finite-guard/finite-guard.py'),*args],capture_output=True)
        v1=json.loads(p.stdout)
        if not v1['passed']:continue
        v2=json.loads(subprocess.check_output(['node',str(d.parent/'2026-12-04-finite-guard/check-directed.mjs'),*args]))
        assert v2['passed']
        selected.append(dict(root=f"{w}/{v}",guard=str(level),hull=[float(left),float(right)],finite_survivors=count));front=right;break
    else: break
print(json.dumps(dict(states=c.n,roots=len(X),reached=float(front),hull_chain=selected,rejected_at_guard=rejected,proof_of_interval=False),indent=2))
