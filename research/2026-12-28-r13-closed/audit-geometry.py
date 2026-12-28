"""Independent literal old-hull and new-to-old auxiliary geometry audit.
No discovery Chart import, and no assumption that actual new endpoints
equal auxiliary endpoints except at the finitely many physical roots.
"""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from collections import deque
import json
P=Path(__file__).resolve().parent
def read(path):
 a=path.read_text().splitlines();N,W,D,T,Q=map(int,a[0].split());states=[list(map(int,x.split()))for x in a[1:N+1]];cuts=list(map(int,a[N+1].split()));partial=[list(map(int,x.split()))for x in a[N+2:]]
 return N,W,D,T,Q,states,cuts,partial
O=read(P/'data/aligned/old.chart');E=read(P/'data/aligned/chart');A=read(P/'data/aux/chart')
assert O[1:5]==E[1:5]==A[1:5] and O[6]==E[6]==A[6] and len(O[7])==len(A[7])==1
n,w,d,t,Q,S,cuts,P0=O;N,_,_,_,_,V,_,P1=A
cfg=json.load(open(P/'data/aux/map.json'));mapping=cfg['old_map'];ordinary=cfg['ordinary']
G=(P/'data/aux/geometry').read_text().splitlines();assert int(G[0])==N
# Old literal language independent of compressed chart states.
B=json.load(open(P/'hazel-language.json'))['bans'];L=max(map(len,B))-1
states=[''];seen={''};edges={}
for s in states:
 M={}
 for z in '123':
  v=s+z
  if any(v.endswith(w)for w in B):continue
  q=v[-L:];M[z]=q
  if q not in seen:seen.add(q);states.append(q)
 edges[s]=M
live=set(states)
while True:
 u={s for s in live if any(q in live for q in edges[s].values())}
 if u==live:break
 live=u
edges={s:{z:q for z,q in edges[s].items()if q in live}for s in live}
def image(w,I):
 p,a,q,b=0,1,1,0
 for z in map(int,w):p,a,q,b=z*p+a,p,z*q+b,q
 v=[(p+a*x)/(q+b*x)for x in I];return min(v),max(v)
def follow(w):
 s=''
 for z in w:s=edges[s][z]
 return s
@lru_cache(None)
def extrema(s):
 out=[]
 for wantmin in (True,False):
  v=s;w=''
  for p in range(100):
   z=(max if (p%2==0)==wantmin else min)(edges[v]);w+=z;v=edges[v][z]
  out.append(image(w,(F(0),F(1))))
 return out
# The physical root pair has an old counterpart supplied by exact mapping.
# Pair order 1211122/1122121; independently follow raw suffixes and verify
# compressed transitions in both directions.
rootwords=['1211122','1122121'];oldids=[mapping[16],mapping[7]]
pending=list(zip(map(follow,rootwords),oldids));pairs=set();rep={}
for s,i in pending:
 if (s,i)in pairs:continue
 pairs.add((s,i));row=S[i]
 if i not in rep:
  rep[i]=s;lo,hi=extrema(s);a,b,c,d0=map(lambda z:F(z,Q),row[5:9])
  assert a<=lo[0]<=lo[1]<=b<c<=hi[0]<=hi[1]<=d0
 for z in '123':
  q=edges[s].get(z);j=row[int(z)-1]
  assert (q is None)==(j<0)
  if q is not None and (q,j)not in pairs:pending.append((q,j))
partial=set();pos=0
for i,row in enumerate(S):
 q0,q1=map(lambda z:F(z,Q),row[3:5]);assert 0<=q0<q1<=1
 for j,h in enumerate(row[:3],1):
  if h<0:continue
  a,b=F(S[h][3],Q),F(S[h][4],Q);assert a<=1/(j+q1)<=1/(j+q0)<=b;pos+=1
 if P0[0][i]>=0:
  t0=P0[0][i];assert i in rep and P0[0][t0]<0
  s=rep[i];ds=[j for j,h in enumerate(S[t0][:3],1)if h>=0]
  assert len(ds)==2 and all(S[t0][j-1]==row[j-1]>=0 for j in ds)
  assert S[t0][3]<=row[3] and row[4]<=S[t0][4]
  a,b=ds;mi=image(str(b),extrema(edges[s][str(b)])[1]);ma=image(str(a),extrema(edges[s][str(a)])[0])
  p0,p1,p2,p3=map(lambda z:F(z,Q),S[t0][5:9])
  assert p0<=mi[0]<=mi[1]<=p1<p2<=ma[0]<=ma[1]<=p3
  partial.add(t0)
assert len(rep)+len(partial)==n
# Auxiliary coordinates are precisely the old enclosing hulls and narrower
# shape boxes; every legal new edge is inherited and every absent old
# branch is retained only as a geometry ghost, not a legal move.
edges_n=zero=ghost=0
for i,row in enumerate(V):
 o=S[mapping[i]];assert row[5:]==o[5:] and o[3]<=row[3]<row[4]<=o[4]
 assert G[i+1]==''.join('1'if x>=0 else '0'for x in o[:3])
 if i<ordinary:assert row[:5]==E[5][i][:5]
 for j,k in enumerate(row[:3],1):
  if k<0:
   ghost+=o[j-1]>=0
   continue
  assert mapping[k]==o[j-1]
  assert F(V[k][3],Q)<=1/(j+F(row[4],Q))<=1/(j+F(row[3],Q))<=F(V[k][4],Q)
  edges_n+=1
 if P1[0][i]>=0:
  k=P1[0][i];assert mapping[k]==P0[0][mapping[i]] and i<ordinary<=k and P1[0][k]<0
  assert V[k][3]<=row[3]<row[4]<=V[k][4] and V[k][:3]==E[5][E[7][0][i]][:3]
  zero+=1
# Every actual/aux root shape/hull agrees; check exact inward chain and
# actual row band is retained separately against final frozen table.
r=json.load(open(P/'roots.json'));intervals=[]
for root in r['roots']:
 i,j=divmod(root['row']//w//2,N)
 assert V[i][5:]==E[5][i][5:] and V[j][5:]==E[5][j][5:]
 lo,hi=map(F,root['guaranteed']);assert lo<hi;intervals.append((lo,hi))
for a,b in zip(intervals,intervals[1:]):assert max(a[0],b[0])<=min(a[1],b[1])
print(json.dumps(dict(old_literal_future_states=len(live),old_product_pairs=len(pairs),old_ordinary_checked=len(rep),old_partial_checked=len(partial),old_positive_edges=pos,aux_mapped_edges=edges_n,aux_zero_restrictions=zero,ghost_geometry_digits=ghost,root_count=len(intervals),chain_lower=str(min(x[0]for x in intervals)),chain_upper=str(max(x[1]for x in intervals)),status='PASS auxiliary geometry and exact chain')))
