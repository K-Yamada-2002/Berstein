#!/usr/bin/env python3
"""Independent coarse lower bound d(4.1)>5/8 using guarded inner SFT."""
from fractions import Fraction as F
from pathlib import Path
from collections import deque
from functools import lru_cache
import json
B=set(Path('../public-fiber-410/inner.bans').read_text().split())
P=['']+sorted({w[:i]for w in B for i in range(1,len(w))})
idx={w:i for i,w in enumerate(P)}
G=[]
for p in P:
 row=[]
 for k in '123':
  q=p+k
  if any(q[i:] in B for i in range(len(q))):continue
  s=next(idx[q[i:]]for i in range(len(q)+1)if q[i:]in idx)
  row.append((s,int(k)))
 G.append(row)
N=len(P);pr=[[]for _ in P];deg=[len(r)for r in G];indeg=[0]*N
for i,row in enumerate(G):
 for j,k in row:pr[j].append(i);indeg[j]+=1
Q=deque(i for i in range(N)if not deg[i] or not indeg[i]);live=[True]*N
while Q:
 i=Q.popleft()
 if not live[i]:continue
 live[i]=False
 for j,k in G[i]:
  if live[j]:
   indeg[j]-=1
   if not indeg[j]:Q.append(j)
 for j in pr[i]:
  if live[j]:
   deg[j]-=1
   if not deg[j]:Q.append(j)
ids=[i for i in range(N)if live[i]]
S=10**10
@lru_cache(maxsize=None)
def bound(p,k):
 # Actual continuation ratio after suffix p lies in F_rev(p)([0,1]).
 lo,hi=F(0),F(1)
 for z in p:lo,hi=1/(int(z)+hi),1/(int(z)+lo)
 q=1/(k+hi);t=q**5
 a,b=0,S+1
 while b-a>1:
  c=(a+b)//2
  if c**4*t.denominator<=S**4*t.numerator:a=c
  else:b=c
 assert a**4*t.denominator<=S**4*t.numerator
 return a
A=[[(j,bound(P[i],k))for j,k in G[i]if live[j]] for i in range(N)]
v=[10**18]*N
for it in range(300):
 w=[sum(c*v[j]for j,c in row)for row in A]
 gaps=[w[i]-S*v[i]for i in ids]
 if min(gaps)>0:
  print(json.dumps(dict(states=N,live=len(ids),edges=sum(len(A[i])for i in ids),power='5/8',steps=it,minimum_slack=str(min(gaps)),minimum_vector=str(min(v[i]for i in ids)),maximum_vector=str(max(v[i]for i in ids))),indent=2));break
 v=[(v[i]+w[i]//S)//2 if live[i]else 0 for i in range(N)]
else:raise RuntimeError('no pressure witness')
