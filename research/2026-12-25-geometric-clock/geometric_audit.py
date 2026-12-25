#!/usr/bin/env python3
"""Independent geometric return-group audit on an already complete clock."""
from macro_exact import *
def audit(old,new,meta,bans):
 S,Ga=readgraph(old,bans);T,Gb=readgraph(new,bans)
 D=json.load(open(meta));P={x['state']:(x['hub'],x['range'],set(x['words']))for x in D['groups']}
 O=len(S);assert set(P)==set(range(O,len(T)))
 A={i for i,s in enumerate(S)if s[0].endswith('_all')}
 # Independently reconstruct complete ordered first-return leaves by exact images.
 L={}
 for i in A:
  V=[]
  for j,w,M in S[i][3]:
   if j in A and w not in('~','-'):
    a,b=sorted(val(M,x)for x in S[j][1]);V.append((a,b,j,w,M))
  V.sort();assert all(b<=c for(a,b,*_),(c,d,*_)in zip(V,V[1:]));L[i]=V
 for k,(i,(a,b),W)in P.items():
  assert i in A and 0<=a<b<=len(L[i]) and b-a>=2
  V=L[i][a:b];assert W=={w for x,y,j,w,M in V}
  _,B,R,E=T[k];assert R==S[i][2] and S[i][1][0]<=B[0]<=V[0][0]<=V[-1][1]<=B[1]<=S[i][1][1]
  # Every old outgoing edge for a selected word is present.
  assert {(j,w,M) for j,w,M in S[i][3]if w in W}<={e for e in E}
 checks=0
 for k,(_,B,R,E)in enumerate(T):
  if k<O:
   i=k;W=None;assert (B,R)==S[k][1:3] and set(S[k][3])<=set(E)
  else:i,_,W=P[k]
  for j,w,M in E:
   if w=='-':assert j==k;continue
   if w=='~':
    if j<O:assert k<O and (j,w,M)in S[i][3]
    else:
     h,_,V=P[j];assert h==i and (V < W if W is not None else V < {x[3]for x in L[i]})
    continue
   if W is not None:assert w in W
   t=P[j][0]if j in P else j
   assert (t,w,M)in S[i][3];checks+=1
 return dict(old_sha256=hsh(old),new_sha256=hsh(new),new_states=len(P),total_states=len(T),positive_projected_edges=checks,full_language_preserved=True,group_subsets_exact=True,**Gb)
if __name__=='__main__':
 o,n,d,b=sys.argv[1:];print(json.dumps(audit(o,n,d,json.load(open(b))['bans']),indent=2))
