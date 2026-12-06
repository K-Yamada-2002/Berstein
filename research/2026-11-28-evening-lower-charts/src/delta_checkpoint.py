"""Diff between two monotonically pruned, explicitly pinned Boolean checkpoints."""
import argparse,base64,hashlib,json,lzma
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('mode',choices=['pack','apply'])
p.add_argument('base',type=Path)
p.add_argument('data',type=Path)
p.add_argument('out',type=Path)
p.add_argument('--expect-base')
p.add_argument('--expect-final')
a=p.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
b=a.base.read_bytes()
assert b.count(0)+b.count(1)==len(b)
if a.expect_base:assert sha(b)==a.expect_base
if a.mode=='pack':
 z=a.data.read_bytes()
 assert len(z)==len(b) and z.count(0)+z.count(1)==len(z)
 c=bytearray((len(b)+7)//8)
 for i,(x,y) in enumerate(zip(b,z)):
  assert y<=x,"this is not a decreasing checkpoint chain"
  if x!=y:c[i//8]|=1<<(i%8)
 body=base64.b64encode(lzma.compress(c,preset=6)).decode('ascii')
 a.out.write_text('\n'.join(body[i:i+88] for i in range(0,len(body),88))+'\n')
else:
 assert a.expect_base and a.expect_final,"require both pins when applying a delta"
 c=lzma.decompress(base64.b64decode(b''.join(a.data.read_bytes().split()),validate=True))
 assert len(c)==(len(b)+7)//8
 if len(b)%8:assert c[-1]>>(len(b)%8)==0
 z=bytearray(b)
 for i,byte in enumerate(c):
  while byte:
   d=byte&-byte; byte-=d
   k=8*i+d.bit_length()-1
   assert z[k]==1
   z[k]=0
 assert sha(z)==a.expect_final
 a.out.write_bytes(z)
if a.expect_final:assert sha(z)==a.expect_final
print(json.dumps(dict(size=len(b),base_sha256=sha(b),final_sha256=sha(z),base_count=b.count(1),
 final_count=z.count(1),deleted=b.count(1)-z.count(1))))
