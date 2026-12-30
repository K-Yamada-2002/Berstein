"""Quantitative exclusion near 4.1 for particular rooted tail languages only."""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd
import importlib.util,json,sys
p=importlib.util.spec_from_file_location('vf',str(Path(sys.argv[1]).resolve()))
v=importlib.util.module_from_spec(p);p.loader.exec_module(v)
A=['12123121231211','2123313312111']
B=['1212312123122','2123313312121']
D='123';J=v.J
def solve(R,l,r):
 P=sorted({''}|{a[:n] for a in R for n in range(len(a))},key=lambda x:(-len(x),x))
 @cache
 def ctx(w):return next(t for t in P if w.endswith(t))
 def legal(w):return not any(a in w for a in R)
 E={s:{d:ctx(s+d) for d in D if legal(s+d)} for s in P}
 live=set(E)
 while True:
  n={a for a in live if set(E[a].values())&live}
  if n==live:break
  live=n
 E={s:{d:j for d,j in E[s].items() if j in live} for s in live}
 @cache
 def side(s,order):
  u='';flag=order
  for k in range(52):
   d=(max if flag else min)(E[s]);u+=d;s=E[s][d];flag=not flag
  return sorted(v.app(v.Mat(u),a) for a in J)[not order]
 def bounds(a,b):
  return [(side(a,True),side(a,False)),(side(b,True),side(b,False))]
 def min_res(x):
  (a,b),(c,d)=bounds(x[0],x[1]);K,L,M,N=x[2]
  h=[(M*y+N)*z-K*y-L for y,z in product((a,b),(c,d))]
  return max(min(h),-max(h),F(0))
 def splitter(row):
  a,b,c,d=row[2];X,Y=bounds(row[0],row[1]);lo,hi=X;L,H=Y
  roots=[lo,hi]
  for y in Y:
   if a-c*y:
    x=(d*y-b)/(a-c*y)
    if lo<x<hi:roots.append(x)
  if c and lo<-F(d,c)<hi:roots.append(-F(d,c))
  roots=sorted(set(roots))
  test=lambda t:c*t+d and L<=v.app(row[2],t)<=H
  z=sorted([(x,x) for x in roots if test(x)]+[(x,y) for x,y in zip(roots,roots[1:]) if test((x+y)/2)])
  if not z:assert min_res(row)>0;return None
  assert min_res(row)==0 and all(x<=z[i-1][1] for i,(x,y) in enumerate(z) if i)
  x=(z[0][0]+z[-1][1])/2
  return abs(a*d-b*c)>=(c*x+d)**2
 M=v.mul(v.mul(v.inv(v.Mat(r)),v.T),v.Mat(l))
 assert gcd(*M)==1
 R0=(ctx(l),ctx(r),v.canonical(M))
 def children(u):
  x,y,m=u;k=splitter(u)
  if k is None:return []
  out=[]
  for d,s in E[x if k else y].items():
   t=v.mul(m,v.dig(d)) if k else v.mul(v.inv(v.dig(d)),m)
   assert gcd(*t)==1
   ch=(s,y,v.canonical(t)) if k else (x,s,v.canonical(t))
   out.append((ch,int(d)+side(s,False)))
  return out
 states={R0};todo=[R0];E0={}
 while todo:
  z=todo.pop()
  a=children(z)
  E0[z]=a
  for y,g in a:
   if y not in states:
    states.add(y);todo.append(y)
  if len(states)>60000:return dict(capped=True)
 live=set(states)
 while True:
  n={z for z in live if any(c in live for c,g in E0[z])}
  if n==live:break
  live=n
 if R0 in live:
  return dict(states=len(states),live=len(live))
 @cache
 def bad(p):
  w=min_res(p)
  if w:assert not E0[p];return w
  return min(bad(z)/f for z,f in E0[p])
 a,b=max(J),max(J)
 _,_,c,d=v.Mat(l);_,_,g,h=v.Mat(r)
 x=bad(R0)/(10*(d+c*a)*(h+g*b))
 n=1
 while F(1,10**n)>=x:n+=1
 return dict(states=len(states),live=0,delta_power=n,delta_bound=float(x))
for x in [a for a in sys.argv[2:] if a!='--alt-only']:
 R=json.load(open(x));assert set(R)=={w[::-1] for w in R}
 print(x,[solve(R,*s) for s in ([B] if '--alt-only' in sys.argv else [A,B])],flush=True)
