from pathlib import Path
import subprocess as sp,struct,sys,json
for fn in sys.argv[1:]:
 p=sp.Popen(['zstd','-qdc','--',fn],stdout=sp.PIPE);s=p.stdout
 def get():
  x=s.read(8);assert len(x)==8,fn
  return struct.unpack('<Q',x)[0]
 def skip(n):
  while n:
   z=s.read(min(n,1<<20));assert z,fn
   n-=len(z)
 magic,N,T=get(),get(),get();assert magic==0x53434f5045303031 and 0<T<=64 and 0<N<2**32
 skip(3*N)
 m=get();assert 0<m<100000
 roots=[get()for _ in range(m)]
 cells,atoms,failed,reopened=[get()for _ in range(4)];queued=get()
 print(json.dumps(dict(file=str(Path(fn)),cells=cells,atoms=atoms,failed=failed,reopened=reopened,queued=queued,roots=roots,N=N,T=T)))
 p.stdout.close();p.terminate();p.wait(timeout=10)
