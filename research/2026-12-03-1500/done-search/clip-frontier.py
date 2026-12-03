"""Try a fixed subfamily of already visited W13 atoms, which still need replay."""
from pathlib import Path
import struct,sys,json
a,mask,root,mode,out=sys.argv[1:]
a=Path(a)
with open(a,'rb') as f:
 m,n,t=struct.unpack('<QQQ',f.read(24))
 assert m==0x53434f5045303031
 alive=f.read(n)
 pending=f.read(n)
 done=f.read(n)
source=Path(mask).read_bytes()
demand=Path(root).read_bytes()
assert len(alive)==len(pending)==len(done)==len(source)==len(demand)==n
indices=[i for i,k in enumerate(demand) if k]
M=bytearray(done if mode=='strict' else bytes(x|y for x,y in zip(done,pending)))
for i in range(n):
 if not alive[i]:M[i]=0
for i in indices:
 assert alive[i] and source[i]
 M[i]=1
Path(out).write_bytes(M)
print(json.dumps({'n':n,'used':M.count(1),'root_count':len(indices),'root_in_visits':sum(done[i] for i in indices),'root_already_pending':sum(pending[i] for i in indices)}))
