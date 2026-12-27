"""Compute cap of the extreme restriction: forbid every uninterrupted active
run of length k+1, irrespective of source state or word. Exact finite graph."""
import sys,json
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
p=Path(sys.argv[1]).resolve()/'2026-12-25-unranked-four-guard';sys.path.insert(0,str(p));import check as c
adj=c.chart_data();outrecords=[]
for K in [9,10]:
 nodes=[(i,0)for i in range(34)];ix={x:i for i,x in enumerate(nodes)};edges=[]
 for z,(i,k) in enumerate(nodes):
  for d,j in enumerate(adj[i],1):
   if j<0:continue
   n=k+1 if c.MASKS.get(i,0)&(1<<d)else 0
   if n>K:continue
   x=(j,n)
   if x not in ix:ix[x]=len(nodes);nodes.append(x)
   edges.append((z,d,ix[x]))
 def reach(root):
  A0={root};q=[root];adj0=defaultdict(list)
  for a,d,b in edges:adj0[a].append(b)
  for a in q:
   for b in adj0[a]:
    if b not in A0:A0.add(b);q.append(b)
  return A0
 reached=reach(1)|reach(32)
 edges=[(i,d,j)for i,d,j in edges if i in reached and j in reached]
 out=defaultdict(list)
 for i,d,j in edges:
  out[('R',i)].append((d,('R',j)));out[('L',j)].append((d,('L',i)))
 for i,w,j in []:
  cur=('L',i)
  for k,d in enumerate(w):
   nxt=('R',j)if k==len(w)-1 else ('S',i,k);out[cur].append((int(d),nxt));cur=nxt
 alive=set(out)
 while True:
  n={i for i in alive if any(j in alive for d,j in out[i])}
  if n==alive:break
  alive=n
 A=10**55;ids={s:i for i,s in enumerate(sorted(alive))};V=[(0,A)]*len(ids)
 es=[(ids[i],d,ids[j])for i in ids for d,j in out[i]if j in ids]
 for _ in range(120):
  nxt=[(A,0)]*len(ids)
  for i,d,j in es:
   l,h=V[j];a,b=nxt[i];nxt[i]=(min(a,A*A//(d*A+h)),max(b,-(-A*A//(d*A+l))))
  V=nxt
 v,i,j=max((3*A+V[ids['L',i]][1]+V[ids['R',j]][1],i,j)for i,d,j in edges if d==3 and ('L',i)in ids and ('R',j)in ids)
 def extremal(s):
  S=frozenset([s]);seen={};w=[];p=0
  while (S,p)not in seen:
   seen[S,p]=len(w);o=[(d,j)for i in S for d,j in out[i]if j in alive];d=(min if p==0 else max)(d for d,j in o);w.append(d);S=frozenset(j for e,j in o if e==d);p^=1
  k=seen[S,p];return w[:k],w[k:]
 ll,lh=c.enclosure(extremal(('L',i)));rl,rh=c.enclosure(extremal(('R',j)))
 lo,hi=3+ll+rl,3+lh+rh;assert lo<=F(v,A)
 def reach(root):
  A0={root};q=[root];adj0=defaultdict(list)
  for a,d,b in edges:adj0[a].append(b)
  for a in q:
   for b in adj0[a]:
    if b not in A0:A0.add(b);q.append(b)
  return A0
 assert i in reached and j in reached
 rec=dict(run_cap=K,nodes=len(nodes),edges=len(edges),reachable_count=len(reached),upper=c.decimal_bound(F(v,A),45,True),lower=c.decimal_bound(lo,45),extremal_edge=[i,j],left=[''.join(map(str,w))for w in extremal(('L',i))],right=[''.join(map(str,w))for w in extremal(('R',j))])
 outrecords.append(rec);print(rec,flush=True)
Path('active-run-bulk-cap.json').write_text(json.dumps(outrecords,indent=2)+'\n')
