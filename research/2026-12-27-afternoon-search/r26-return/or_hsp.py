"""Independent OR of AND fixed point on exact bit masks, no geometry inference."""
from collections import defaultdict
from pathlib import Path
import struct,json,sys
bs=[]; head=None;W=defaultdict(int)
def M(a,h):assert 0<=a<h<=D;return ((1<<(h-a))-1)<<a
for path in sys.argv[1:]:
 d=Path(path).read_bytes();v=struct.unpack_from('<10I',d);magic,N,W0,D,G,S,depth,root,ra,n=v
 assert magic==0x48535031
 if head is None:head=v[:-1]
 else:assert head==v[:-1]
 p=40
 for _ in range(n):
  r,nt,nd=struct.unpack_from('<3I',d,p);p+=12
  assert 0<=r<2*N*N*W0*G*G and nt
  m=0;deps=defaultdict(int)
  for _ in range(nt):
   a,h=struct.unpack_from('<2I',d,p);p+=8;mask=M(a,h);assert not m&mask;m|=mask
  for _ in range(nd):
   j,a,h=struct.unpack_from('<3I',d,p);p+=12;assert 0<=j<2*N*N*W0*G*G;deps[j]|=M(a,h)
  bs.append((r,m,dict(deps)));W[r]|=m
  for j,x in deps.items():W[j]|=x
 assert p==len(d)
W[root]|=M(ra,ra+1)
def project(v):
 P=defaultdict(int)
 for r,m,ds in v:P[r]|=m
 return P
P=project(bs);wanted=sum(v.bit_count()for v in W.values())
proofs=sum(v.bit_count()for v in P.values())
layers=[{'blocks':len(bs),'atoms':proofs,'root':bool(P[root]&M(ra,ra+1))}]
while bs:
 new=[b for b in bs if all(v&~P[j]==0 for j,v in b[2].items())]
 if len(new)==len(bs):break
 bs=new;P=project(bs)
 layers.append({'blocks':len(bs),'atoms':sum(v.bit_count()for v in P.values()),'root':bool(P[root]&M(ra,ra+1))})
print(json.dumps({'input':[Path(p).name for p in sys.argv[1:]],'wanted_atoms':wanted,'proved_atoms':proofs,'initial_missing':wanted-proofs,'layers':layers,'core_atoms':layers[-1]['atoms'],'root_in_core':layers[-1]['root']},indent=2))
