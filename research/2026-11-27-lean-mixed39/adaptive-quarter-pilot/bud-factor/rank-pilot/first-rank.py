"""Emit each newly earned ranked band exactly once, from full residuals.
The output is candidate certificate data; mathematical acceptance still
requires the independent Lean rank-aware checker for each band."""
from pathlib import Path
import sys,json,itertools
rows,residual,out,stats=map(Path,sys.argv[1:5])
mon={17,30,32,33,36,41}
def tracked(i):
 g=i//419//2
 return g//42 in mon or g%42 in mon
def pairs(xs):
 v=list(map(int,xs));assert len(v)%2==0
 r=list(zip(v[::2],v[1::2]))
 assert all(0<=a<b<=208 for a,b in r)and all(a[1]<b[0]for a,b in zip(r,r[1:]))
 return r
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
def n(r):return sum(b-a for a,b in r)
previous={}
with rows.open()as f:
 for i,l in enumerate(f):
  if tracked(i):
   r=pairs(l.split())
   if r:previous[i]=r
assert i+1==1478232 and len(previous)==392184
count=sum(map(n,previous.values()));assert count==71423449
result=[];cur={}
# Archived residual contains one sorted sequence of incomplete rows per layer.
def emit(layer):
 global previous,cur
 assert set(cur)<=set(previous)
 new=0;lines=0
 for i,r in sorted(previous.items()):
  gained=diff(r,cur.get(i,[]));new+=n(gained)
  if gained:
   output.write(f'{layer} {i} '+' '.join(f'{a} {b}'for a,b in gained)+'\n')
   lines+=1
 before=sum(map(n,previous.values()));after=sum(map(n,cur.values()))
 assert before-after==new
 result.append(dict(layer=layer,new_atoms=new,rows_with_new_bands=lines,remaining_atoms=after,remaining_rows=len(cur)))
 previous=cur;cur={}
with residual.open()as f,out.open('w')as output:
 layer=1
 for l in f:
  a=l.split();p,i=map(int,a[:2])
  while layer<p:
   emit(layer);layer+=1
  assert p==layer and i not in cur
  cur[i]=pairs(a[2:])
 while layer<=13:
  emit(layer);layer+=1
assert not previous and sum(x['new_atoms']for x in result)==71423449
reference=json.loads(stats.read_text())['layers']
assert all(x['remaining_atoms']==y['missing']and x['remaining_rows']==y['incomplete']for x,y in zip(result,reference))
print(json.dumps(result,indent=2))
