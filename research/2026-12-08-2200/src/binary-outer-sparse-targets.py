"""Exact outer approximation to 3+C({1,2})+C({1,2}); cap means inconclusive."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
import sys,json
lo,hi=map(F,sys.argv[1:3]);assert lo<hi
budget=int(sys.argv[3]); rel=int(sys.argv[4]); tol=(hi-lo)/rel
D=10**45;r=isqrt(3*D*D);a0=F(r-D,2*D);a1=F(r+1-D,D)
@lru_cache(maxsize=55000)
def cf(u):
 if not u:return 1,0,0,1
 a,b,c,d=cf(u[:-1]);h=int(u[-1]);return b,a+h*b,d,c+h*d
@lru_cache(maxsize=55000)
def box(u):
 a,b,c,d=cf(u)
 z=((a*x+b)/(c*x+d)for x in (a0,a1))
 return tuple(sorted(z))
Q=[('','')];leaves=[]; n=0
while Q and n<budget:
 a,b=Q.pop();n+=1;u,v=box(a);s,t=box(b)
 l,h=3+u+s,3+v+t
 if h<lo or hi<l:continue
 if h-l<=tol:
  leaves.append((max(lo,l),min(hi,h)));continue
 if v-u>=t-s:Q.extend((a+x,b)for x in '12')
 else:Q.extend((a,b+x)for x in '12')
if Q:
 print(json.dumps(dict(result="budget", nodes=n, queue=len(Q), outer_leaves=len(leaves), resolution=rel)))
else:
 cur=lo;gaps=[]
 for a,b in sorted(leaves):
  if cur<a:gaps.append((cur,a))
  cur=max(cur,b)
 if cur<hi:gaps.append((cur,hi))
 from collections import Counter
 E=Counter()
 for a,b in leaves:E[a]+=1;E[b]-=1
 order=sorted(E.items()); k=0;ranked={}
 for (a,d),(b,_) in zip(order,order[1:]):
  k+=d
  if a==b:continue
  z=(a+b)/2
  j=int((z-lo)/(hi-lo)*64)
  key=(k,-(b-a),z)
  if j not in ranked or key<ranked[j]:ranked[j]=key
 P=sorted(ranked.values())[:24]
 for j,(k,wd,z) in enumerate(P):
  print(json.dumps(dict(rank=j,outer_depth=k,point=str(z),width=str(-wd))),flush=True)
 print(json.dumps(dict(result="completed finite outer union", nodes=n, outer_leaves=len(leaves), resolution=rel,gaps=len(gaps),
  largest=[list(map(str,g)) for g in sorted(gaps,key=lambda x:x[1]-x[0],reverse=True)[:10]])))
