"""Portable compact search seed, not a survivor/certificate claim."""
import sys,hashlib,struct,numpy as np,subprocess,lzma,json
from pathlib import Path
checkpoint,source,graph,out=map(Path,sys.argv[1:5])
orig=np.memmap(source,mode='r',dtype='u1')
p=subprocess.Popen(['zstd','-dc',str(checkpoint)],stdout=subprocess.PIPE);f=p.stdout
u=lambda:struct.unpack('<Q',f.read(8))[0]
assert u()==0x53434f5045303031 and u()==len(orig) and u()==32
h=hashlib.sha256();lost=0;prior=-1;dh=hashlib.sha256()
with lzma.open(out,'wb',preset=3) as dest:
 for k in range(0,len(orig),2**20):
  a=orig[k:k+2**20];b=f.read(len(a));assert len(b)==len(a);h.update(b)
  v=np.frombuffer(b,'u1');assert np.all(v<=a)
  for i in np.flatnonzero(v!=a):
   j=k+int(i);assert j>prior;s=struct.pack('<I',j-prior);dest.write(s);dh.update(s);prior=j;lost+=1
clear=2*len(orig)
while clear: 
 b=f.read(min(2**20,clear));assert b;clear-=len(b)
roots=[u() for _ in range(u())]
cells,tests,failed,reopened,queued=u(),u(),u(),u(),u()
while f.read(2**20):pass
assert p.wait()==0
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
print(json.dumps(dict(source=sha(source),candidate=sha(graph),checkpoint=sha(checkpoint),delta_sha256_uncompressed=dh.hexdigest(),delta_sha256_xz=sha(out),admissible=h.hexdigest(),lost=lost,cells=cells,tests=tests,failed=failed,reopened=reopened,queued=queued,roots=roots,status='untrusted search seed; not a proof or full survivor set')))
