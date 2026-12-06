"""Raw centered sum when the two infinite arms obey different languages."""
from functools import cache
from itertools import combinations
from fractions import Fraction as Q
import json,time
D='123'
def language(B):
 P={w[:i] for w in B for i in range(len(w))}
 @cache
 def ctx(w):return max((p for p in P if w.endswith(p)),key=len)
 @cache
 def step(s,j):return None if any((s+j).endswith(w) for w in B) else ctx(s+j)
 V={s for s in P if not any(w in s for w in B)}
 while (W:={s for s in V if any(step(s,j) in V for j in D)})!=V:V=W
 @cache
 def end(s,t):
  z='';seen={}
  while (s,t) not in seen:
   seen[s,t]=len(z);j=next(j for j in (D[::-1] if t else D) if step(s,j) in V)
   z+=j;s=step(s,j);t^=1
  k=seen[s,t]
  return z[:k],z[k:]
 def rbound(w):
  a,b=Q(0),Q(1)
  for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
  return a,b
 @cache
 def extreme(w,h):
  p,q=end(ctx(w),len(w)%2^(not h));return rbound((w+p+q*60)[:57]),(w+p,q)
 return extreme,lambda w:[w+j for j in D if step(ctx(w),j) in V]

def trial(A,B,L,H,maxdepth=58,node_limit=18000):
 ae,an=A;be,bn=B
 todo=[('','',0)];n=0;remain=0
 while todo and n<node_limit:
  u,v,k=todo.pop();n+=1
  (al,a0),(ah,a1),(bl,b0),(bh,b1)=ae(u,False),ae(u,True),be(v,False),be(v,True)
  if 3+ah[1]+bh[1]<=L or 3+al[0]+bl[0]>=H:continue
  for U,V,ap,bp in [(al,bl,a0,b0),(ah,bh,a1,b1)]:
   if L<3+U[0]+V[0]<=3+U[1]+V[1]<H:
    return dict(result='attained_raw',arms=[u,v],periods=[ap,bp],approx=float(3+U[0]+V[0]),visited=n,lo=str(3+U[0]+V[0]),hi=str(3+U[1]+V[1]))
  if k==maxdepth:remain+=1;continue
  if ah[1]-al[0]>=bh[1]-bl[0]:todo.extend((j,v,k+1) for j in an(u))
  else:todo.extend((u,j,k+1) for j in bn(v))
 return dict(result='open' if todo or remain else 'excluded_raw',visited=n,unresolved=len(todo)+remain)

if __name__=='__main__':
 names={'old':'131,132,231','alternate':'131,213,312,313','relax':'131,2132,2312,2313,3132'}
 tests={'slit':('4.128222908932552','4.128222908945686'),'cross41':('4.09999','4.10001')}
 for (a,a0),(b,b0) in combinations(names.items(),2):
  A=language(set(a0.split(',')));B=language(set(b0.split(',')))
  for tag,xy in tests.items():
   L,H=map(Q,xy);parts=[trial(A,B,L+(H-L)*i/9,L+(H-L)*(i+1)/9) for i in range(9)]
   print(json.dumps(dict(arms=[a,b],tag=tag,parts=parts)),flush=True)
