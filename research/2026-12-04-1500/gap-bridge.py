from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from collections import deque
import json
B=('1313','21312','311131213','312131113','3131','12121')
J=(F(1,4),F(4,5))
lo,hi=map(F,['4.37324882161','4.37324882207'])
def good(w):return not any(q in w for q in B)
def kids(w):return (w+c for c in '123' if good(w+c))
@lru_cache(None)
def box(w):
 a,b=J
 for c in reversed(w):a,b=1/(int(c)+b),1/(int(c)+a)
 return a,b
@lru_cache(None)
def opt(w,maximize):
 v=w
 for i in range(36):
  x=sorted(kids(v),reverse=maximize!=(len(v)%2==0))
  assert x
  v=x[0]
 return box(v)[1 if maximize else 0]
q=deque([('11133','12132')]); leaves=nodes=0; up,down=None,None
while q:
 a,b=q.popleft();nodes+=1
 u=3+opt(a,False)+opt(b,False);v=3+opt(a,True)+opt(b,True)
 if v<=lo:
  leaves+=1;down=(v,a,b) if down is None or v>down[0] else down;continue
 if u>=hi:
  leaves+=1;up=(u,a,b) if up is None or u<up[0] else up;continue
 assert len(a)+len(b)<58 and nodes<200000
 x,y=box(a);s,t=box(b)
 if y-x>=t-s:q.extend((w,b)for w in kids(a))
 else:q.extend((a,w)for w in kids(b))
print(json.dumps(dict(excluded=[str(lo),str(hi)],nodes=nodes,leaves=leaves,closest=[(str(down[0]),*down[1:]),(str(up[0]),*up[1:])])),flush=True)
for left,right in [('11133','12133'),('1113331','121332')]:
 q=deque([(left,right)]); n=0
 while q and n<200000:
  a,b=q.popleft();n+=1
  x,y=box(a);s,t=box(b)
  if 3+y+t<=lo or 3+x+s>=hi:continue
  if 3+x+s>lo and 3+y+t<hi and good(a+'2'*9) and good(b+'2'*9):
   print(json.dumps(dict(witness=[a,b],nodes=n,hull=[str(3+x+s),str(3+y+t)],approx=[float(3+x+s),float(3+y+t)])),flush=True);break
  if len(a)+len(b)>=60:continue
  if y-x>=t-s:q.extend((w,b)for w in kids(a))
  else:q.extend((a,w)for w in kids(b))
 else:print(json.dumps(dict(no_hit=[left,right],nodes=n)))
