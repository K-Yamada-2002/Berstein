"""Exact outer exclusion from a rooted one-sided language product."""
from fractions import Fraction as F
from functools import cache
from itertools import product
import json,sys
B=tuple(sys.argv[1].split(','));root=tuple(tuple(w.split('/'))for w in sys.argv[2].split(','))
lo,hi=map(F,sys.argv[3:5]);D=int(sys.argv[5]); A='123'
J=F(5,19),F(19,24)
assert all(J[0]<=1/(d+J[1])<=1/(d+J[0])<=J[1]for d in (1,2,3))
assert all(1/(d+J[0])<1/(d-1+J[1])for d in (2,3))
P={w[:i]for w in B for i in range(len(w))};assert ''in P
@cache
def go(w,d):
 w=w+d
 if any(x in w for x in B):return None
 return max((x for x in P if w.endswith(x)),key=len)
live={w for w in P if not any(x in w for x in B)}
while True:
 new={s for s in live if any(go(s,d) in live for d in A)}
 if live==new:break
 live=new
@cache
def label(s,maximize):
 w=''
 for _ in range(50):
  for d in A if maximize else A[::-1]:
   z=go(s,d)
   if z in live:break
  w+=d;s=z;maximize=not maximize
 return box(w,J)
@cache
def box(w,X):
 a,b=X
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def key(w):return max((s for s in P if w.endswith(s)),key=len)
@cache
def hull(w):
 s=key(w); assert s in live
 X=label(s,bool(len(w)%2));Y=label(s,not len(w)%2)
 V=box(w,(X[0],Y[1]))if len(w)%2==0 else box(w,(Y[0],X[1]))
 return V
todo=list(root);vis=unresolved=0
while todo:
 p,q=todo.pop();vis+=1
 a,b=hull(p);c,d=hull(q)
 if 3+b+d<lo or hi<3+a+c:continue
 if len(p)==len(q)==D:unresolved+=1;continue
 left=len(q)==D or len(p)<D and b-a>=d-c
 for z in A:
  u=p if left else q
  if go(key(u),z)in live:
   todo.append((p+z,q)if left else(p,q+z))
print(json.dumps(dict(bans=B,root=root,bounds=[str(lo),str(hi)],nodes=vis,depth=D,unresolved=unresolved,status='rooted_exclusion_only' if unresolved==0 else 'not_excluded')))
