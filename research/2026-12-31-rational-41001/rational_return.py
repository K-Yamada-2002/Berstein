"""Find legal periodic paired returns at a rational height with safe five bans."""
from fractions import Fraction as F
import json,sys
from scan import graph
B=['131','2132','2312','2313','3132']
E,H,_,Q=graph(B)
def phi(w):return next(s for s in sorted(E,key=lambda x:-len(x))if w.endswith(s))
def canon(a,b,c,d,s,t):
 if (a or b or c or d)<0:a,b,c,d=-a,-b,-c,-d
 return a,b,c,d,s,t
def possible(key):
 a,b,c,d,s,t=key
 vals=[a*x*y+b*x*Q+c*y*Q+d*Q*Q for x in H[s]for y in H[t]]
 return min(vals)<=0<=max(vals)
def child(key,side,k):
 a,b,c,d,s,t=key
 if side==0:
  if k not in E[s]:return None
  z=E[s][k];return canon(c,d,a+k*c,b+k*d,z,t)
 if k not in E[t]:return None
 z=E[t][k];return canon(b,a+k*b,d,c+k*d,s,z)
def nexts(key,l,lp,r,rp,both=False):
 rows=[]
 for side in (0,1) if both else ((0,)if l<=r else (1,)):
  for d in (1,2,3):
   nxt=child(key,side,d)
   if nxt is None or not possible(nxt):continue
   ds=(d*l+lp,l,r,rp) if side==0 else (l,lp,d*r+rp,r)
   rows.append((nxt,ds,(side,d)))
 return rows
def mat(w):
 a,b,c,d=1,0,0,1
 for t in w:a,b,c,d=b,a+int(t)*b,d,c+int(t)*d
 return a,b,c,d
def root(T,u,v):
 a,b,c,d=0,T.denominator,T.denominator,3*T.denominator-T.numerator
 for k in map(int,u):a,b,c,d=c,d,a+k*c,b+k*d
 for k in map(int,v):a,b,c,d=b,a+k*b,d,c+k*d
 key=canon(a,b,c,d,phi(u),phi(v));_,_,lc,ld=mat(u);_,_,rc,rd=mat(v)
 return key,(ld,lc,rd,rc)
def find_cycle(T,u,v,limit):
 K,ds=root(T,u,v)
 if not possible(K):return None
 active={K:0};dead=set();stack=[(K,ds,None,iter(nexts(K,*ds)))]
 n=0
 while stack:
  key,ds,ed,it=stack[-1]
  try:new,ds2,ed2=next(it)
  except StopIteration:
   dead.add(key);active.pop(key);stack.pop();continue
  if new in dead:continue
  if new in active:
   at=active[new]
   cycle_edges=[x[2]for x in stack[at+1:]]+[ed2]
   prefix_edges=[x[2]for x in stack[1:at+1]]
   return dict(prefix_edges=prefix_edges,cycle_edges=cycle_edges,cycle_keys=[x[0]for x in stack[at:]],cycle_den=[x[1]for x in stack[at:]],states=n+1)
  n+=1
  if n>=limit:return dict(limit=n)
  active[new]=len(stack);stack.append((new,ds2,ed2,iter(nexts(new,*ds2))))
 return dict(miss=n)
def words(edges):
 return [''.join(str(d)for j,d in edges if j==i)for i in (0,1)]
def alternate(target,ds0,first,limit):
 # Search route starting with a distinct move; allow both directions
 # if needed, but bound residual matrix entries to avoid one-arm starvation.
 n=0;dead=set();active={target};stack=[(target,ds0,None,iter((r for r in nexts(target,*ds0,both=True)if r[2]!=first)))]
 cap=4*int(sys.argv[1].split('/')[-1]) if '/' in sys.argv[1] else 100000
 while stack:
  key,ds,ed,it=stack[-1]
  try:new,ds2,ed2=next(it)
  except StopIteration:
   dead.add(key);active.remove(key);stack.pop();continue
  if new==target:return [x[2]for x in stack[1:]]+[ed2]
  if new in active or new in dead or max(map(abs,new[:4]))>cap:continue
  n+=1
  if n>=limit:return None
  active.add(new);stack.append((new,ds2,ed2,iter(nexts(new,*ds2))))
 return None
if __name__=='__main__':
 T=F(sys.argv[1]);limit=int(sys.argv[2]);u,v=sys.argv[3:5]
 ans=find_cycle(T,u,v,limit)
 if not ans or 'cycle_edges'not in ans:print(json.dumps(ans));raise SystemExit
 pre=ans['prefix_edges'];cyc=ans['cycle_edges']
 ans0=dict(t=str(T),prefix=[u+words(pre)[0],v+words(pre)[1]],returns=[words(cyc)],states=ans['states'])
 print(json.dumps(ans0),flush=True)
 # Try up to 20 branch vertices, rotating a loop accordingly.
 trials=0
 for i,key in enumerate(ans['cycle_keys']):
  ds=ans['cycle_den'][i];first=cyc[i]
  if not any(row[2][0]==first[0] and row[2]!=first for row in nexts(key,*ds,both=True)):continue
  trials+=1
  z=alternate(key,ds,first,limit)
  if not z:continue
  a=words(cyc[i:]+cyc[:i]);b=words(z);p=words(pre+cyc[:i])
  if not all(a+b) or (a[0][0]==b[0][0] and a[1][0]==b[1][0]):continue
  print(json.dumps(dict(t=str(T),prefix=[u+p[0],v+p[1]],returns=[a,b],trials=trials,states=ans['states'])),flush=True);break
  if trials>=20:break
