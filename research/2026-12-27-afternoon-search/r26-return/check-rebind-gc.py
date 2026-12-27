"""Independent target equivalence, donor subset, then rooted reach GC."""
from pathlib import Path
from collections import Counter, defaultdict,deque
import struct,sys,json
a,b,out=sys.argv[1:]
def read(p):
 d=Path(p).read_bytes();h=struct.unpack_from('<10I',d);assert h[0]==0x48535031
 off=40;bs=[]
 def read_mask(m,iset):return m|((1<<(iset[1]-iset[0]))-1)<<iset[0]
 for _ in range(h[-1]):
  start=off;r,nt,nd=struct.unpack_from('<3I',d,off);off+=12;m=0;deps=defaultdict(int)
  for _ in range(nt):
   x=struct.unpack_from('<2I',d,off);off+=8;m=read_mask(m,x)
  for _ in range(nd):
   j,l,h0=struct.unpack_from('<3I',d,off);off+=12;deps[j]=read_mask(deps[j],(l,h0))
  bs.append((r,m,dict(deps),d[start:off]))
 assert off==len(d)
 return h,bs
H,A=read(a);h,B=read(b);assert H==h and len(A)==len(B)
def index(bs):
 P=defaultdict(int);idx={}
 for r,m,ds,raw in bs:
  assert not P[r]&m;P[r]|=m
  assert (r,m) not in idx;idx[(r,m)]=ds
 return idx
IA,IB=index(A),index(B);assert IA.keys()==IB.keys()
for k,ds in IB.items():assert all(v&~IA[k].get(j,0)==0 for j,v in ds.items())
own=defaultdict(list)
for k,(r,m,ds,raw) in enumerate(B):own[r].append(k)
P=defaultdict(int);reach=defaultdict(int);todo=deque();queued=set()
def add(r,m):
 if m&~reach[r]:
  reach[r]|=m
  if r not in queued:todo.append(r);queued.add(r)
add(h[7],1<<h[8]);keep=set()
while todo:
 r=todo.popleft();queued.remove(r)
 for k in own[r]:
  if k in keep:continue
  j,m,ds,_=B[k]
  if not m&reach[r]:continue
  keep.add(k);P[j]|=m;add(j,m)
  for q,v in ds.items():add(q,v)
with open(out,'wb') as f:
 f.write(struct.pack('<10I',*h[:-1],len(keep)))
 for k,(_,_,_,raw) in enumerate(B):
  if k in keep:f.write(raw)
print(json.dumps(dict(original_blocks=len(B),reachable_blocks=len(keep),target_equivalence='pass',donor_subset='pass',proved_atoms=sum(v.bit_count()for v in P.values()),wanted_atoms=sum(v.bit_count()for v in reach.values()),missing_atoms=sum((v&~P[r]).bit_count()for r,v in reach.items()))))
