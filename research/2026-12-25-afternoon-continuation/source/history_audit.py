#!/usr/bin/env python3
"""Independent exact suffix lift projection and graph-invariant audit."""
from fractions import Fraction as F
from macro_exact import readgraph,hsh
from pathlib import Path
import json,sys
def audit(old,new,meta,bans):
 S,old_info=readgraph(old,bans);T,new_info=readgraph(new,bans)
 m=json.load(open(meta));K=m['history_digits'];mp=[(i,p)for i,p in m['state_map']]
 assert len(mp)==len(T)and len(set(mp))==len(mp)and mp[0]==(0,'2'*K)
 index={k:v for v,k in enumerate(mp)};reached={0};queue=[0]
 for k in queue:
  i,p=mp[k];assert len(p)==K and set(p)<={'1','2','3'}
  _,B,R,E=S[i];_,C,V,G=T[k]
  assert C==B and R[0]<=V[0]<V[1]<=R[1]
  # Root and any physical entrance must have the prescribed suffix.
  a,b=F(0),F(1)
  for d in p:a,b=1/(int(d)+b),1/(int(d)+a)
  # Outer 1e-12 rounding of the suffix enclosure is permitted.
  e=F(1,10**12);assert a-e<=V[0]<V[1]<=b+e
  expected={(index[(j,p if w in('~','-')else(p+w)[-K:])],w,M)for j,w,M in E}
  assert expected==set(G)
  for j,w,M in G:
   if j not in reached:reached.add(j);queue.append(j)
 assert len(reached)==len(T)
 # Independent readgraph has verified every transformed rational shape/hull,
 # matrix, path language and the zero layer. Exact edge projection/lifting
 # means the future digit language is identical for all original starts that
 # obey the prescribed suffix.
 def stat(S):return [max(R[1]-R[0]for _,B,R,E in S),sum(R[1]-R[0]for _,B,R,E in S)/len(S)]
 O=stat([S[i]for i,p in mp]);N=stat(T)
 return dict(old_sha256=hsh(old),new_sha256=hsh(new),states_old=len(S),states_new=len(T),history_digits=K,maximum_mean_old_shape=list(map(str,O)),maximum_mean_new_shape=list(map(str,N)),complete_suffix_lift=True,**new_info)
if __name__=='__main__':
 old,new,meta,bans=sys.argv[1:];print(json.dumps(audit(old,new,meta,json.load(open(bans))['bans']),indent=2))
