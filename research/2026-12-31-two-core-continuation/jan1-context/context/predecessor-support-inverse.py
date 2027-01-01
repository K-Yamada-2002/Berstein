"""Exact directed outer reverse-ratio support checks for every actual
right predecessor of chart22's two H2 monitor vertices in failed box.
No actual legal history is excluded by initial outer support [0,1],
root insertion and exact outward integer map."""
from pathlib import Path
from fractions import Fraction as F
import json
Q=1<<64
A=json.load(open('pair-literal.json'))['edges'];G=[(1,()),(32,())];idx={v:i for i,v in enumerate(G)};E={}
cores={17:('11312112',),21:('21311231',)}
for v,(i,live) in enumerate(G):
 for d,j in enumerate(A[i],1):
  if j<0:continue
  s=tuple(sorted({w[1:]for w in live+cores.get(i,())if w[0]==str(d)}))
  if ''in s:continue
  z=(j,s)
  if z not in idx:idx[z]=len(G);G.append(z)
  E[v,d]=idx[z]
assert len(G)==47 and len(E)==117
p=json.load(open('../obstruction-main/witness.json'))
_,_,_,_,_,_,_,ya,yb=p['box']
l,h=F(ya,1<<40),F(yb,1<<40)
required=1/h-3,1/l-3

from collections import defaultdict
prev=defaultdict(list)
for (i,d),j in E.items():prev[j].append((i,d))
seeds=[F(8,13),F(10,13)]
def test(v,K):
 stack=[(v,*required,0)];nodes=0;frontier=0;root_hit=None
 while stack:
  i,l,h,k=stack.pop();nodes+=1
  if i<2 and l<=seeds[i]<=h:root_hit=[i,str(seeds[i]),k];break
  if k==K:frontier+=1;continue
  for j,d in prev[i]:
   if h<=0:continue
   lo=max(F(0),1/h-d);hi=min(F(1),1/l-d)if l>0 else F(1)
   if lo<=hi:stack.append((j,lo,hi,k+1))
 return dict(nodes=nodes,root_hit=root_hit,frontier=frontier,possible=root_hit is not None or frontier>0)
rows=[]
for i,(s,live) in enumerate(G):
 if s!=22:continue
 for (v,d),j in E.items():
  if j!=i:continue
  assert d==3
  r=test(v,24);rows.append(dict(vertex=i,pred=v,pred_state=G[v][0],pred_live=G[v][1],replace2=E.get((v,2)),**r))
print(json.dumps(dict(required=list(map(str,required)),rows=rows,scope='exact inverse ratio support; empty frontier and no fixed-root hit excludes all histories'),indent=2))
