"""Separate a verified off-exact W17-relaxed point from every exact-q splice."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
import json,sys
import importlib.util
sp=importlib.util.spec_from_file_location('vf','verify-fiber.py')
vf=importlib.util.module_from_spec(sp);sp.loader.exec_module(vf)
q=F(41,10)
G=vf.chart(json.load(open('necessary-complete.json')))
J=vf.J
A=json.load(open('longer-ban-point.json'))
def spread(w):
 return sorted(vf.app(vf.Mat(w),x) for x in J)
p=[spread(c+t+'2'*64) for c,t in zip(A['core'],A['extension'])]
V=(3+p[0][0]+p[1][0]-q,3+p[0][1]+p[1][1]-q)
assert F('0.000000000189510516561567')<=V[0]<=V[1]<=F('0.000000000189510516561568')

def h(w,k,lower):
 a,b=w[k-7:k][::-1],w[k+1:k+8]
 return 3+vf.edge_extreme(a,lower)+vf.edge_extreme(b,lower)
seeds=[]
T=[(0,'','')]
while T:
 v,p,r=T.pop()
 if min(len(p),len(r))>=14:
  w=p[:14][::-1]+'3'+r[:14]
  z=[k for k in range(7,22) if k!=14 and w[k]=='3']
  if any(h(w,k,True)>q for k in z):continue
  assert all(h(w,k,False)<F('4.099131') for k in z)
  seeds.append((v,p))
 else:
  for v,d,left in G[v]:
   T.append((v,p+d,r) if left else (v,p,r+d))
assert len(seeds)==202

@cache
def emission(i):
 T=[i];A=defaultdict(set);seen=set()
 while T:
  j=T.pop()
  if j in seen:continue
  seen.add(j)
  for u,d,left in G[j]:
   if left:A[d].add(u)
   else:T.append(u)
 return {d:frozenset(x) for d,x in A.items()}

def cover(n):
 T=seeds[:];out=set();seen=set()
 while T:
  i,p=T.pop()
  if len(p)>=n:
   out.add(p[:n]);continue
  if (i,p) in seen:continue
  seen.add((i,p))
  assert len(seen)<1_500_000,'do not claim exclusion on incomplete cover'
  for d,steps in emission(i).items():
   T.extend((j,p+d) for j in steps)
 return sorted(tuple(spread(p)) for p in out)

def against(A,shift):
 # Two-pointer possible difference test from monotone disjoint hulls.
 assert all(a[1]<b[0] for a,b in zip(A,A[1:]))
 i=j=0;nearest=None
 while i<len(A) and j<len(A):
  a,b=A[i];c,d=A[j]
  c+=shift[0];d+=shift[1]
  if b<c:
   e=c-b;i+=1
  elif d<a:
   e=a-d;j+=1
  else:
   return None
  nearest=e if nearest is None else min(e,nearest)
 return nearest

for n in ([int(x) for x in sys.argv[1:]] or [16,18,20,22,24,26,28,30,32]):
 A=cover(n)
 # Exclude the entire printed broader band, including the exhibited
 # point, rather than excluding only one narrow witness enclosure.
 t=against(A,(F('0.000000000189509'),F('0.000000000189512')))
 print('left depth:',n,'prefix count:',len(A),'min shifted separation:',None if t is None else float(t),flush=True)
 if t is not None:
  assert n<=24 and t>F('0.0000000000000001')
  print(str(t));break
else:
 raise ValueError('outer cover still allows the point; no exclusion claimed')
