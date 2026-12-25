#!/usr/bin/env python3
"""Independently prove full future-language equivalence of a feedback return clock."""
import json,sys
from fractions import Fraction as F
from pathlib import Path
from macro_exact import readgraph,hsh
def parse(path):
 f=iter(Path(path).read_text().splitlines());N,Q=map(int,next(f).split());S=[];G=[]
 for k in range(N):
  name,*v,n=next(f).split();S.append((name,tuple(map(int,v))));A=[]
  for _ in range(int(n)):
   j,w,*m=next(f).split();A.append((int(j),w,tuple(map(int,m))))
  G.append(A)
 assert next(f,None)is None
 return S,G
def audit(old,new,doc,bans):
 S,G=parse(old);T,R=parse(new);j=json.loads(Path(doc).read_text());H=set(j['hubs']);K=j['kept'];index={i:v for v,i in enumerate(K)}
 assert H=={i for i in K if S[i][0].endswith('_all')} and 0 in H and K[0]==0
 A={i for i,s in enumerate(S)if s[0].endswith('_all')}
 assert [S[i]for i in K]==T
 # Reconstruct shortest deterministic ordinary branch moves from original edge set.
 B={}
 for i in range(len(S)):
  row={}
  for v,w,m in G[i]:
   if w=='~'or v not in A:continue
   u=row.get(w[0])
   if u is None or len(w)<len(u[1]):row[w[0]]=v,w
   elif len(w)==len(u[1]):assert u==(v,w)
  B[i]=row
 # Topological invariant: every complement state eventually reaches only hubs
 # or earlier-computed states. Enumerate all first-hit suffix paths by DP.
 D={i:{(i,'')}for i in H};todo=A-H;levels=[]
 while todo:
  ready={i for i in todo if all(v in D for v,w in B[i].values())}
  assert ready,('complement cycle',todo)
  levels.append(sorted(ready))
  for i in ready:D[i]={(h,w+v)for t,w in B[i].values()for h,v in D[t]}
  todo-=ready
 Z={i:{v for v,w,m in G[i]if w=='~'}for i in H}
 assert set(K)==H|set().union(*Z.values())
 mandatory=0;pathchecks=0;all_edges=0;maxlen=0;counts={}
 for k,i in enumerate(K):
  F1={(h,w+v)for t,w in B[i].values()for h,v in D[t]}
  actual={(K[t],w)for t,w,m in R[k]}
  expected=F1|{(u,w)for h,w in F1 for u in Z[h]}
  if i in H:expected|={(z,'~')for z in Z[i]}
  assert expected<=actual,(i,expected-actual)
  mandatory+=len(expected);counts[i]=len(F1);maxlen=max(maxlen,max(map(lambda a:len(a[1]),F1)))
  # Each nonempty macro edge must parse uniquely into ordinary source blocks;
  # final zero restrictions only if the corresponding original hub allows it.
  for t,w in actual:
   all_edges+=1
   if w=='~':assert i in H and t in Z[i];continue
   u=i;x=w;returns=0
   while x:
    assert x[0]in B[u]
    u,v=B[u][x[0]]
    assert x.startswith(v);x=x[len(v):];pathchecks+=1
    if u in H:returns+=1
   assert u in H and returns>=1 and (t==u or t in Z[u])
   assert returns<=1+j['maxextra']
   if returns>1:assert len(w)<=j['limit']
 # Independently verify exact graph raw-language legality, CF matrix, shape/outer-hull inclusion.
 _,ga=readgraph(new,bans)
 return dict(old=hsh(old),new=hsh(new),old_ordinary=len(A),old_states=len(S),hubs=len(H),states=len(T),edges=all_edges,mandatory=mandatory,exact_old_block_path_checks=pathchecks,
             max_first_return_digits=maxlen,complement_topological_levels=list(map(len,levels)),first_returns=counts,complete_future_language=True,**ga)
if __name__=='__main__':
 old,new,doc,bans=sys.argv[1:]
 print(json.dumps(audit(old,new,doc,json.load(open(bans))['bans']),indent=2))
