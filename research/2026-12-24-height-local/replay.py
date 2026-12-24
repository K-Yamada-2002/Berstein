"""Replay all fixed local queries using only the donor-row projection.
No search or private checkpoint needed. This is local acceptance, not closure."""
from pathlib import Path
import hashlib,json,lzma,subprocess,os,sys,tempfile
here=Path(__file__).resolve().parent;base=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(exist_ok=False)
orig=lzma.decompress((base/'research/2026-12-24-hazel-ratio-support/chart.xz').read_bytes())
assert hashlib.sha256(orig).hexdigest()=='f66ff2f5ffba24b4d1e5d208df98a44e519ca34e6c9a35c86a1e47b745d1b590'
rows=lzma.decompress((here/'donor-projection.rows.xz').read_bytes()).splitlines()
n,w,d,t,q=map(int,orig.splitlines()[0].split());assert len(rows)==2*n*n*w and d==208
expected=json.loads((here/'receipts.json').read_text())
env=dict(os.environ,HAZEL_GEOMETRY_MASK=str(here/'geometry.mask'),WAVE_SHAPE_MASK=str(here/'shape.mask'))
subprocess.run(['g++','-O3','-std=c++17',str(here/'source/local-check-original.cpp'),'-o',str(out/'check')],check=True)
query=[tuple(map(int,x.split()))for x in (here/'queries.txt').read_text().splitlines()]
def make(f):
 c=orig.splitlines(keepends=True);c[0]=f'{n} {w} {d*f} {t} {q}\n'.encode()
 (out/'chart').write_bytes(b''.join(c))
 with (out/'rows').open('w')as g:
  for l in rows:g.write(' '.join(str(int(x)*f)for x in l.split())+'\n')
def run(key,query,depth):
 with (out/'in.txt').open('w')as g:g.write(''.join(f'{r} {h}\n' for r,h in query))
 with (out/'in.txt').open()as a,(out/'out.txt').open('w')as b:subprocess.run([str(out/'check'),str(out/'chart'),str(out/'rows'),'16',str(depth)],env=env,stdin=a,stdout=b,check=True)
 result=[tuple(map(int,l.split()[:3]))for l in (out/'out.txt').open()]
 assert [(r,h)for r,h,k in result]==query
 data=''.join(f'{r} {h} {k}\n'for r,h,k in result)
 actual=dict(queries=len(result),accepted=sum(k for r,h,k in result),failed=sum(1-k for r,h,k in result),sha256=hashlib.sha256(data.encode()).hexdigest())
 assert actual==expected[str(key)],(key,actual,expected[str(key)])
 (out/(str(key)+'.receipt')).write_text(data)
 print(key,actual,flush=True)
 return [(r,h)for r,h,k in result if k==0]
for f in (1,2,4,8,16):
 make(f)
 if f>1:query=[(r,2*h+k)for r,h in query for k in (0,1)]
 query=run(f,query,8)
query=run('16d10',query,10);query=run('16d12',query,12)
print('All query IDs and acceptance flags match the unreduced frozen-mask run.')
