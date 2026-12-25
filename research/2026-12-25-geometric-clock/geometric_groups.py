#!/usr/bin/env python3
"""Add finite union-of-return-block restriction states with exact rational hulls."""
from split_feedback import parse
from macro_exact import matrix,tr,val
from pathlib import Path
from fractions import Fraction as F
import sys,json
def make(src,out,levels,mode):
 Q,S,G=parse(src);A={i for i,s in enumerate(S)if s[0].endswith('_all')}
 # Positive first returns ending at ordinary hubs; sorted by exact image position.
 leaves={}
 for i in sorted(A):
  z=[]
  for j,w,M in G[i]:
   if j in A and w!='~':
    a,b=sorted(val(M,x)for x in S[j][1]);z.append((a,b,j,w,M))
  z.sort();assert all(b<=c for (a,b,*_),(c,d,*_) in zip(z,z[1:])),(i,z)
  leaves[i]=z
 def outer(x,y):return F(x*Q//1,Q),F(-((-y*Q)//1),Q)
 C=[];cuts={}
 def build(i,a,b,h):
  if h==0 or b-a<2:return
  V=leaves[i]
  gaps=[(V[k][0]-V[k-1][1],k)for k in range(a+1,b)]
  if mode=='gap':k=max(gaps)[1]
  elif mode=='balanced':k=min(range(a+1,b),key=lambda k:abs((V[k-1][1]+V[k][0])-(V[a][0]+V[b-1][1])))
  else:raise ValueError(mode)
  small=[]
  for x,y in [(a,k),(k,b)]:
   if y-x>=2:
    C.append((i,x,y));small.append((i,x,y));build(i,x,y,h-1)
  cuts[i,a,b]=small
 for i,z in leaves.items():build(i,0,len(z),levels)
 ix={k:len(S)+n for n,k in enumerate(C)}
 # Keep all old states and edges. A new group contains precisely the selected
 # leaf words, plus old terminal restrictions at the destination.
 T=S.copy();E=[r.copy()for r in G];P={i:[]for i in A}
 for (i,a,b),k in ix.items():
  V=leaves[i];L,H=outer(V[a][0],V[b-1][1]);assert S[i][1][0]<=L<H<=S[i][1][1]
  T.append(('geogroup_'+str(i)+'_'+str(a)+'_'+str(b),(L,H),S[i][2]))
  words={w for _,_,j,w,M in V[a:b]};E.append([(j,w,M)for j,w,M in G[i]if w in words]);P[i].append(k)
 I=matrix('')
 # Full hub and group zero refinements; group containment is strictly nested.
 for i,z in leaves.items():
  for c in cuts.get((i,0,len(z)),[]):E[i].append((ix[c],'~',I))
 for c,k in ix.items():
  for d in cuts.get(c,[]):E[k].append((ix[d],'~',I))
 # Also allow composition of a positive old word with a terminal geometric
 # restriction. Not needed for language equivalence, but may avoid a q jump.
 for i,row in enumerate(E):
  add=[]
  for j,w,M in row:
   if w!='~' and j in A:
    add.extend((v,w,M)for v in P[j])
  row.extend(add)
  row[:]=sorted(set(row),key=lambda t:(min(val(t[2],x)for x in T[t[0]][1]),t))
 for i,row in enumerate(E):
  for j,w,M in row:
   assert all(T[i][1][0]<=val(M,x)<=T[i][1][1]for x in T[j][1]),(i,j,w)
   assert all(T[j][2][0]<=val(tr(M),x)<=T[j][2][1]for x in T[i][2]),(i,j,w)
 with open(out,'w')as f:
  print(len(T),Q,file=f)
  for (name,B,R),row in zip(T,E):
   print(name,*[int(x*Q)for x in (*B,*R)],len(row),file=f)
   for j,w,M in row:print(j,w,*M,file=f)
 d=dict(source=src,levels=levels,mode=mode,old_states=len(S),new_states=len(T),old_edges=sum(map(len,G)),new_edges=sum(map(len,E)),groups=[dict(state=k,hub=i,range=[a,b],words=[x[3]for x in leaves[i][a:b]])for (i,a,b),k in ix.items()]);Path(out+'.json').write_text(json.dumps(d,indent=2)+'\n');print({k:v for k,v in d.items()if k!='groups'})
if __name__=='__main__':make(sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4])
