from pathlib import Path
import struct,json
p=Path('nightwork/atomcache-small');data=(p/'dep.0').read_bytes();records={};o=0
while o<len(data):
 r,n=struct.unpack_from('<ii',data,o);o+=8;v=[]
 for _ in range(n):
  x,a,b,l,h=struct.unpack_from('<iiiii',data,o);o+=20
  assert 0<=a<b<=208 and 0<=l<h<=208;v.append((x,a,b,l,h))
 assert r not in records;records[r]=v
assert o==len(data)
wanted=set(records)|{x for v in records.values()for x,*_ in v}
def read(file):
 d={}
 for i,line in enumerate(Path(file).open()):
  if i not in wanted:continue
  v=list(map(int,line.split()));d[i]=set(k for a,b in zip(v[::2],v[1::2])for k in range(a,b))
 assert set(d)==wanted
 return d
old=read('aux13/aux/rows.round2');new=read('nightwork/rows.round3')
delta={}
for line in (p/'trim.rows').read_text().splitlines():
 r,n,*v=map(int,line.split());assert n==len(set(v));delta[r]=set(v)
out=Path('nightwork/atomcache-selective');out.mkdir(exist_ok=True)
rows=old_atoms=badrows=whole_bad=selective_bad=0
dist=[]
with (out/'dep.0').open('wb')as f,(out/'trim.rows').open('w')as g:
 for r,dep in sorted(records.items()):
  assert old[r]-delta.get(r,set())==new[r]
  invalid=set();covered=set();
  for x,a,b,l,h in dep:
   assert set(range(a,b))<=old[x]
   covered.update(range(l,h))
   if not set(range(a,b))<=new[x]:invalid.update(range(l,h))
  assert new[r]<=covered
  invalid&=new[r];live=new[r]-invalid;rows+=1;old_atoms+=len(new[r])
  if invalid:badrows+=1;whole_bad+=len(new[r]);selective_bad+=len(invalid)
  dist.append({'row':r,'atoms':len(new[r]),'invalid':len(invalid),'retained':len(live)})
  keys={}
  for x,a,b,l,h in dep:
   if not live.intersection(range(l,h)):continue
   assert set(range(a,b))<=new[x]
   keys.setdefault(x,set()).update(range(a,b))
  spans=[]
  for x,zs in sorted(keys.items()):
   zz=sorted(zs);a=b=zz[0]
   for z in zz[1:]:
    if z==b+1:b=z
    else:spans.append((x,a,b+1));a=b=z
   spans.append((x,a,b+1))
  f.write(struct.pack('<ii',r,len(spans)))
  for v in spans:f.write(struct.pack('<iii',*v))
  if invalid:g.write(f'{r} {len(invalid)} '+' '.join(map(str,sorted(invalid)))+'\n')
res={'rows':rows,'retained_atoms_after_round3':old_atoms,'rows_invalidated_whole':badrows,'atoms_recheck_whole':whole_bad,'atoms_recheck_selective':selective_bad,'atoms_spared':whole_bad-selective_bad,'detail':dist}
(out/'summary.json').write_text(json.dumps(res,indent=2)+'\n');print({k:v for k,v in res.items()if k!='detail'})
