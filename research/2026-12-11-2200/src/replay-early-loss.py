"""Replay each declared failed row in journal order with unmodified stock."""
from pathlib import Path
import json,sys,subprocess as sp,re,mmap
from itertools import groupby
p=Path(sys.argv[1]); stock=str(Path(sys.argv[2]).resolve()); d=p/'candidate.dat'
_,n,e,lo,hi,t,*_=d.open().readline().split();n,lo,hi,t=map(int,(n,lo,hi,t));B=hi-lo+1
N=n*n*B*t; M=re.compile(r'uncovered adopted row\(s\): geometry=(\d+) bin=(-?\d+) types=([\d,]+) vertices=\d+')
pmod=p/'scratch-expanded-mask'; pp=p/'scratch-parent-mask'
pmod.write_bytes((p/'projected.bin').read_bytes()); pp.touch()
with pmod.open('r+b') as f, pp.open('r+b') as g:
 g.truncate(N)
 with mmap.mmap(f.fileno(),0) as a, mmap.mmap(g.fileno(),0) as q:
  failures=[]
  for l in (p/'scope.stderr').read_text().splitlines():
   m=M.fullmatch(l)
   if m is None:
    assert l.startswith('root-eliminated '),l
    root=int(l.split()[1]);assert root in failures
    assert (p/'start.demand').open('rb').read()[root]==1
    continue
   geom,k,u=m.groups();geom,k=int(geom),int(k)
   A=[(geom*B+k-lo)*t+int(i) for i in u.strip(',').split(',')]
   assert all(a[i]==1 and q[i]==0 for i in A)
   for i in A:q[i]=1
   z=sp.run([stock,str(d),str(pmod),str(geom),str(geom+1),str(pp)],capture_output=True,text=True)
   assert z.returncode==1,(z.stdout,z.stderr)
   j=json.loads(z.stdout.splitlines()[-1]);assert j['adopted_rows']==len(A) and j['failed_cells']==1
   h=M.fullmatch(z.stderr.strip());assert h and h.group(1,2,3)==(str(geom),str(k),u),(z.stderr,l)
   for i in A:a[i]=0;q[i]=0
   failures.extend(A)
pmod.unlink();pp.unlink()
print(json.dumps({'recorded_losses':len(failures),'ordinals':failures,'root':root,
'verified_under_stock_at_replay_removal_order':True}))
