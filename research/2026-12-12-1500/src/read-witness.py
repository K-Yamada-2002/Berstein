import json,subprocess,sys,struct,mmap
from pathlib import Path
cp,seed=sys.argv[1:]; p=subprocess.Popen(['zstd','-qdc',cp],stdout=subprocess.PIPE); s=p.stdout
def U():
 b=s.read(8);assert len(b)==8;return struct.unpack('<Q',b)[0]
magic,N,T=U(),U(),U();assert magic==0x53434f5045303031 and 0<T<=64
q=N*3
while q:
 b=s.read(min(q,1<<20));assert b;q-=len(b)
roots=[U()for _ in range(U())];checks,atoms,loss,reopens=U(),U(),U(),U()
_=[U()for _ in range(U())]
with open(seed,'rb') as h,mmap.mmap(h.fileno(),0,access=mmap.ACCESS_READ) as m:
 assert len(m)==N
 w={}
 for _ in range(U()):
  a=U();v=[U()for _ in range(U())]
  if a in roots:w[a]=dict(deps=v,missing=[b for b in v if m[b]==0])
 assert s.read()==b'' and p.wait()==0
 print(json.dumps(dict(N=N,types=T,checks=checks,atoms=atoms,loss=loss,reopens=reopens,roots=roots,witnesses=w)))
