"""Independent bytewise pair-block map, no mmap or primary remapper."""
import json,sys,hashlib
m=json.load(open('map.json'));N,W,mp=m['old_states'],m['W'],m['old'];K=len(mp)
def block(f):
 h=hashlib.sha256();n=0
 for _ in range(2*W):
  l=f.readline();assert l.endswith(b'\n');h.update(l);n+=bool(l.strip())
 return h.digest(),n
with open(sys.argv[1],'rb')as f:
 old=[block(f)for i in range(N*N)];assert not f.read(1)
with open(sys.argv[2],'rb')as f:
 total=0
 for i in mp:
  for j in mp:
   a,n=block(f);assert (a,n)==old[i*N+j];total+=n
 assert not f.read(1)
print(json.dumps(dict(old_rows=2*N*N*W,new_rows=2*K*K*W,nonempty_new=total,all_pair_blocks_exact=True)))
