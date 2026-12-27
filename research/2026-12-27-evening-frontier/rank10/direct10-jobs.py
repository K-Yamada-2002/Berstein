import random
from pathlib import Path
from collections import defaultdict
import json
p=Path('rank10');random.seed(20261227);flags=defaultdict(list)
with (p/'length10.flags.txt').open() as f:
 mask=list(map(int,next(f).split()))
 for line in f:
  i,z,h,n,o,w=line.split();flags[int(i)].append((int(z),w))
N=42;W=419;D=208
marked=sorted(flags);chosen=set(random.sample(marked, min(600,len(marked))))
unmarked=set(random.sample(range(N*N*2*W),1400))-set(marked)
chosen|=unmarked
rows={}
with (p/'state/rows').open() as f:
 for i,line in enumerate(f):
  if i not in chosen:continue
  v=list(map(int,line.split()))
  if not v:continue
  x=[0]*D
  for a,b in zip(v[::2],v[1::2]):x[a:b]=[1]*(b-a)
  rows[i]=x
for file in ('lowres','bres'):
 with (p/'state'/file).open() as f:
  for line in f:
   q,i,*v=map(int,line.split())
   if i not in rows:continue
   for a,b in zip(v[::2],v[1::2]):
    assert all(x==q for x in rows[i][a:b])
    rows[i][a:b]=[q+1]*(b-a)
job=[]
for i,x in sorted(rows.items()):
 g=i//W;a,b=g//2//N,g//2%N
 for z,w in flags.get(i,[]):
  if w=='-':x[z]=0
 ranks=sorted(set(x)-{0}) if mask[a] or mask[b] else ([20] if any(x) else [])
 for rank in ranks:job.append((i,rank,i in flags))
Path('nightwork/direct10.jobs').write_text(''.join(f'{i} {j}\n' for i,j,k in job))
Path('nightwork/direct10-census.json').write_text(json.dumps({'marked_rows':len(marked),'sample':len(rows),'jobs':len(job),'marked_jobs':sum(k for i,j,k in job),'unmarked_jobs':sum(not k for i,j,k in job),'seed':20261227},indent=2)+'\n')
print(Path('nightwork/direct10-census.json').read_text())
