"""Apply exact-local-check candidate removals to a frozen table. No claim
that proof failures are impossible points. The next table requires a full
closure check; do not use old safe-row inheritance after deletions."""
from pathlib import Path
import sys,json,hashlib
src,delta,dst=map(Path,sys.argv[1:]);remove={};total=0;tested=0
for l in delta.read_text().splitlines():
 r,n,*a=map(int,l.split());assert n==len(a)==len(set(a));tested+=1;total+=n
 if n:
  assert r not in remove;remove[r]=set(a)
changed=0;rows=0;oldatoms=newatoms=0
with src.open()as f,dst.open('w')as g:
 for r,l in enumerate(f):
  rows+=1;v=list(map(int,l.split()));old=sum(b-a for a,b in zip(v[::2],v[1::2]));oldatoms+=old
  if not remove.get(r):newatoms+=old;g.write(l);continue
  active=set(k for a,b in zip(v[::2],v[1::2])for k in range(a,b));assert remove[r]<=active;active-=remove[r];newatoms+=len(active);changed+=1
  rr=[];a=sorted(active);i=0
  while i<len(a):
   l0=a[i];h=l0+1;i+=1
   while i<len(a)and a[i]==h:h+=1;i+=1
   rr.extend([str(l0),str(h)])
  g.write(' '.join(rr)+'\n')
assert max(remove,default=0)<rows and oldatoms-newatoms==total
print(json.dumps({'rows':rows,'changed_rows':changed,'tested_rows':tested,'old_atoms':oldatoms,'new_atoms':newatoms,'removed':total,'sha256':hashlib.sha256(dst.read_bytes()).hexdigest()}))
