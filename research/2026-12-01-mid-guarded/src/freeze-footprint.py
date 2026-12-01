"""Build an exact discovery subset containing every pending or cached witness atom."""
from array import array
from struct import unpack
from pathlib import Path
import sys,numpy as np,json
state,seed,base,nflag=sys.argv[1:];w=281;t=32;fr=int(nflag)
b=np.fromfile(seed,dtype='u1');v=np.zeros_like(b)
with open(state,'rb')as f:
 def r():return unpack('<Q',f.read(8))[0]
 assert r()==0x4252535441544531
 n=r();assert n==len(b) and n%(w*t)==0
 for _ in range(r()):v[r()]=1
 counters=tuple(r()for _ in range(4))
 q=np.frombuffer(f.read(n),dtype='u1');assert len(q)==n
 v |= q
 queue=r();f.seek(queue*8,1)
 for parity in [0,1]:
  nr=r()
  for _ in range(nr):
   a,nx=r(),r();v[a]=1
   ids=array('Q'); ids.fromfile(f,nx)
   v[np.frombuffer(ids,dtype='<u8')]=1
 assert f.read()==b''
assert not (v>b).any()
if fr:
 C=v.reshape(-1,w,t).any(axis=2)
 windows=np.zeros_like(C)
 for k in range(-fr,fr+1):
  if k==0:windows|=C
  elif k<0:windows[:,:k]|=C[:,-k:]
  else:windows[:,k:]|=C[:,:-k]
 v=np.where(windows[:,:,None],b.reshape(-1,w,t),0).flatten()
v.tofile(base)
print(json.dumps(dict(counters=counters,old=int(b.sum()),new=int(v.sum()),queue=queue,fringe=fr)))
