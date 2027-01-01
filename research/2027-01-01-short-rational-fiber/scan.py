"""Discovery of possible classical rational exclusions by necessary CF language.
A miss is a complete finite DAG (requires independent replay).
A hit is only a cycle of an outer language, not a claim of membership.
"""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from random import Random
from math import gcd
import json,sys,time
J=F(5,19),F(19,24)
D='123'
@lru_cache(None)
def interval(w):
 l,h=J
 for d in reversed(w):l,h=1/(int(d)+h),1/(int(d)+l)
 return l,h
def necessary(T,length):
 # Enumerate minimal contiguous words containing an impossible local
 # height, and no previously forbidden proper factor.
 ban=set();level=['']
 for n in range(1,length+1):
  nxt=[]
  for u in level:
   for d in D:
    w=u+d
    if any(w.endswith(b)for b in ban):continue
    if any(3+interval(w[:i][::-1])[0]+interval(w[i+1:])[0]>T for i,d0 in enumerate(w)if d0=='3'):
     ban.add(w);continue
    nxt.append(w)
  level=nxt
 return sorted(ban)
def graph(B):
 S=sorted({''}|{w[:i]for w in B for i in range(len(w))},key=lambda w:(-len(w),w))
 @lru_cache(None)
 def phi(w):return next(s for s in S if w.endswith(s))
 E={s:{int(d):phi(s+d)for d in D if not any((s+d).endswith(b)for b in B)}for s in S}
 live=set(S)
 while True:
  n={s for s in live if any(y in live for y in E[s].values())}
  if n==live:break
  live=n
 E={s:{d:y for d,y in E[s].items()if y in live}for s in live}
 Q=1<<40
 H={}
 for s in E:
  ends=[]
  for low in (True,False):
   w='';q=s
   for i in range(30):
    d=(max if (i%2==0)==low else min)(E[q]);w+=str(d);q=E[q][d]
   z=interval(w)[not low]*Q
   ends.append(z.numerator//z.denominator if low else -(-z.numerator//z.denominator))
  H[s]=tuple(ends)
 return E,H,phi('3'),Q
def scan(T,E,H,s0,Q,limit):
 n,p=T.denominator,T.numerator
 # residual tuple A,B,C,E for A*x*y+B*x+C*y+E
 root=(0,n,n,3*n-p,s0,s0)
 def canon(a,b,c,d,s,t):
  if (a or b or c or d)<0:a,b,c,d=-a,-b,-c,-d
  return a,b,c,d,s,t
 def possible(key):
  a,b,c,d,s,t=key
  vals=[a*x*y+b*x*Q+c*y*Q+d*Q*Q for x in H[s]for y in H[t]]
  return min(vals)<=0<=max(vals)
 def children(key,lhs):
  a,b,c,d,s,t=key;links=[]
  for k,z in E[s if lhs else t].items():
   new=canon(c,d,a+k*c,b+k*d,z,t)if lhs else canon(b,a+k*b,d,c+k*d,s,z)
   if possible(new):links.append((new,k))
  return links
 seen={};todo=[];path=[]
 if not possible(root):return 'miss',0,0
 todo=[(root,1,0,1,0,False)] # key, denominators and previous, exit flag
 while todo:
  key,l,lp,r,rp,end=todo.pop()
  if end:
   assert seen[key]==1;seen[key]=2;continue
  if key in seen:
   if seen[key]==1:return 'hit',len(seen),len(todo)
   continue
  if len(seen)>=limit:return 'limit',len(seen),len(todo)
  seen[key]=1;lhs=l<=r
  todo.append((key,l,lp,r,rp,True))
  for new,k in children(key,lhs):
   if lhs:todo.append((new,k*l+lp,l,r,rp,False))
   else:todo.append((new,l,lp,k*r+rp,r,False))
 return 'miss',len(seen),0
if __name__=='__main__':
 length=int(sys.argv[1]);n=int(sys.argv[2]);seed=int(sys.argv[3]);R=Random(seed)
 tlo,tmax=map(F,sys.argv[4:6])
 # Uniform necessary words for all t<=tmax
 B=necessary(tmax,length);E,H,s0,Q=graph(B)
 print(json.dumps(dict(bans=B,states=len(E),tmax=str(tmax))),flush=True)
 for j in range(n):
  q=R.randrange(221,1501);pmin=(tlo*q).numerator//(tlo*q).denominator+1;pmax=(tmax*q).numerator//(tmax*q).denominator
  if pmin>pmax:continue
  p=R.randint(pmin,pmax)
  if gcd(p,q)!=1:continue
  T=F(p,q);z=scan(T,E,H,s0,Q,500000)
  print(json.dumps(dict(t=str(T),status=z[0],states=z[1],pending=z[2])),flush=True)
