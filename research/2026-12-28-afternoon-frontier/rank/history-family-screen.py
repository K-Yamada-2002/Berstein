"""Exact integer outer bounds for small changes to the two-pasts guard.
This is a height-only screen; no closure or endpoint claim."""
from pathlib import Path
from collections import defaultdict,Counter
from fractions import Fraction as F
import json,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('pr152-replay')
adj=[tuple(map(int,line.split()[:3])) for line in (root/'chart').read_text().splitlines()[1:35]]
patterns=[]
with (root/'alarms').open() as f:
 active=list(map(int,next(f).split()))
 for _ in range(int(next(f))):
  z=next(f).split();q=int(z[0]);a,b,c=z[1+q:]
  for t in map(int,z[1:1+q]):
   for post in c.split(','):
    patterns.append((t,tuple(map(int,('' if a=='-' else a)+b+('' if post=='-' else post)))))
patterns.extend((6,tuple(map(int,w))) for w in ('1321131211231','121321131211231'))
def cap(P,loop=False):
 states=[(i,()) for i in range(34)];ids={s:i for i,s in enumerate(states)}
 edges=[];origins=defaultdict(list)
 for p,(i,w) in enumerate(P):origins[i].append((p,0))
 # Special pattern id len(P): 0 start at state6, -1 after 1/possible loop,
 # -2 after 12, positive k after 13 and k-1 residual digits.
 if loop: origins[6].append((len(P),0))
 remainder=tuple(map(int,"2"+"1131211231"))
 for r,(i,matched) in enumerate(states):
  for d,j in enumerate(adj[i],1):
   if j<0:continue
   nxt=[];bad=False
   for p,k in (*matched,*origins[i]):
    if p<len(P):
     if P[p][1][k]==d:
      if k+1==len(P[p][1]):bad=True
      else:nxt.append((p,k+1))
    elif k in (0,-2) and d==1:nxt.append((p,-1))
    elif k==-1 and d==2:nxt.append((p,-2))
    elif k==-1 and d==3:nxt.append((p,1))
    elif k>0 and remainder[k-1]==d:
     if k==len(remainder):bad=True
     else:nxt.append((p,k+1))
   if bad:continue
   s=(j,tuple(sorted(set(nxt))))
   if s not in ids:ids[s]=len(states);states.append(s)
   edges.append((r,d,ids[s]))
 V=len(states);G=defaultdict(list)
 for i,d,j in edges:G[i].append((d,j));G[V+j].append((d,V+i))
 fresh=2*V
 for r,w,j in [(1,'11111131231',32),(32,'13213111111',1)]:
  s=V+r
  for k,d in enumerate(map(int,w)):
   t=j if k==len(w)-1 else fresh;fresh+=1
   G[s].append((d,t));s=t
 Q=10**45
 U={i:(0,Q)for i in G}
 for _ in range(140):
  new={}
  for i,paths in G.items():
   g=[(Q*Q//(d*Q+U[j][1]),-(-Q*Q//(d*Q+U[j][0]))) for d,j in paths if j in U]
   if g:new[i]=min(x for x,_ in g),max(y for _,y in g)
  U=new
 # Upper bound on all noncentral 3's (fixed stem upper below 4.135
 # from prior independent screen, strengthening cannot increase it).
 B,best_i,best_j=max((3*Q+U[V+i][1]+U[j][1],i,j)for i,d,j in edges if d==3 and V+i in U and j in U)
 # Verify ability to continue via state16 all2 from every state.
 back=defaultdict(list)
 for a,d,b in edges:back[b].append(a)
 seen={16};queue=[16]
 for i in queue:
  for j in back[i]:
   if j not in seen:seen.add(j);queue.append(j)
 live=set(G)
 while True:
  nxt={s for s in live if any(t in live for _,t in G[s])}
  if nxt==live:break
  live=nxt
 def best(a):
  z=frozenset([a]);odd=True;seen0={};w=[]
  while (z,odd) not in seen0:
   seen0[z,odd]=len(w)
   options=[(d,t)for s in z for d,t in G[s]if t in live]
   m=min(d for d,t in options)if odd else max(d for d,t in options)
   w.append(str(m));z=frozenset(t for d,t in options if d==m);odd=not odd
  k=seen0[z,odd];return [''.join(w[:k]),''.join(w[k:])]
 left,right=best(V+best_i),best(best_j)
 def bound(z):
  pre,cyc=z
  word=(pre+cyc*(200//len(cyc)+1))[:180]
  def ev(x):
   for d in reversed(word):x=1/(int(d)+x)
   return x
  return sorted((ev(F(0)),ev(F(1))))
 def same(p,q):
  L=max(len(p[0]),len(q[0]))+len(p[1])*len(q[1])
  def digits(z):
   a,b=z;return (a+b*(L//len(b)+1))[:L]
  return digits(p)==digits(q)
 l1,l2=bound(left);r1,r2=bound(right)
 lower=3+l1+r1;upper=3+l2+r2
 assert F(B,Q)>=lower
 near=0;ties=0
 for a,d,b in edges:
  if d!=3 or V+a not in U or b not in U:continue
  estimate=F(3*Q+U[V+a][1]+U[b][1],Q)
  if estimate<lower:continue
  near+=1
  L,R=best(V+a),best(b)
  if (same(left,L)and same(right,R))or(same(left,R)and same(right,L)):
   ties+=1
  else:
   assert 3+bound(L)[1]+bound(R)[1]<lower,"near competitor not resolved"
 return dict(upper=str(F(B,Q)),approx=float(F(B,Q)),states=V,edges=len(edges),
             pad_all=len(seen)==V,winner=[states[best_i],states[best_j]],
             outer_winner_tails=[left,right],near_competitors=near,equal_tails=ties,
             exact_candidate_enclosure=[str(lower),str(upper)])
all2=[i for i,a in enumerate(adj)if a[1]==17]
def seq(s):return tuple(map(int,s))
def seq(s):return tuple(map(int,s))
result=[dict(name="H0,H1",**cap(patterns))]
for n in range(2,11):
 add=[(6,seq('12'*j+'132'+'1131211231'))for j in range(2,n+1)]
 result.append(dict(name=f"H0,...,H{n}",**cap(patterns+add)))
# Replace H0,H1 by one NFA loop for all j>=0.
P=[(i,w)for i,w in patterns if not(i==6 and ''.join(map(str,w))in ('1321131211231','121321131211231'))]
result.append(dict(name="all H_j (12)*13 2 C",**cap(P,loop=True)))
print(json.dumps(result,indent=2))
