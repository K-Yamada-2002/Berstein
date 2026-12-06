"""Exact raw projections for selected ternary length-three grammars, not spectral exclusions."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import json,sys,time
D='123'
C=('',*D,*map(''.join,product(D,repeat=2)))
def trial(bans,L,H,root=('', ''),maxdepth=54,node_limit=15000):
 @cache
 def step(s,j):return None if s+j in bans else (s+j)[-2:]
 V=set(C)
 while (V1:={s for s in V if any(step(s,j) in V for j in D)})!=V:V=V1
 @cache
 def end(s,t):
  z=''
  for _ in range(45):
   j=next(j for j in (D[::-1] if t else D) if step(s,j) in V)
   z+=j;s=step(s,j);t^=1
  return z
 def rbound(w):
  a,b=Q(0),Q(1)
  for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
  return a,b
 @cache
 def extreme(w,h):
  q=end(w[-2:],len(w)%2^(not h));return rbound(w+q)
 todo=[(*root,0)];n=0;remain=0
 while todo and n<node_limit:
  u,v,k=todo.pop();n+=1
  if u[-2:] not in V or v[-2:] not in V:continue
  al,ah,bl,bh=extreme(u,False),extreme(u,True),extreme(v,False),extreme(v,True)
  if 3+ah[1]+bh[1]<=L or 3+al[0]+bl[0]>=H:continue
  for nm,A,B in [('lower',al,bl),('upper',ah,bh)]:
   if L<3+A[0]+B[0]<=3+A[1]+B[1]<H:
    return dict(result='attained_raw',arms=[u,v],which=nm,approx=float(3+A[0]+B[0]),visited=n,lo=str(3+A[0]+B[0]),hi=str(3+A[1]+B[1]))
  if k==maxdepth:remain+=1;continue
  if ah[1]-al[0]>=bh[1]-bl[0]:
   todo.extend((u+j,v,k+1) for j in D if step(u[-2:],j) in V)
  else:todo.extend((u,v+j,k+1) for j in D if step(v[-2:],j) in V)
 return dict(result='open' if todo or remain else 'excluded_raw',visited=n,unresolved=len(todo)+remain)

if __name__=='__main__':
 data=json.loads(Path('../../../berstein_work/near41_fullseed_20261129/count-short-bans-general.json').read_text()) if len(sys.argv)<2 else json.loads(Path(sys.argv[1]).read_text())
 L,H=map(Q,('4.128222908932552','4.128222908945686')); m=9
 for group in data:
  for _,cap,_,bans in group['at_412']:
   t=time.monotonic(); central=trial(set(bans),L,H)
   parts=[trial(set(bans),L+(H-L)*i/m,L+(H-L)*(i+1)/m) for i in range(m)] if central['result']=='attained_raw' else []
   print(json.dumps(dict(bans=bans,cap=cap,central=central,uniform_parts=parts,seconds=time.monotonic()-t)),flush=True)
