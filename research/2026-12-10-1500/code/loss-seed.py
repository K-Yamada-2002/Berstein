"""Compact a loss-only snapshot. Contains no proof or chosen dependency queue."""
from pathlib import Path
from hashlib import sha256
import sys, lzma,base64,json
op,seed0,c,d=sys.argv[1:]
seed=Path(seed0).read_bytes()
def digest(b):return sha256(b).hexdigest()
if op=='encode':
 candidate=Path(c).read_bytes();assert len(seed)==len(candidate)
 old=-1;out=bytearray();N=0
 for i,(x,y) in enumerate(zip(seed,candidate)):
  if x==y:continue
  assert x==1 and y==0
  z=i-old;old=i;N+=1
  while z>=128:out.append((z&127)|128);z>>=7
  out.append(z)
 obj=dict(encoding='positive unsigned LEB128 gaps then XZ then base64',initial=digest(seed),length=len(seed),
          result=digest(candidate),losses=N,data=base64.b64encode(lzma.compress(out,preset=6)).decode('ascii'))
 Path(d).write_text(json.dumps(obj)+'\n')
else:
 assert op=='decode';obj=json.loads(Path(c).read_text())
 assert len(seed)==obj['length'] and digest(seed)==obj['initial']
 a=bytearray(seed);p=-1;cnt=z=bits=0
 for b in lzma.decompress(base64.b64decode(obj['data'],validate=True)):
  z|=(b&127)<<bits
  if b&128:bits+=7;continue
  assert z>0
  p+=z;assert 0<=p<len(a) and a[p]==1
  a[p]=0;cnt+=1;z=bits=0
 assert z==bits==0 and cnt==obj['losses'] and digest(a)==obj['result']
 Path(d).write_bytes(a)
