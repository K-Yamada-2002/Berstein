"""Exact perturbation guard for the necessary near-4.1 centered chart."""
import json
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd
import importlib.util
import sys
spec=importlib.util.spec_from_file_location("vf",sys.argv[1])
vf=importlib.util.module_from_spec(spec);spec.loader.exec_module(vf)
D=vf.D
J=vf.J
q=F(41,10)

def exact_chart(R):
 P=sorted({w[:i] for w in R for i in range(len(w))},key=lambda w:(-len(w),w))
 def legal(w):return all(b not in w for b in R)
 @lru_cache(None)
 def ctx(w):return next(s for s in P if w.endswith(s))
 E={s:{d:ctx(s+d) for d in D if legal(s+d)} for s in P}
 while True:
  N={s:{d:t for d,t in x.items() if t in E and E[t]} for s,x in E.items() if x}
  if N==E:break
  E=N
 @lru_cache(None)
 def greedy(s,lower):
  w=''
  for i in range(48):
   d=(max if lower==(i%2==0) else min)(E[s])
   w+=d;s=E[s][d]
  return vf.edge_extreme(w,lower)
 def rect(v):
  s,t,m=v
  return (greedy(s,True),greedy(s,False)),(greedy(t,True),greedy(t,False))
 def residual(v):
  a,b,c,d=v[2]
  vv=[c*x*y+d*y-a*x-b for x,y in product(*rect(v))]
  return min(vv),max(vv)
 def gap(v):
  a,b=residual(v)
  return max(a,-b,F(0))
 def split(v):
  # Fraction cutoff of feasible x projected from the rectangle. The
  # bounded matrices in this graph always give a connected projection.
  X,Y=rect(v);a,b,c,d=v[2]
  assert not gap(v)
  cuts=set(X)
  if c and X[0]<-F(d,c)<X[1]:cuts.add(-F(d,c))
  for y in Y:
   if a-c*y:
    x=(d*y-b)/(a-c*y)
    if X[0]<x<X[1]:cuts.add(x)
  C=sorted(cuts)
  def ok(x):return c*x+d!=0 and Y[0]<=vf.app(v[2],x)<=Y[1]
  K=sorted([(x,x) for x in C if ok(x)]+[(x,y) for x,y in zip(C,C[1:]) if ok((x+y)/2)])
  assert K
  hi=K[0][1]
  for x,h in K[1:]:
   assert x<=hi;hi=max(h,hi)
  x=(K[0][0]+hi)/2
  return abs(a*d-b*c)>=(c*x+d)**2
 V=[('', '', vf.T)];idx={V[0]:0};A=[];bad=[]
 for v in V:
  s,t,m=v;left=split(v)
  A.append([]);bad.append([])
  for d,p in E[s if left else t].items():
   Z=vf.mul(m,vf.dig(d)) if left else vf.mul(vf.inv(vf.dig(d)),m)
   assert gcd(*Z)==1
   child=(p,t,vf.canonical(Z)) if left else (s,p,vf.canonical(Z))
   bound=F(d)+rect(child)[0 if left else 1][1]
   h=gap(child)
   if h:
    bad[-1].append((d,bound,h));continue
   if child not in idx:idx[child]=len(V);V.append(child)
   A[-1].append((idx[child],d,left,bound))
 assert len(V)==79
 L=set(range(len(A)))
 dead=0
 while True:
  W={i for i in L if any(j in L for j,*_ in A[i])}
  if L==W:break
  L=W;dead+=1
 assert len(L)==65 and 0 in L
 X=[[x for x in row if x[0] in L] for row in A]
 return A,bad,L,dead,X

def optimal_guard(A,B,L,nd):
 # A maximal safe stopping prefix must be live and have nd emitted
 # digits on each arm. Dead exact states cannot re-enter L.
 @lru_cache(None)
 def f(i,nl,nr):
  if nl>=nd and nr>=nd and i in L:return None,0
  admissible=[h/b for _,b,h in B[i]]
  height=1 if B[i] else 0
  for j,d,left,b in A[i]:
   h,n=f(j,min(nd,nl+int(left)),min(nd,nr+int(not left)))
   if h is not None:admissible.append(h/b)
   height=max(height,n+1)
  return (min(admissible) if admissible else None),height
 v,n=f(0,0,0)
 assert v>0
 return v/10,n,f.cache_info().currsize


A,B,L,dead,X=exact_chart(['13','31'])
assert all(d!='3' for i in L for j,d,u,v in X[i])
for n in (4,6,8,10,12,16,20,24):
 g,steps,count=optimal_guard(A,B,L,n)
 k=1
 while F(1,10**k)>=g:k+=1
 print(n,steps,k,float(g),count)
