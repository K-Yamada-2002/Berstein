from pathlib import Path
import re,json,sys
from hashlib import sha256
work=Path(sys.argv[1]);result={}
for name,root,forced in [('bud',(1593,2,3),(1669,30)),('petal',(1036,2,33),(979,30))]:
 variants={}
 for variant in ['baseline','selective','demand','demand-selective']:
  p=work/f'{name}.forced.{variant}'
  log=(p.with_name(p.name+'.log')).read_text()
  def values(pattern):
   m=re.search(pattern,log);assert m
   return list(map(int,m.groups()))
  r,a,consumers,prior=values(r'FORCED_DELETE (\d+) (\d+) live consumers (\d+) prior proved (\d+)')
  assert (r,a)==forced and prior>0 and consumers>0
  after,pending=values(r'AFTER_FORCE proved (\d+) pending (\d+)')
  attempts,success,saved,lost=values(r'INVALIDATION_REPAIR attempts (\d+) success (\d+) saved (\d+) lost (\d+)')
  atoms,pops,checks,removed,blocks,invalidations=values(r'CLOSED atoms (\d+) pops (\d+) checks (\d+) removed (\d+) blocks (\d+) invalidations (\d+)')
  assert values(r'ROOT RUN (\d+) (\d+) (\d+)')==list(root)
  data=p.with_name(p.name+'.rows').read_bytes();lines=data.decode().splitlines()
  def row(i):
   z=list(map(int,lines[i].split()));return list(zip(z[::2],z[1::2]))
  assert all(any(l<=k<h for l,h in row(root[0]))for k in range(root[1],root[2]))
  assert not any(l<=forced[1]<h for l,h in row(forced[0]))
  verified=json.loads(p.with_name(p.name+'.verify.json').read_text())
  assert verified['failures']==0 and verified['atoms']==atoms
  variants[variant]=dict(consumers=consumers,prior=prior,after=after,pending=pending,attempts=attempts,success=success,saved=saved,lost=lost,atoms=atoms,pops=pops,checks=checks,removed=removed,blocks=blocks,invalidations=invalidations,sha256=sha256(data).hexdigest(),verified=verified)
 result[name]=variants
print(json.dumps(result,indent=2))
