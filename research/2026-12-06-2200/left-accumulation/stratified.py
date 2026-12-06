"""Find one exact eventual-2 witness in each rational bin without DFS sampling bias."""
from fractions import Fraction as Q
from math import isqrt
from functools import lru_cache
import argparse,json,time,pathlib
p=argparse.ArgumentParser()
p.add_argument('lo',type=Q);p.add_argument('hi',type=Q);p.add_argument('bins',type=int)
p.add_argument('output',type=pathlib.Path);p.add_argument('--depth',type=int,default=25)
p.add_argument('--budget',type=int,default=4000)
a=p.parse_args()
B=['1313','3131','21312','311131213','312131113','131212131','3121213','21311131212']
W=('11133','12132')
S=10**57; k=isqrt(2*S*S)
X=(k-S,S);Y=(k-S+1,S)
def cf(w,z):
 n,d=z
 for e in w[::-1]:n,d=d,int(e)*d+n
 return Q(n,d)
@lru_cache(90000)
def info(w):
 piv=sorted(cf(w,x)for x in [(1,4),(4,5)])
 pad=next((q for q in ('','1','2','3','12','21')if not any(b in w+q+'2'*len(max(B,key=len)) for b in B)),None)
 x=None if pad is None else sorted((cf(w+pad,X),cf(w+pad,Y)))
 ext=[w+d for d in '123' if not any((w+d).endswith(b) for b in B)]
 return piv,x,pad,ext
def solve(lo,hi):
 todo=[W];piv=(lo+hi)/2;tested=0
 while todo and tested<a.budget:
  w,z=todo.pop();tested+=1
  ((wa,wb),x,u,ex),((za,zb),y,v,ey)=map(info,(w,z))
  if wa+za+3>=hi or wb+zb+3<=lo:continue
  if x and y and lo<x[0]+y[0]+3 and x[1]+y[1]+3<hi:
   return tested,(w+u,z+v)
  if len(w)==len(z)==a.depth:continue
  if len(z)==a.depth or len(w)<a.depth and wb-wa>=zb-za: nxt=[(q,z)for q in ex]
  else:nxt=[(w,q)for q in ey]
  def priority(pair):
   A,B=[info(x)[0]for x in pair];return abs((sum(A)+sum(B))/2+3-piv)
  todo.extend(sorted(nxt,key=priority,reverse=True))
 return tested,None
t0=time.monotonic()
holes=[];total=0; fill=0
with a.output.open('w') as f:
 for i in range(a.bins):
  l=a.lo+(a.hi-a.lo)*i/a.bins;h=l+(a.hi-a.lo)/a.bins
  v,z=solve(l,h);total+=v
  if z is None:holes.append(i)
  else:f.write(f'{i} {z[0]} {z[1]}\n');fill+=1
print(json.dumps(dict(range=list(map(str,[a.lo,a.hi])),bins=a.bins,full=fill==a.bins,witnesses=fill,missing=holes,
   max_depth=a.depth,node_budget=a.budget,total_visits=total,seconds=time.monotonic()-t0,bans=B,root=W),indent=2))
