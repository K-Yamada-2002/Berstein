#!/usr/bin/env python3
"""Keep each partial restriction's originating actual hub and tighten invariant boxes."""
from fractions import Fraction as F
from pathlib import Path
from macro_exact import val,tr,matrix
import json,sys
def parse(path):
 f=iter(Path(path).read_text().splitlines());N,Q=map(int,next(f).split());S=[];G=[]
 for i in range(N):
  name,*v,n=next(f).split();a,b,l,h=[F(int(x),Q)for x in v];S.append((name,(a,b),(l,h)));R=[]
  for _ in range(int(n)):
   j,w,*M=next(f).split();R.append((int(j),w,tuple(map(int,M))))
  G.append(R)
 return Q,S,G
def box(M,I):
 x,y=[val(M,t)for t in I];return min(x,y),max(x,y)
def split_graph(src,dst,rounds):
 Q,S,G=parse(src);A={i for i,s in enumerate(S)if s[0].endswith('_all')}
 P={i:{j for j,w,m in G[i]if w=='~'}for i in A}
 # New ordinary states retain preceding identity. Duplicate partial at each actual hub.
 K=[(i,i)for i in sorted(A)]+[(i,j)for i in sorted(A)for j in sorted(P[i])]
 ix={k:v for v,k in enumerate(K)};assert K[0]==(0,0)
 U=[]
 for h,i in K:
  name,B,R=S[i]
  if h!=i:name=name+'_from'+str(h);R=S[h][2]
  U.append((name,B,R))
 E=[]
 for h,i in K:
  row=set()
  for j,w,M in G[i]:
   if w=='~':
    assert h==i and j in P[h]
    row.add((ix[h,j],w,M));continue
   if j in A:
    row.add((ix[j,j],w,M));continue
   # Same word has unique ordinary continuation hub; retain correct origin.
   H={v for v,z,m in G[i]if z==w and v in A and j in P[v]}
   assert len(H)==1,(i,j,w,H);l=next(iter(H));row.add((ix[l,j],w,M))
  E.append(sorted(row,key=lambda x:(min(val(x[2],t)for t in U[x[0]][1]),x)))
 def check(B,R):
  for i,row in enumerate(E):
   for j,w,M in row:
    assert all(B[i][0]<=val(M,x)<=B[i][1]for x in B[j])
    assert all(R[j][0]<=val(tr(M),x)<=R[j][1]for x in R[i]),(i,j,w,R[i],R[j],box(tr(M),R[i]))
 def outer(x):
  a=min(x);b=max(x);return F(a*Q//1,Q),F(-((-b*Q)//1),Q)
 B=[x[1]for x in U];R=[x[2]for x in U];check(B,R);R0=R.copy();B0=B.copy()
 for k in range(rounds):
  bnew=[];rnew=[[]for i in U]
  for i,row in enumerate(E):
   bnew.append(outer([val(M,x)for j,w,M in row for x in B[j]]))
   for j,w,M in row:rnew[j].extend(val(tr(M),x)for x in R[i])
  rnew=list(map(outer,rnew))
  assert all(a<=c<d<=b for(a,b),(c,d)in zip(B,bnew))
  assert all(a<=c<d<=b for(a,b),(c,d)in zip(R,rnew))
  B,R=bnew,rnew
 check(B,R)
 with open(dst,'w')as f:
  print(len(U),Q,file=f)
  for s,b,r,row in zip(U,B,R,E):
   print(s[0],*[int(x*Q)for x in (*b,*r)],len(row),file=f)
   for j,w,M in row:print(j,w,*M,file=f)
 def stats(R):
  w=[b-a for a,b in R];return str(max(w)),str(sum(w)/len(w))
 doc=dict(source=src,old_states=len(S),new_states=len(U),state_map=K,edges=sum(map(len,E)),iterations=rounds,
          original_shape_max_mean=stats([S[i][2]for h,i in K]),split_shape_max_mean=stats(R0),tight_shape_max_mean=stats(R),
          original_tail_width_max_mean=stats(B0),tight_tail_width_max_mean=stats(B),tail_changes=sum(x!=y for x,y in zip(B0,B)),
          shape_changes=sum(x!=y for x,y in zip(R0,R)))
 Path(dst+'.json').write_text(json.dumps(doc,indent=2)+'\n')
 print(doc)
if __name__=='__main__':split_graph(sys.argv[1],sys.argv[2],int(sys.argv[3]))
