"""Build a thin no-failure checkpoint from a standard complete search state."""
from pathlib import Path
from struct import unpack,pack
import io,sys,json
src,dst=sys.argv[1:]
with open(src,'rb') as f:
 def read():return unpack('<Q',f.read(8))[0]
 magic,N,T=read(),read(),read()
 assert magic==0x53434f5045303031 and T<=64
 alive=f.read(N);pending=f.read(N);done=f.read(N)
 assert len(alive)==len(pending)==len(done)==N
 rr=read();roots=f.read(8*rr)
 stats=[read()for _ in range(4)]
 assert stats[2]==stats[3]==0,'cannot thin a checkpoint with past deletions'
 nt=read();todo=f.read(8*nt);assert len(todo)==8*nt
 out=Path(dst)
 if len(sys.argv)>3:raise AssertionError
 out.write_bytes(pack('<QQQQ',0x53434f504c495431,N,T,rr)+roots+pack('<QQQQQ',*stats,nt)+todo+pending+done)
 print(json.dumps(dict(cells=stats[0],atoms=stats[1],queued=nt,done=done.count(1),pending=pending.count(1),bytes=out.stat().st_size)))
