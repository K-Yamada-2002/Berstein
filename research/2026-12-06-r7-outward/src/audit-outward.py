"""Independently audit a static or split suffix overlay without a closure claim."""
import sys,json
from itertools import product
from functools import cache
from collections import defaultdict
from pathlib import Path
def load(p):
 d=Path(p+'.dat').read_text().splitlines()
 x=json.loads(Path(p+'.json').read_text())
 _,n,e,l,h,t,c,z=d[0].split()
 n,e,l,h,t,c=map(int,(n,e,l,h,t,c));pos=1+t+c+h-l+2; head=d[1:pos]
 assert len(x['geometry'])==n and len(x['ext'])==e
 rows=[]
 for i in range(n):
  k=int(d[pos+1].split()[-1]);p=pos+2+k
  raw=[tuple(map(int,z.split())) for z in d[p:p+e]]
  rows.append((d[pos:p],raw));pos=p+e
 assert pos==len(d)
 return x,head,rows
base,head,raw=load(sys.argv[1]);fresh,newhead,rows=load(sys.argv[2])
assert head==newhead and base['ext']==fresh['ext']
B=base['forbidden'];X=fresh['additional_bans'];new=sorted(set(B+X))
# Bans here are applied separately outward, not chronologically.
mem=len(base['geometry'][0][2]); old=list(map(tuple,base['geometry']))
P=sorted({w[:i] for w in B for i in range(len(w))},key=lambda x:-len(x))
S=sorted({w[:i] for w in X for i in range(len(w))},key=lambda x:-len(x))
U=list(sorted(set(S+P+[''])))
K={k:i for i,k in enumerate(old)}
@cache
def key(w):return next(q for q in P if w.endswith(q)),next(q for q in S if w.endswith(q)),w[-mem:]
@cache
def go(a,b,r,d):
 # Pick longest previous suffix, since both a and b are suffixes of it.
 s=max((a,b,r),key=len)+d
 return key(s) if all(w not in s for w in new) else None
done={('', '', '',0),('', '', '',1)};queue=list(done)
Q=defaultdict(set)
for a,b,r,p in queue:
 if (a,p,r) in K:Q[K[a,p,r]].add(b)
 for d in '123':
  z=go(a,b,r,d)
  if z is None:continue
  g=(*z,p^1)
  if g not in done:done.add(g);queue.append(g)
filtering=fresh['filter_mode']
claimed=list(map(tuple,fresh['copied_base_states']))
goal=[(i,'') for i in range(len(old))] if filtering=='static' else sorted((i,s)for i,ss in Q.items()for s in ss)
assert claimed==goal
indices={z:i for i,z in enumerate(goal)}
ncheck=nmove=0
for j,((i,s),(hd,es)) in enumerate(zip(goal,rows)):
 oldhd,olds=raw[i];assert hd==oldhd
 R=[s] if filtering=='split' else sorted(Q[i])
 for w,u,v in zip(base['ext'],olds,es):
  if not w:
   assert v==(j,*u[1:]);continue
  legal=bool(R) and all(all(x not in q+w for x in X)for q in R)
  child=(u[0],next(x for x in S if (s+w).endswith(x)) if filtering=='split' else '')
  if len(u)<2 or not legal or child not in indices:assert v==(-1,)
  else:
   assert v==(indices[child],*u[1:])
   nmove+=1
  ncheck+=1
print(json.dumps(dict(mode=filtering,states=len(goal),reachable=len(done),moves=nmove,checked=ncheck,passed=True)))

