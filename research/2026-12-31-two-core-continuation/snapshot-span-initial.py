"""Freeze only complete rows of an interrupted bundle initial scan, with
explicit exact positive union and failure records covering the entire prefix.
"""
from collections import defaultdict
from pathlib import Path
from hashlib import sha256
import json,sys
name,a,b,dest=sys.argv[1:5];a,b=int(a),int(b)
f=open('pair-live.plan');[next(f)for _ in range(5)];F=[tuple(map(int,l.split()))for l in f];assert len(F)==len(set(F))==1167207
S={r for r in F if a<=r[0]<b};log=Path(name+'.log').read_bytes();ls=log.decode('ascii').splitlines();assert not any(l.startswith('initial complete ')for l in ls)
fail=[tuple(map(int,l.split()[2:]))for l in ls if l.startswith('initial fail ')];accept=[tuple(map(int,l.split()[2:]))for l in ls if l.startswith('bundle accept ')]
cut=max([r[0]for r in fail]+[r[0]for r in accept]);assert a<cut<b
P={v for v in S if v[0]<cut};Q={v for v in fail if v[0]<cut};assert len(Q)==sum(r[0]<cut for r in fail) and Q<=P
by=defaultdict(set)
for i,z,h,k,j in P:by[i,h,k,j].add(z)
done=set()
for i,h,k,j,l,r in accept:
 if i>=cut:continue
 A={(i,z,h,k,j)for z in by[i,h,k,j]if l<=z<r};assert A and min(v[1]for v in A)==l and max(v[1]for v in A)==r-1 and done.isdisjoint(A);done.update(A)
assert done.isdisjoint(Q)and done|Q==P
Path(dest+'.log').write_bytes(log);Path(dest+'-pending.txt').write_text(''.join(' '.join(map(str,v))+'\n'for v in sorted(Q)));d={'run':name,'original_range':[a,b],'complete_prefix':[a,cut],'selected':len(P),'initial_fail':len(Q),'accepted':len(done),'remaining_range':[cut,b],'remaining_selected':len(S)-len(P),'log_sha256':sha256(log).hexdigest()};Path(dest+'.json').write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d,indent=2))
