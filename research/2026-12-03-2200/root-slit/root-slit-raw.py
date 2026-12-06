"""Branch-and-bound on actual ternary legal tails, independent of Hall charts.
A negative result is only about this fixed-root language, never the spectra.
"""
from collections import deque
from functools import cache
from fractions import Fraction as F
import json,sys
raw,root,lo,hi,limit,depth=sys.argv[1:]
B=tuple(raw.split(','));L,R=root.split('/');lo,hi=F(lo),F(hi);limit,depth=int(limit),int(depth)
P=sorted({w[:i]for w in B for i in range(len(w))},key=lambda u:(-len(u),u))
def good(w):return not any(z in w for z in B)
assert all(good(w) for w in (L,R))
@cache
def st(w):return next(s for s in P if w.endswith(s))
def cf(w,t):
 for d in reversed(w):t=1/(int(d)+t)
 return t
def grow(x):
 return [d for d in '123'if good(x+d)]
@cache
def greedy(s,hi):
 w=''
 for _ in range(30):
  order='123' if hi else '321'
  d=next(d for d in order if good(s+d))
  w+=d;s=st(s+d);hi=not hi
 return w
J=(F(1,4),F(4,5))
def hull(w):
 a,b=J;m=st(w)
 assert cf('3',a)<cf('2',b) and cf('2',a)<cf('1',b)
 o=(greedy(m,len(w)%2==1),greedy(m,len(w)%2==0))
 return min(cf(w,x)for x in J),max(cf(w,x)for x in J)
H=cache(hull)
Q=[(L,R)];n=0;pruned=0;unresolved=0;hit=None;worst=0
while Q and n<limit:
 p,q=Q.pop();n+=1
 a,b=H(p);c,d=H(q);l=3+a+c;r=3+b+d
 if r<lo or hi<l:pruned+=1;continue
 worst=max(worst,len(p)+len(q))
 if lo<=l<=r<=hi:
  # Every legal suffix extends, proved for this alphabet and ban set.
  assert all(grow(s)for s in P if good(s))
  hit=[p,q,str(l),str(r)]
  break
 if len(p)+len(q)>=depth:unresolved+=1;continue
 i=(b-a>=d-c)
 if i:Q.extend((p+t,q)for t in grow(st(p)))
 else:Q.extend((p,q+t)for t in grow(st(q)))
print(json.dumps(dict(root=root,claim=[str(lo),str(hi)],visited=n,pruned=pruned,maximum_total_depth=worst,
  capped=bool(Q) or bool(unresolved),at_depth_limit=unresolved,remaining=len(Q),
  model_excluded=not(hit or Q or unresolved),legal_cylinder_contained=hit)))
