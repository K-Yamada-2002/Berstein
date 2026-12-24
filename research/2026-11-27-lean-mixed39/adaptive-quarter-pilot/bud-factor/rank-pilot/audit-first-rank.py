"""Independent bitset audit: each original atom has exactly one first
rank, no overlaps, omissions or outside atoms; layer counts agree."""
from pathlib import Path
import json,sys,hashlib
raw,first,stats=map(Path,sys.argv[1:4])
mon={17,30,32,33,36,41}
def tracked(i):
 g=i//419//2;return g//42 in mon or g%42 in mon
def bits(v):
 v=list(map(int,v));assert len(v)%2==0
 m=0
 for a,b in zip(v[::2],v[1::2]):
  assert 0<=a<b<=208
  x=((1<<(b-a))-1)<<a
  assert not m&x
  m|=x
 return m
original={}
with raw.open()as f:
 for i,l in enumerate(f):
  if tracked(i):
   m=bits(l.split())
   if m:original[i]=m
assert len(original)==392184
assert sum(x.bit_count()for x in original.values())==71423449
seen={};counts=[0]*14;nr=0;old=(0,-1)
with first.open()as f:
 for l in f:
  s=l.split();rank,i=map(int,s[:2]);assert 1<=rank<=13 and (rank,i)>old
  old=(rank,i);b=bits(s[2:]);assert b and i in original and b&~original[i]==0
  assert b&seen.get(i,0)==0
  seen[i]=seen.get(i,0)|b;counts[rank]+=b.bit_count();nr+=1
assert seen==original
remaining=71423449
for l in json.loads(stats.read_text())['layers']:
 remaining-=counts[l['layer']]
 assert remaining==l['missing']
assert remaining==0
print(json.dumps(dict(rows=len(seen),atoms=sum(counts),records=nr,new_atoms_by_rank=counts[1:],sha256=hashlib.sha256(first.read_bytes()).hexdigest()),indent=2))
