"""Construct rational certificates: both selected arms have dim_H > 1/2."""
import sys,json
from fractions import Fraction as F
from itertools import product
from collections import deque
from pathlib import Path
A='123';UNIT=10**10
def sols(B,k,roots):
 W=max(map(len,B))-1
 def ok(s):return not any(b in s for b in B)
 D={w:{} for t in product(A,repeat=W) if ok(w:=''.join(t))}
 for s in D:D[s]={d:(s+d)[-W:] for d in A if ok(s+d)}
 def reach(s):
  V={s};Q=[s]
  for q in Q:
   for t in D[q].values():
    if t not in V:Q.append(t);V.add(t)
  return V
 H={s:reach(s) for s in D}; SCCs=[]
 while H:
  s=min(H);T=H[s]
  S=sorted(t for t in T if s in (H[t] if t in H else reach(t)))
  for t in S:H.pop(t)
  if len(S)>1 or s in D[s].values():SCCs.append(S)
 out=[]
 reachable=None
 for S in SCCs:
  if not all(S[0] in reach(r[-W:]) for r in roots):continue
  I={s:j for j,s in enumerate(S)};M=[[0]*len(S) for _ in S]
  for j,s in enumerate(S):
   def visit(t,n,c,d):
    if n==k:M[j][I[t]]+=5*UNIT//(5*d+4*c)
    else:
     for x,u in D[t].items():
      if u in I:visit(u,n+1,d,c+int(x)*d)
   visit(s,0,0,1)
  v=[10**8]*len(S)
  for _ in range(120):
   U=[sum(a*b for a,b in zip(x,v))for x in M]
   assert min(U)>0
   z=min(F(x,UNIT*y) for x,y in zip(U,v))
   if z>1:
    out.append(dict(block=k,contexts=S,matrix=M,weights=v,multiplier_lower=str(z),approx=float(z),unit=UNIT,roots=roots))
    break
   v=[max(1,10**8*x//max(U))for x in U]
 return max(out,key=lambda o:F(o['multiplier_lower'])) if out else None
if __name__=='__main__':
 for r in json.load(open(sys.argv[1]))['guards']:
  z=None
  for k in (2,3,4,5,6,8,10):
   z=sols(r['bans'],k,r['root'])
   if z:break
  print(json.dumps(dict(rank=r['rank'],bans=r['bans'],certificate=z)),flush=True)
