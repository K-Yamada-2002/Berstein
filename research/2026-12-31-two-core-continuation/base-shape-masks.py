"""Unconditional base-language physical past support. No H2 restriction
is used, so the necessary geometric pruning cannot assume avoidance that
is itself being established. Two independent integer grid recurrences.
"""
from pathlib import Path
from bisect import bisect_left
import json
Q=1<<40;rows=Path('../rescache/state/chart').read_text().splitlines();chart=[list(map(int,l.split())) for l in rows[1:43]];partial=list(map(int,rows[44].split()))
# All ordinary base chart states may occur long before the current boundary;
# start all [0,unit]. Roots at ordinary states 1,32 with exact q ratios.
E=[(i,d,j)for i,r in enumerate(chart[:34])for d,j in enumerate(r[:3],1)if j>=0];assert all(j<34 for _,_,j in E)
G={1,32};q=list(G)
for i in q:
 for a,d,j in E:
  if a==i and j not in G:G.add(j);q.append(j)

def recurrence(unit,gap,coarse=False):
 def merge(v,k):
  out=[]
  for l,h in sorted(v):
   assert 0<=l<=h<=unit
   if out and (k<15 or out[-1][1]+gap>=l):out[-1]=(out[-1][0],max(out[-1][1],h))
   else:out.append((l,h))
  return out
 h=[[(0,unit)]for _ in range(34)]
 # Direct image of reversed-CF coordinate r -> 1/(digit+r).
 for k in range(24):
  u=[[]for _ in range(34)];u[1].append((8*unit//13,(8*unit+12)//13));u[32].append((10*unit//13,(10*unit+12)//13))
  for i,d,j in E:
   for l,r in h[i]:
    if coarse:
     e=unit*unit;up0,rem=divmod(e,d*unit+l);up0+=bool(rem);lo0=e//(d*unit+r)
    else:
     lo0=unit*unit//(d*unit+r);up0=-(-unit*unit//(d*unit+l))
    u[j].append((lo0,up0))
  h=[merge(v,k)for v in u]
 table=[[]for _ in range(42)]
 for i in range(34):
  for j in (i,partial[i]):
   if j>=0:table[j].extend((a*(Q//unit),b*(Q//unit))for a,b in h[i])
 # In final table union use common Q scale, no additional widening needed.
 def unite(v):
  o=[]
  for l,h in sorted(v):
   if o and o[-1][1]>=l:o[-1]=(o[-1][0],max(o[-1][1],h))
   else:o.append((l,h))
  return o
 return [unite(v)for v in table]
A=recurrence(Q,256);B=recurrence(1<<20,0,True)
# Match exactly the checker's shape(s,j) floor knots and take closed intersections.
def masks(state,S):
 result=[]
 for i,v in enumerate(state):
  lo,hi=chart[i][3:5];end=[b for a,b in v];m=0
  for j in range(S):
   a=lo+(hi-lo)*j//S;b=lo+(hi-lo)*(j+1)//S;k=bisect_left(end,a)
   if k<len(v)and v[k][0]<=b:m|=1<<j
  result.append(m)
 return result
out={}
for S in (16,32,64):
 a=masks(A,S);b=masks(B,S);c=[x&y for x,y in zip(a,b)]
 out[S]={'fine':a,'coarse':b,'intersection':c,'count':[sum(x.bit_count()for x in v)for v in (a,b,c)],'total':42*S}
print(json.dumps({'ordinary_edges':len(E),'root_reachable':len(G),'masks':out},indent=2))
