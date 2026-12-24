import sys,json,subprocess,lzma,hashlib,os
from pathlib import Path
here=Path(__file__).resolve().parent;repo=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(exist_ok=False)
p=repo/'research/2026-12-24-hazel-ratio-support'
t=lzma.decompress((p/'chart.xz').read_bytes()).splitlines(keepends=True);h=list(map(int,t[0].split()));assert h[2]==208;h[2]*=16;t[0]=(' '.join(map(str,h))+'\n').encode();(out/'P-chart').write_bytes(b''.join(t))
(out/'P-rows').write_bytes(lzma.decompress((here/'donor-projection.rows.xz').read_bytes()))
exe=out/'probe'
subprocess.run(['g++','-O3','-std=c++17',str(repo/'research/2026-12-24-height-local/source/local-check-original.cpp'),'-o',str(exe)],check=True)
receipts=json.load(open(here/'receipts.json'));flags={}
def check(label,chart,rows,shape,geom,target):
 e=dict(os.environ,HAZEL_GEOMETRY_MASK=str(geom),WAVE_SHAPE_MASK=str(shape))
 with target.open()as f,(out/'probe.log').open('w')as g:
  subprocess.run([str(exe),str(chart),str(rows),'16','8'],env=e,stdin=f,stdout=g,check=True)
 q=[tuple(map(int,l.split()[:3]))for l in (out/'probe.log').open()]
 a=dict(rows=len(q),accepted=sum(z[2]for z in q),sha256=hashlib.sha256(''.join('%d %d %d\n'%z for z in q).encode()).hexdigest())
 assert a==receipts[label],(label,a,receipts[label])
 assert [(r,h)for r,h,k in q]==[tuple(map(int,l.split()))for l in target.open()]
 flags[label]=[z[2]for z in q];print(label,a,flush=True)
check('P',out/'P-chart',out/'P-rows',p/'shape.mask',p/'geometry.mask',here/'targets.txt')
for name,N in [('X',57),('Y',58)]:
 import shutil
 d=out/(name+'-static');d.mkdir()
 for f in (here/name).iterdir():
  if f.name=='chart.xz':(d/'chart').write_bytes(lzma.decompress(f.read_bytes()))
  else:shutil.copyfile(f,d/f.name)
 b=out/name
 subprocess.run(['python3','-B',str(here/'source/transport_rows_any.py'),str(d),str(out/'P-chart'),str(out/'P-rows'),str(b)],check=True)
 target=out/(name+'.targets')
 with (here/'targets.txt').open()as f,target.open('w')as g:
  subprocess.run(['python3','-B',str(here/'source/remap_text_any.py'),'--old-n','53','--new-n',str(N),'--root'],stdin=f,stdout=g,check=True)
 check(name+'-new',b/'chart',b/'rows',b/'shape.mask',b/'geometry.mask',target)
 with (b/'rows').open()as f,(b/'old-only').open('w')as g:
  for i in range(N):
   for j in range(N):
    for _ in range(838):
     l=next(f);g.write(l if i<53 and j<53 else '\n')
  assert not f.read()
 check(name+'-old',b/'chart',b/'old-only',b/'shape.mask',b/'geometry.mask',target)
 # Keep logs, not the reproducible large rows.
 (b/'rows').unlink();(b/'old-only').unlink()
assert all(a<=b and a<=c and b<=d and c<=d for a,b,c,d in zip(flags['X-old'],flags['Y-old'],flags['X-new'],flags['Y-new']))
print('Matched exact local acceptance, old-only and with-new pass-set inclusions.')
