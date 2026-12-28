"""Select reproducible actual new/old merged caches for donor-only independent replay."""
import pathlib, random, struct, sys, json
P=pathlib.Path
src,delta,targets,out=sys.argv[1:]
out=P(out); out.mkdir(exist_ok=True)
ids=[];large=[]
for l in P(delta).open():
 r,n,*a=map(int,l.split());assert n==len(a)
 ids.append(r)
 if n>=100:large.append(r)
rng=random.Random(20261228)
chosen=set(rng.sample(ids,min(len(ids),5000)))|set(rng.sample(large,min(len(large),100)))
if 757117 in ids:chosen.add(757117)
count=0
with (out/'dep.0').open('wb') as g,P(src).open('rb') as f:
 while h:=f.read(8):
  assert len(h)==8
  r,n=struct.unpack('<ii',h);assert n>=0
  if r in chosen:
   a=f.read(20*n);assert len(a)==20*n;g.write(h+a);count+=1
  else:f.seek(20*n,1)
assert count==len(chosen)
with (out/'trim.rows').open('w') as g:
 for l in P(delta).open():
  if int(l.split(' ',1)[0]) in chosen:g.write(l)
print(json.dumps(dict(seed=20261228,rows=count,forced_large=min(len(large),100),root=757117 in chosen)))
