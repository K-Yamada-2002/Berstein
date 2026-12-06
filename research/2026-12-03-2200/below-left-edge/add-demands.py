"""Expand the checked scope to additional exact physical demand atoms.
Only modifies traversal bookkeeping, not graph/mask semantics or witnesses.
The C++ restarter revalidates the resulting file; proof still needs fixed replay.
"""
import argparse
import json
from pathlib import Path
from shutil import copyfileobj
from struct import unpack,pack
import numpy as np

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("checkpoint");p.add_argument("old_demand");p.add_argument("new_demand");p.add_argument("output")
a=p.parse_args()
old=Path(a.checkpoint);dest=Path(a.output)
assert old.resolve()!=dest.resolve() and not dest.exists()
def read(f,n=1):
 raw=f.read(n*8);assert len(raw)==n*8
 return unpack(f"<{n}Q",raw)
def write(f,u):f.write(np.asarray(u,dtype='<u8').tobytes())
with old.open('rb') as f:
 magic,N,T=read(f,3)
 assert magic==0x53434f5045303031 and T==32 and N%T==0
 alive,pending,done=(np.fromfile(f,dtype='u1',count=N)for _ in range(3))
 assert all(len(x)==N for x in (alive,pending,done)) and np.all(done<=alive)
 M=np.fromfile(a.old_demand,dtype='u1');K=np.fromfile(a.new_demand,dtype='u1')
 assert N==len(M)==len(K) and np.all(K<=1) and np.all(M<=K)
 oldrows=np.flatnonzero(M)
 roots=read(f,1)[0];assert tuple(oldrows)==read(f,roots)
 stats=read(f,4)
 nqueue=read(f)[0];order=list(read(f,nqueue));queued=set(order)
 assert len(queued)==len(order)
 added=np.flatnonzero(K>M);dead=added[alive[added]==0]
 if len(dead):
  print(json.dumps(dict(usable=False,new_roots=len(added),dead=dead.tolist())))
  raise SystemExit(1)
 newly_queued=0
 for x in added:
  if done[x]:continue
  pending[x]=1;q=int(x)//T
  if q not in queued:
   order.append(q);queued.add(q);newly_queued+=1
 tmp=dest.with_name(dest.name+'.tmp')
 assert not tmp.exists()
 with tmp.open('xb') as g:
  write(g,[magic,N,T])
  for ar in (alive,pending,done):ar.tofile(g)
  z=np.flatnonzero(K);write(g,[len(z)]);write(g,z)
  write(g,stats);write(g,[len(order)]);write(g,order)
  copyfileobj(f,g,1<<20)
 tmp.rename(dest)
 print(json.dumps(dict(usable=True,new_roots=len(added),newly_queued=newly_queued,total_roots=len(z),previous_queue=nqueue)))
