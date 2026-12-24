"""Read HINT2 block targets and dependencies as an explicit replay stream."""
import struct,sys
f=open(sys.argv[1],'rb')
def get(t):
 z=f.read(struct.calcsize(t));assert len(z)==struct.calcsize(t)
 return struct.unpack(t,z)
assert f.readline()==b'HINT2\n';N,W,D,T,S,dep=get('=6i')
n,=get('=Q');f.seek(n,1)
n,=get('=I');f.seek(8*n,1);f.seek(64,1)
n,=get('=Q');assert n==2*N*N*W
for _ in range(n):
 z,=get('=I');f.seek(8*z,1)
n,=get('=Q');f.seek(8*n,1)
n,=get('=Q');f.seek(4*n,1)
blocks,=get('=Q');print(blocks)
for _ in range(blocks):
 r,=get('=i');n,=get('=I');target=get('='+str(2*n)+'i')
 nd,=get('=Q');deps=[get('=3i')for _ in range(nd)]
 print(r,n,*target,nd)
 for z in deps:print(*z)
assert not f.read(1)
