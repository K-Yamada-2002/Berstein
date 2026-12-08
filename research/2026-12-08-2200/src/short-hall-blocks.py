"""Exact sufficient Newhouse presentation bounds, no finite-closure inference.
Input is a list of banned digit families and proposed starting arms.
Block splitting can group adjacent cylinders before exposing smaller gaps.
"""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import json,sys
D=64
A='123'
def frac(s,x):
 for d in reversed(s): x=1/(int(d)+x)
 return x
def rb(s): return sorted([frac(s[::-1],Q(0)),frac(s[::-1],Q(1))])
def compute(B,roots,k,W):
 W=max(W,max(map(len,B))-1)
 def legal(s): return not any(b in s for b in B)
 G={''.join(s):{} for s in product(A,repeat=W) if legal(''.join(s))}
 for s in G:
  G[s]={d:(s+d)[-W:] for d in A if legal(s+d)}
 while True:
  V={s for s,g in G.items() if g}
  if len(V)==len(G):break
  G={s:{d:t for d,t in G[s].items() if t in V} for s in V}
 @cache
 def ex(s,upper):
  w=''
  for j in range(D):
   d=(min if upper^bool(j%2) else max)(G[s])
   w+=d;s=G[s][d]
  return sorted([frac(w,Q(0)),frac(w,Q(1))])
 @cache
 def cylinders(s,n):
  if n==0:return (('',s),)
  return tuple((d+w,v) for d,t in G[s].items() for w,v in cylinders(t,n-1))
 def bounds(w,s):
  I=ex(s,bool(len(w)%2));J=ex(s,not bool(len(w)%2))
  return sorted(frac(w,v) for v in I), sorted(frac(w,v) for v in J)
 @cache
 def at(s):
  X=sorted((*bounds(w,t),w,t) for w,t in cylinders(s,k))
  # Disjoint consecutive genuine child hulls (strict bound checked).
  for i in range(len(X)-1):
   assert X[i][1][1]<X[i+1][0][0],(s,X[i][2],X[i+1][2])
  a,b=rb(s)
  @cache
  def solve(i,j):
   if i==j:return Q(1000000),None
   best=(Q(-1),None)
   for m in range(i,j):
    l= X[i][0]; x=X[m][1]; y=X[m+1][0]; r=X[j][1]
    g=y[1]-x[0];assert g>0
    lc=(x[0]-l[1])/g*(1+a*y[0])/(1+a*l[1])
    rc=(r[0]-y[1])/g*(1+b*x[0])/(1+b*r[1])
    z=min(lc,rc,solve(i,m)[0],solve(m+1,j)[0])
    if z>best[0]:best=(z,m)
   return best
  return solve(0,len(X)-1)[0]
 def inspect(w):
  assert len(w)>=W and legal(w) and w[-W:] in G
  q=[w[-W:]]; reached=set(q)
  for z in q:
   for _,t in cylinders(z,k):
    if t not in reached:reached.add(t);q.append(t)
  tau,least=min((at(z),z) for z in q)
  return dict(lower=str(tau),approx=float(tau),witness_context=least,states=len(q))
 a,b=[inspect(w) for w in roots]
 t=Q(a['lower'])*Q(b['lower'])
 return dict(roots=roots,bans=B,block=k,memory=W,left=a,right=b,product_lower=str(t),approx=float(t),passes=t>1)
if __name__=='__main__':
 d=json.load(open(sys.argv[1]));K=map(int,sys.argv[2].split(','));W0=int(sys.argv[3])
 for k in K:
  for row in d['guards']:
   try:q=compute(row['bans'],row['root'],k,W0)
   except AssertionError as e:q=dict(skipped=True,reason=str(e),roots=row['root'],bans=row['bans'],block=k,memory=W0)
   print(json.dumps(dict(rank=row['rank'],**q)),flush=True)
