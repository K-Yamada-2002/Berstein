"""Reduce the exact outward shape support to tiny closed mesh masks.
Independent coarser recurrence in ordinary-shape coordinates (2^20).
Both are overapproximations; intersect them if useful. No physical gap claim."""
from pathlib import Path
from bisect import bisect_left
import json
from collections import defaultdict
Q=1<<40;rows=Path('../rescache/state/chart').read_text().splitlines();chart=[list(map(int,l.split()))for l in rows[1:43]];partials=list(map(int,rows[44].split()))
U=json.load(open('physical-shape.json'))['table_states'];SIZES=(16,32,64)
# Build using explicit activating paths (different from direct core-start graph).
words={i:('2'+'11312112',)for i in [8,11,13,22,27,30,31,33]};words.update({i:('1'+'21311231',)for i in [7,18,19,20]})
G=[(1,()),(32,())];idx={x:i for i,x in enumerate(G)};E=[]
for i,w in G:
 for d,j in enumerate(chart[i][:3],1):
  if j<0:continue
  tail=tuple(sorted({u[1:]for u in w+words.get(i,())if u[0]==str(d)}))
  if ''in tail:continue
  z=(j,tail)
  if z not in idx:idx[z]=len(G);G.append(z)
  E.append((idx[i,w],d,idx[z]))
assert len(G)==47 and len(E)==117
P=1<<20
# independent coarse interval recurrence: rational endpoint maps at 2^20,
# merge first all intervals (hull), later merge only touching grid ranges.
def union(w,all0=False):
 out=[]
 for a,b in sorted(w):
  if out and (all0 or out[-1][1]>=a):out[-1]=(out[-1][0],max(out[-1][1],b))
  else:out.append((a,b))
 return out
A=[[(0,P)]for _ in G]
for k in range(24):
 Z=[[]for _ in G];Z[0].append((8*P//13,(8*P+12)//13));Z[1].append((10*P//13,(10*P+12)//13))
 for i,d,j in E:
  for a,b in A[i]:Z[j].append((P*P//(d*P+b),(P*P+d*P+a-1)//(d*P+a)))
 A=[union(z,k<15)for z in Z]
V=[[]for _ in range(42)]
for n,(i,w)in enumerate(G):
 for j in (i,partials[i]):
  if j>=0:V[j].extend((a*(Q//P),b*(Q//P))for a,b in A[n])
V=[union(v)for v in V]
def masks(state,S):
 result=[]
 for i,v in enumerate(state):
  lo,hi=chart[i][3:5];end=[b for a,b in v];m=0
  for j in range(S):
   a=lo+(hi-lo)*j//S;b=lo+(hi-lo)*(j+1)//S
   k=bisect_left(end,a)
   if k<len(v)and v[k][0]<=b:m|=1<<j
  result.append(m)
 return result
out={}
for S in SIZES:
 a=masks(U,S);b=masks(V,S);c=[x&y for x,y in zip(a,b)]
 out[S]={'fine':a,'coarse':b,'intersection':c,'count':[sum(x.bit_count()for x in v)for v in (a,b,c)],'total':42*S}
print(json.dumps(out,indent=2))
