"""Independent sparse closure census for shape-product captures.
Each block is a conditional proof; disjoint target ownership required.
A positive core would still require full independent geometric replay."""
from pathlib import Path
from collections import defaultdict,deque
import struct,json,sys
p=Path(sys.argv[1]);data=p.read_bytes();head=struct.unpack_from('<10I',data)
magic,N,W,D,G,S,depth,root,ra,n=head;assert magic==0x48535031
p0=40;P=defaultdict(int);Wn=defaultdict(int);rev=defaultdict(list);blocks=[]
def mask(a,b):
 assert 0<=a<b<=D
 return ((1<<(b-a))-1)<<a
def count(dic):return sum(x.bit_count()for x in dic.values())
for k in range(n):
 r,nt,nd=struct.unpack_from('<3I',data,p0);p0+=12;assert 0<=r<2*N*N*W*G*G
 target=0
 for _ in range(nt):
  a,b=struct.unpack_from('<2I',data,p0);p0+=8;v=mask(a,b);assert not target&v;target|=v
 assert target and not target&P[r]
 P[r]|=target;Wn[r]|=target
 ds=defaultdict(int)
 for _ in range(nd):
  j,a,b=struct.unpack_from('<3I',data,p0);p0+=12;assert 0<=j<2*N*N*W*G*G;ds[j]|=mask(a,b)
 for j,v in ds.items():Wn[j]|=v;rev[j].append(k)
 blocks.append((r,target,ds))
assert p0==len(data)
Wn[root]|=mask(ra,ra+1)
target=count(P);wanted=count(Wn);missing=sum((v&~P[r]).bit_count()for r,v in Wn.items())
projected=defaultdict(int);projected_w=defaultdict(int)
for r,v in P.items():projected[r//(G*G)]|=v
for r,v in Wn.items():projected_w[r//(G*G)]|=v
q=deque(k for k,(r,v,ds)in enumerate(blocks)if any(d&~P[j]for j,d in ds.items()))
queued=set(q);live=set(range(n));initial=len(q)
while q:
 k=q.popleft();assert k in live;live.remove(k)
 r,v,ds=blocks[k];assert v&~P[r]==0;P[r]&=~v
 for j in rev[r]:
  if j in live and j not in queued and blocks[j][2][r]&v:
   q.append(j);queued.add(j)
core=count(P)
print(json.dumps(dict(file=p.name,blocks=n,grid=D,shape_product=G,shape=S,depth=depth,proved_atoms=target,wanted_atoms=wanted,missing_atoms=missing,projected_proved=count(projected),projected_wanted=count(projected_w),initial_bad=initial,core_atoms=core,core_blocks=len(live),root_in_core=bool(P[root]&mask(ra,ra+1)))))
