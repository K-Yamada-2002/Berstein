"""Stream exact first bands from the independently replayed rank residuals."""
from pathlib import Path
import itertools,json
HERE=Path(__file__).resolve().parent
source=HERE.parent/'rank127/state'
M={15,17,18,20,21,22,23,24,25,26,27,28,29,30,32,33,36,39,40,41}
def tracked(i):
 g=i//419//2
 return g//42 in M or g%42 in M
def pairs(xs):
 v=list(map(int,xs)); assert len(v)%2==0
 r=list(zip(v[::2],v[1::2]))
 assert all(0<=a<b<=208 for a,b in r) and all(a[1]<b[0] for a,b in zip(r,r[1:]))
 return r
def count(r):return sum(b-a for a,b in r)
def diff(r,d):
 out=[];pos=0
 for a,b in r:
  while pos<len(d) and d[pos][0]<b:
   l,h=d[pos];assert a<=l<h<=b
   if a<l:out.append((a,l))
   a=h;pos+=1
  if a<b:out.append((a,b))
 assert pos==len(d)
 return out
def base():
 with (source/'rows').open() as f:
  for i,l in enumerate(f):
   if tracked(i):
    r=pairs(l.split())
    if r:yield i,r
 assert i+1==1478232
def ranked(path):
 if not path.exists():return
 last=-1
 with path.open() as f:
  for l in f:
   a=l.split();i=int(a[0]);assert i>last;last=i
   r=pairs(a[1:]);assert r
   yield i,r
fs=[(HERE/f'res-{k}.txt').open('w') for k in range(1,20)]
last=(0,-1)
for inp in ['lowres','bres']:
 with (source/inp).open() as f:
  for l in f:
   r,i,_=l.split(maxsplit=2);r,i=int(r),int(i)
   assert 1<=r<=19 and (r,i)>last;last=(r,i)
   fs[r-1].write(l.split(maxsplit=1)[1])
for f in fs:f.close()
result=[]
with (HERE/'first19.txt').open('w') as o:
 for level in range(1,20):
  old=base() if level==1 else ranked(HERE/f'res-{level-1}.txt')
  new=iter(ranked(HERE/f'res-{level}.txt'))
  row=next(new,None)
  gains=lines=remaining=count_before=before_rows=remaining_rows=0
  for i,r in old:
   before_rows+=1;count_before+=count(r)
   if row is not None:
    assert i<=row[0],"unexpected residual row"
   if row is not None and row[0]==i:
    d=row[1];remaining+=count(d);remaining_rows+=1
    row=next(new,None)
   else:d=[]
   g=diff(r,d)
   if g:
    o.write(f'{level} {i} '+' '.join(f'{a} {b}' for a,b in g)+'\n')
    gains+=count(g);lines+=1
  assert row is None and count_before-remaining==gains
  result.append(dict(level=level,first_atoms=gains,first_rows=lines,remaining_atoms=remaining,remaining_rows=remaining_rows))
  print(result[-1],flush=True)
  if level==1:assert count_before==194286030 and before_rows==1072640
assert not remaining and sum(x['first_atoms'] for x in result)==194286030
reference=json.load(open(HERE.parent/'rank127/branch/layers.json'))
if isinstance(reference,dict):reference=reference['layers']
assert len(reference)==19
for x,y in zip(result,reference):
 assert x['remaining_atoms']==y['missing'] and x['remaining_rows']==y['incomplete'],(x,y)
(HERE/'first19-summary.json').write_text(json.dumps(result,indent=2)+'\n')
