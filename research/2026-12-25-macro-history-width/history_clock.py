#!/usr/bin/env python3
"""History-conditioned graph lifting by finite suffix, exact interval contraction."""
from split_feedback import parse,box
from macro_exact import val,tr,matrix
from fractions import Fraction as F
from pathlib import Path
import json,sys
def lift(src,dst,K,rounds):
 Q,S,G=parse(src)
 C=[(0,'2'*K)];ix={C[0]:0};E=[]
 for i,p in C:
  row=[]
  for j,w,M in G[i]:
   q=p if w=='~' else (p+w)[-K:]
   x=j,q
   if x not in ix:ix[x]=len(C);C.append(x)
   row.append((ix[x],w,M))
  E.append(row)
 def outer(x):
  a=min(x);b=max(x);return F(a*Q//1,Q),F(-((-b*Q)//1),Q)
 def intr(a,b):
  c,d=max(a[0],b[0]),min(a[1],b[1]);assert c<d;return c,d
 # Current prefix has known last K digits. r=CF(reverse suffix,previous r).
 # Both the old state shape and suffix shape are invariant under the lifted edges.
 B=[S[i][1] for i,p in C]
 R=[intr(S[i][2],outer(box(tr(matrix(p)),(F(0),F(1))))) for i,p in C]
 def verify(R):
  for i,row in enumerate(E):
   for j,w,M in row:
    a,b=box(tr(M),R[i]);assert R[j][0]<=a<=b<=R[j][1],(i,j,w,a,b,R[j])
 verify(R)
 R0=R.copy()
 # Retain the root's current declared shape box, since it permits arbitrary
 # physical roots with the prescribed suffix; other states tighten by incoming edges.
 for _ in range(rounds):
  fresh=[[]for _ in C];fresh[0].extend(R0[0])
  for i,row in enumerate(E):
   for j,w,M in row:fresh[j].extend(box(tr(M),R[i]))
  N=[outer(v)for v in fresh]
  assert all(a<=c<d<=b for (a,b),(c,d)in zip(R,N));R=N
 verify(R)
 with open(dst,'w')as f:
  print(len(C),Q,file=f)
  for (i,p),b,r,row in zip(C,B,R,E):
   print('hist_'+str(i)+'_'+p,*[int(x*Q)for x in (*b,*r)],len(row),file=f)
   for j,w,M in row:print(j,w,*M,file=f)
 def stats(R):
  w=[b-a for a,b in R];return [float(max(w)),float(sum(w)/len(w))]
 doc=dict(source=src,history_digits=K,state_map=C,old_states=len(S),new_states=len(C),old_edges=sum(map(len,G)),new_edges=sum(map(len,E)),original_max_mean_shape=stats([S[i][2]for i,p in C]),suffix_max_mean_shape=stats(R0),new_max_mean_shape=stats(R),rounds=rounds)
 Path(dst+'.json').write_text(json.dumps(doc,indent=2)+'\n');print(doc)
if __name__=='__main__':lift(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
