"""Check exact Cartesian expansion without sharing transform code."""
from pathlib import Path
from collections import Counter
import struct,sys,json
def read(p):
 data=Path(p).read_bytes();h=struct.unpack_from('<10I',data);assert h[0]==0x48535031
 off=40;bs=[]
 for _ in range(h[-1]):
  r,nt,nd=struct.unpack_from('<3I',data,off);off+=12;tr=[];ds=[]
  for _ in range(nt):tr.append(struct.unpack_from('<2I',data,off));off+=8
  for _ in range(nd):ds.append(struct.unpack_from('<3I',data,off));off+=12
  bs.append((r,tuple(sorted(tr)),tuple(sorted(ds))))
 assert off==len(data)
 return h,bs
a,partition,b=sys.argv[1:];old,O=read(a);new,B=read(b);G=new[4];g2=G*G;assert old[4]==1 and G in (2,4)
assert old[:4]==new[:4] and old[5:7]==new[5:7] and new[7]==g2*old[7] and old[8]==new[8]
P=set(map(int,Path(partition).read_text().split()));assert old[7] not in P
result=[];donors=0
for r,tar,ds in O:
 req=Counter()
 for j,l,h in ds:
  for x in range(G if j in P else 1):
   for y in range(G if j in P else 1):req[(j*g2+x*G+y,l,h)]+=1
 allreq=tuple(sorted(req.elements()));donors+=len(allreq)
 for x in range(G if r in P else 1):
  for y in range(G if r in P else 1):
   result.append((r*g2+x*G+y,tar,allreq))
assert Counter(result)==Counter(B)
print(json.dumps(dict(G=G,old_blocks=len(O),all_refined_blocks=len(B),expanded_donor_entries_before_parent_duplication=donors,exact_cartesian_check='pass')))
