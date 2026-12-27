"""Independently join failed first-pass flag identities with the six
numerical repair phases and old Lean job lists. This is an accounting
check, not a proof of the inverse-parent covers."""
from pathlib import Path
from hashlib import sha256
from collections import Counter,defaultdict
import json
root=Path(__file__).resolve().parent.parent
f=root/'rank127/run/full-flags.txt';rec=root/'rank127/run/local-first-receipt.json';later=root/'rank127/run/local-recomputed-raw.json'
with f.open() as h:
 mask=next(h)
 fs=[]
 for line in h:
  i,z,b,s,o,w=line.split();i,z,b,s,o=map(int,(i,z,b,s,o));fs.append((i,z,b,s,o,''if w=='-'else w))
fs=sorted(fs,key=lambda q:q[0]);assert len(fs)==106158
j=json.load(rec.open());l=json.load(later.open());assert j['flags']==len(fs)==l['flags']
failed=j['failed'];assert failed==sorted(set(failed))and len(failed)==4807
p=defaultdict(list)
for k in failed:
 i,z,b,s,o,w=fs[k];p[i,z].append((b,s,w[s:]))
assert len(p)==4577
stats=[];all_verified=[]
for n,x in enumerate(l['passes'],1):
 v=x['verified'];seen=set();flag_count=0;roots={}
 for i,z,*ds in v:
  k=i,z;assert k in p and k not in seen
  seen.add(k);actual=Counter(tuple(a)for a in ds)
  assert actual==Counter(p[k]),(n,k,actual,p[k])
  flag_count+=len(ds);roots[k]=Counter((b,w)for b,s,w in p[k])
  del p[k]
 assert len(p)==x['remaining']
 # Match every actual Lean requested root in prior phase1-3 to the
 # exact numerical duties, preserving duplicate multiplicities.
 if n<=3:
  path=root/f'restored/data19/protect-phase{n}-jobs.txt'
  checked={}
  for line in path.open():
   a=line.split();i,z,d=map(int,a[:3]);assert len(a)==3+2*d
   k=i,z;assert k not in checked
   checked[k]=Counter((int(a[3+2*j]),a[4+2*j])for j in range(d))
  assert checked==roots,(n,len(checked),len(roots))
  lean_roots=len(checked)
 else:lean_roots=None
 stats.append(dict(phase=n,roots=len(v),flags=flag_count,remaining=x['remaining'],local_tests=x['local_tests'],local_success=x['local_success'],previous_whole_atom_lean_jobs=lean_roots))
 all_verified.append((n,sorted(seen),len(p)))
assert not p and sum(x['flags']for x in stats)==4807
for n in (3,4,5):
 with (root/f'work19/skip{n}.txt').open('w')as g:
  print(n,file=g)
  for i,keys,remaining in all_verified[:n]:
   print(i,len(keys),remaining,file=g)
   for a,b in keys:print(a,b,file=g)
out=dict(status='pass exact identity and duty multiset; no covering assertion',initial_failed_flags=4807,initial_cells=4577,phases=stats,remaining=0,pins={p.name:sha256(p.read_bytes()).hexdigest()for p in [f,rec,later]})
(root/'work19/phase-census.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
