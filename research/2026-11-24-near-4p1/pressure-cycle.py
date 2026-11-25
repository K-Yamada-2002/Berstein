"""Exact positive-vector tests for higher-dimensional returning Cantor subsystems."""
import importlib.util
import json
from fractions import Fraction as Q
from collections import defaultdict
from functools import lru_cache
from math import exp,log
import sys
s=importlib.util.spec_from_file_location('complete','verify-complete.py')
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
f=m.fiber
G=m.local_check(f.chart(json.load(open('necessary-complete.json'))))
SCALE=10**10
B=24
STEPS=64

@lru_cache(None)
def paths(v,k):
 if not k:return [(v,'','')]
 return [(j,c+x if l else x,y if l else c+y)
  for u,c,l in G[v] for j,x,y in paths(u,k-1)]
@lru_cache(None)
def area(w,v):
 _,_,c,d=f.Mat(w)
 return c*v+d*10000

Y={i:[(j,area(a,7914)*area(b,7914),area(a,2637)*area(b,2637))
       for j,a,b in paths(i,B)] for i in G}
del G
def partition(Y):
 I={i:list(set(x[0] for x in rows)) for i,rows in Y.items()}
 T=defaultdict(list)
 for i,rows in I.items():
  for j in rows:T[j].append(i)
 seen=set();order=[]
 def dfs(g,i,Z):
  if i in seen:return
  seen.add(i)
  for j in g[i]:dfs(g,j,Z)
  Z.append(i)
 for i in I:dfs(I,i,order)
 seen.clear();cmp=[]
 for i in reversed(order):
  if i not in seen:
   L=[];dfs(T,i,L);cmp.append(L)
 return cmp
C=partition(Y)
print('SCC sizes',sorted(map(len,C),reverse=True)[:16])

def tryone(which,p,q,exact,comp=None):
 lo=which=='lower'
 if comp is None:comp=Y
 else:comp=set(comp)
 @lru_cache(None)
 def w(a):
  if not exact:return exp((p/q)*(log(10**8)-log(a)))
  l,h=0,SCALE+1;A=a**p;goal=SCALE**q*10**(8*p)
  while l+1<h:
   z=(l+h)//2
   if z**q*A<=goal:l=z
   else:h=z
  return l if lo else h
 M={}
 for i in comp:
  D=defaultdict(int)
  for j,a,b in Y[i]:
   if j in comp:D[j]+=w(a if lo else b)
  M[i]=dict(D)
 x={i:1 for i in M};k=STEPS
 for r in range(STEPS):
  y={i:sum(u*x[j] for j,u in L.items()) for i,L in M.items()}
  if exact:
   ok=(all(y[i]>SCALE*x[i] for i in x) if lo else all(y[i]<SCALE*x[i] for i in x))
   if ok:k=r+1;break
  x=y
  if not exact:
   total=max(y.values())
   if not total:return 0
   x={i:z/total for i,z in y.items()}
 if not exact:return total
 ratios=[Q(y[i],x[i]*SCALE) for i in x] if ok else []
 # x has not yet been updated on a successful iteration.
 return dict(kind=which,p=p,q=q,size=len(comp),verified=ok,k=k,ratio=float((min if lo else max)(ratios)) if ratios else None)

lower=max(C,key=len)
if '--float' in sys.argv:
 for p in range(233,252):
  print(p,tryone('lower',p,1000,False,lower),tryone('upper',p,1000,False))
else:
 args=sys.argv[1:] or ['lower=241','upper=248']
 for x in args:
  a,b=x.split('=');n=int(b)
  k=tryone(a,n,1000,True,lower if a=='lower' else None)
  print(json.dumps(k));assert k['verified']
