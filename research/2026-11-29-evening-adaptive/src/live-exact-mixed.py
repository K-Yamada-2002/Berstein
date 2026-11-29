"""Exact raw projections for selected ternary length-three grammars, not spectral exclusions."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import json,sys,time
D='123'
C=('',*D,*map(''.join,product(D,repeat=2)))
def trial(bans,L,H,root=('', ''),maxdepth=54,node_limit=15000):
 P={w[:i] for w in bans for i in range(len(w))}
 @cache
 def ctx(w):return max((p for p in P if w.endswith(p)),key=len)
 @cache
 def step(s,j):return None if any((s+j).endswith(w) for w in bans) else ctx(s+j)
 V={s for s in P if not any(w in s for w in bans)}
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
  q=end(ctx(w),len(w)%2^(not h));return rbound(w+q)
 todo=[(*root,0)];n=0;remain=0
 while todo and n<node_limit:
  u,v,k=todo.pop();n+=1
  if ctx(u) not in V or ctx(v) not in V:continue
  al,ah,bl,bh=extreme(u,False),extreme(u,True),extreme(v,False),extreme(v,True)
  if 3+ah[1]+bh[1]<=L or 3+al[0]+bl[0]>=H:continue
  for nm,A,B in [('lower',al,bl),('upper',ah,bh)]:
   if L<3+A[0]+B[0]<=3+A[1]+B[1]<H:
    return dict(result='attained_raw',arms=[u,v],which=nm,approx=float(3+A[0]+B[0]),visited=n,lo=str(3+A[0]+B[0]),hi=str(3+A[1]+B[1]))
  if k==maxdepth:remain+=1;continue
  if ah[1]-al[0]>=bh[1]-bl[0]:
   todo.extend((u+j,v,k+1) for j in D if step(ctx(u),j) in V)
  else:todo.extend((u,v+j,k+1) for j in D if step(ctx(v),j) in V)
 return dict(result='open' if todo or remain else 'excluded_raw',visited=n,unresolved=len(todo)+remain)

if __name__=='__main__':
 data=json.loads(Path("mixed-shortlist.json").read_text())['shortlist']
 L,H=map(Q,('4.128222908932552','4.128222908945686')); m=9
 for v in data:
  bans=set(v['bans']); central=trial(bans,L,H)
  parts=[trial(bans,L+(H-L)*i/m,L+(H-L)*(i+1)/m) for i in range(m)] if central['result']=='attained_raw' else []
  print(json.dumps(dict(bans=v['bans'],cap=v['cap_display'],central=central,uniform_parts=parts)),flush=True)
