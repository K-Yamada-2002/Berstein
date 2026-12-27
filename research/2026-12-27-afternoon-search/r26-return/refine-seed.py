"""Expand a coarse G1 capture conservatively into selected shape subcells.
No geometric assumption: rerun independent audit before interpreting result.
Every original donor band is copied to all selected subcells of its row."""
from pathlib import Path
import struct,sys,json
src,partition,out,*args=sys.argv[1:]; gnew=int(args[0]) if args else 2; assert gnew in (2,4);b=Path(src).read_bytes();h=list(struct.unpack_from('<10I',b));magic,N,W,D,G,S,depth,root,ra,n=h
assert magic==0x48535031 and G==1
sub=set(map(int,Path(partition).read_text().split()))
assert all(0<=r<2*N*N*W for r in sub)
def cells(r):return [gnew*gnew*r+j for j in range(gnew*gnew)] if r in sub else [gnew*gnew*r]
assert root not in sub
p=40;bs=[]
for k in range(n):
 r,nt,nd=struct.unpack_from('<3I',b,p);p+=12
 tr=[]
 for _ in range(nt):
  tr.append(struct.unpack_from('<2I',b,p));p+=8
 deps=[]
 for _ in range(nd):
  j,a,z=struct.unpack_from('<3I',b,p);p+=12
  for q in cells(j):deps.append((q,a,z))
 deps.sort()
 for q in cells(r):bs.append((q,tr,deps))
assert p==len(b)
h[4]=gnew;h[7]=gnew*gnew*root;h[9]=len(bs)
with open(out,'wb')as f:
 f.write(struct.pack('<10I',*h))
 for r,tr,ds in bs:
  f.write(struct.pack('<3I',r,len(tr),len(ds)))
  for a,z in tr:f.write(struct.pack('<2I',a,z))
  for j,a,z in ds:f.write(struct.pack('<3I',j,a,z))
print(json.dumps(dict(old_blocks=n,refined_blocks=len(bs),partition_rows=len(sub),old_root=root,new_root=gnew*gnew*root)))
