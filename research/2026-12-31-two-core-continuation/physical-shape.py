"""Outward finite-past shape support for the public pair language.
A parent in an actual legal history must have its q_prev/q in these unions.
Iteration from [0,Q] retains all long histories; root points are added each
round, so shorter histories are present too. The partial menus only restrict
next digit and keep the shape of their ordinary source.
"""
from pathlib import Path
from fractions import Fraction
import json
from collections import defaultdict
Q=1<<40;rows=Path('../rescache/state/chart').read_text().splitlines();chart=[list(map(int,l.split())) for l in rows[1:43]];N=42
# The two restrictions are state-start strings, direct rooted product.
B={17:('11312112',),21:('21311231',)};G=[(1,()),(32,())];idx={x:i for i,x in enumerate(G)};E=[]
for i,live in G:
 for d,j in enumerate(chart[i][:3],1):
  if j<0:continue
  w=tuple(sorted({s[1:]for s in live+B.get(i,())if s[0]==str(d)}))
  if ''in w:continue
  v=(j,w)
  if v not in idx:idx[v]=len(G);G.append(v)
  E.append((idx[i,live],d,idx[v]))
assert len(G)==47 and len(E)==117
# chart column 9 partial? Determine mapping from pinned source read format.
# See full source load(): ordinary sides[i].partial stored after the nine numeric range fields.
print('chart fields',len(chart[0]),chart[0],file=__import__('sys').stderr)
# The last chart two columns represent limited and alternate restricted states.
partial=list(map(int,rows[44].split()));assert all(v==-1 or 34<=v<42 for v in partial[:34])
def merge(v,gap=0):
 out=[]
 for l,h in sorted(v):
  assert 0<=l<=h<=Q
  if out and out[-1][1]+gap>=l:out[-1]=(out[-1][0],max(out[-1][1],h))
  else:out.append((l,h))
 return out
def image(d,r):
 l,h=r;return (Q*Q//(d*Q+h),-(-Q*Q//(d*Q+l)))
seeds={0:[(8*Q//13,-(-8*Q//13))],1:[(10*Q//13,-(-10*Q//13))]}
h=[[(0,Q)]for _ in G]
for k in range(24):
 u=[seeds.get(i,[])[:]for i in range(len(G))]
 for i,d,j in E:
  for v in h[i]:u[j].append(image(d,v))
 h=[merge(v,256 if k>=15 else Q)for v in u]
# For each table state (including shared restricted menus), all possible
# ordinary sources and residual histories, intersect with old shape range.
state=[[]for _ in range(N)]
for v,(i,w)in enumerate(G):
 for j in (i,partial[i]):
  if j<0:continue
  lo,hi=chart[j][3:5]
  for l,r in h[v]:
   l=max(l,lo);r=min(r,hi)
   if l<=r:state[j].append((l,r))
state=[merge(v,256)for v in state]
assert all(state)
print(json.dumps({'states':len(G),'edges':len(E),'iterations':24,'merge_gap':256,'table_states':state,'count':sum(map(len,state)), 'measure_fraction':[sum(r-l for l,r in v)/(chart[i][4]-chart[i][3])for i,v in enumerate(state)]},indent=2))
