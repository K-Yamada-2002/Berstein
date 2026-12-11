"""Read a frozen exact side quotient and construct its k-vote seed."""
import json,sys,numpy as np
from pathlib import Path
S,Q,O=map(Path,sys.argv[1:4]); mode=sys.argv[4]
m=json.loads((Q/'source-map.json').read_text());f=m['source_to_quotient'];n=len(f);q=m['states']
assert set(f)==set(range(q));h=(S/'candidate.dat').open().readline().split()
w=(int(h[4])-int(h[3])+1)*int(h[5]);O.mkdir(parents=True,exist_ok=True)
x=np.memmap(S/'projected.bin',dtype='u1',mode='r',shape=(n,n,w))
d=np.memmap(Q/'demand.bin',dtype='u1',mode='r',shape=(q,q,w))
v=np.zeros((q,q,w),dtype='u1'); b=np.bincount(f)
assert b.max()**2<256
for i,u in enumerate(f):
 for j,z in enumerate(f):v[u,z]+=x[i,j]
size=b[:,None,None]*b[None,:,None]
assert mode in {'or','majority','and'}
a={'or':v!=0,'majority':v*2>=size,'and':v==size}[mode]
assert not np.any(d>a),'demand lost from candidate seed'
a.astype('u1').tofile(O/'projected.bin')
for x in ('candidate.dat','demand.bin'):(O/x).symlink_to((Q/x).resolve())
(O/'start.demand').symlink_to('demand.bin')
print(json.dumps({'mode':mode,'rows':int(a.sum()),'demand':int(d.sum()),'quotient_states':q}))
