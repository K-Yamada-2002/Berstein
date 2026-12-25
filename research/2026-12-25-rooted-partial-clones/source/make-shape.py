"""Mark all shape cells touched after K digits from any state interval,
plus shallower paths from fixed physical root. Preserve envelope shape
for zero-digit pair restriction. Closed union, all rational."""
from pathlib import Path
from fractions import Fraction as F
import sys,json
from bisect import bisect_left,bisect_right
p=Path(sys.argv[1]);S=int(sys.argv[2]);K=int(sys.argv[3]);data=list(map(int,(p/'chart').read_text().split()));N,W,D,T,Q=data[:5]
rows=[data[5+9*i:5+9*(i+1)] for i in range(N)]
partial=data[-N:];geom=[(F(r[3],Q),F(r[4],Q))for r in rows]
cuts=[[F(r[3]+(r[4]-r[3])*k//S,Q)for k in range(S+1)]for r in rows]
mask=[[False]*S for _ in rows]
def mark(i,z):
 a,b=z;assert geom[i][0]<=a<=b<=geom[i][1],(i,z,geom[i])
 for k in range(max(0,bisect_left(cuts[i],a)-1),min(S,bisect_right(cuts[i],b))):mask[i][k]=True
 if partial[i]>=0:mark(partial[i],z)
def step(d,z):return 1/(d+z[1]),1/(d+z[0])
def path(i,z,k):
 if not k:mark(i,z);return 1
 return sum(path(j,step(d,z),k-1) for d,j in enumerate(rows[i][:3],1)if j>=0)
long=sum(path(i,geom[i],K) for i in range(N))
short=0
for r in json.loads((p/'root-bindings.json').read_text()):
 g=r['row']//W//2;i,j=divmod(g,N)
 for n,w in zip((i,j),r['pair']):
  z=(F(0),F(0))
  for d in w:z=step(int(d),z)
  short+=sum(path(n,z,k)for k in range(K))
(p/f'shape-{S}-{K}.mask').write_text(f'{N} {S}\n'+'\n'.join(''.join('1'if x else '0'for x in row)for row in mask)+'\n')
print(json.dumps(dict(states=N,S=S,K=K,long_paths=long,short_paths=short,active_cells=sum(sum(x)for x in mask),total_cells=N*S)))
