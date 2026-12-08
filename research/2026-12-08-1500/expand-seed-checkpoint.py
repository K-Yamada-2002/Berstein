"""Enlarge an untrusted scope seed without invalidating cached covers."""
import sys,struct,subprocess as p,shutil,json,tempfile
from pathlib import Path
base,seed,out=map(Path,sys.argv[1:])
assert len({a.resolve() for a in (base,seed,out)})==3 and not out.exists()
pending=out.with_suffix('.tmp')
with seed.open('rb') as fresh, pending.open('wb') as dest, tempfile.TemporaryFile() as historical:
 with p.Popen(['zstd','-qdc','--',str(base)],stdout=p.PIPE) as dec:
  with p.Popen(['zstd','-q','-2','-c'],stdin=p.PIPE,stdout=dest) as enc:
   head=dec.stdout.read(24)
   magic,n,T=struct.unpack('<QQQ',head)
   assert magic==0x53434f5045303031 and seed.stat().st_size==n
   enc.stdin.write(head);old=0;add=0
   for k in range(0,n,1<<20):
    m=min(1<<20,n-k)
    a=dec.stdout.read(m); b=fresh.read(m)
    assert len(a)==len(b)==m and not set(a)-{0,1} and not set(b)-{0,1}
    assert (int.from_bytes(a,'little') & int.from_bytes(b,'little'))==int.from_bytes(a,'little')
    old+=a.count(1);add+=b.count(1)-a.count(1)
    enc.stdin.write(b)
    historical.write(a)
   # Former dead cells can carry stale pending bits. Clear those bits;
   # keep the canonical queue and all existing witnesses untouched.
   historical.seek(0)
   for k in range(0,n,1<<20):
    m=min(1<<20,n-k)
    a=historical.read(m); b=dec.stdout.read(m)
    assert len(a)==len(b)==m
    enc.stdin.write((int.from_bytes(a,'little') & int.from_bytes(b,'little')).to_bytes(m,'little'))
   shutil.copyfileobj(dec.stdout,enc.stdin,1<<20)
   enc.stdin.close();assert dec.wait()==enc.wait()==0
pending.rename(out)
print(json.dumps(dict(old_rows=old,new_rows=old+add,additions=add,cached_witnesses_preserved=True)))
