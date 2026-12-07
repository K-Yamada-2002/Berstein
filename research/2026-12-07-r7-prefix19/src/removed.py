"""Project the accepted previous bitmap, then reconstruct a literal removal set."""
import sys,struct,hashlib
from pathlib import Path
import numpy as np
mode,seed,exact,delta=sys.argv[1:]
s=Path(seed);q=Path(exact);p=Path(delta)
a=np.memmap(s,dtype=np.uint8,mode='r')
assert len(a)<2**32 and np.max(a)==1
if mode=='pack':
 b=np.memmap(q,dtype=np.uint8,mode='r');assert len(a)==len(b)
 out=0;prev=-1
 with p.open('wb') as f:
  for k in range(0,len(a),1_000_000):
   u,v=a[k:k+1_000_000],b[k:k+1_000_000]
   assert np.all(u>=v)
   for i in np.flatnonzero(u!=v):
    j=k+int(i);assert j>prev
    f.write(struct.pack('<I',j-prev));prev=j;out+=1
else:
 assert mode=='apply'
 q.write_bytes(s.read_bytes());b=np.memmap(q,dtype=np.uint8,mode='r+')
 D=p.read_bytes();assert not len(D)%4
 prev=-1;out=0
 for (d,) in struct.iter_unpack('<I',D):
  i=prev+d
  assert prev<i<len(b) and b[i]==1
  b[i]=0;prev=i;out+=1
 b.flush()
h=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
print(f'{mode}: {out} removed entries; {h(q)}')
