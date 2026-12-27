"""Check every candidate flag's exact residual membership and positive rank.
Read lowres and bres with pinned hashes; no candidate generator imported."""
import json,sys
from hashlib import sha256
from pathlib import Path
from collections import Counter,defaultdict
plan,flags,low,bres,rows,layers=map(Path,sys.argv[1:])
meta=json.loads(plan.read_text());stats=json.loads(layers.read_text())
assert sha256(flags.read_bytes()).hexdigest()==meta['flag_sha']
assert sha256(low.read_bytes()).hexdigest()==meta['early']
assert sha256(bres.read_bytes()).hexdigest()==meta['source']
assert sha256(rows.read_bytes()).hexdigest()=='97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0'
W,D,N=419,208,42
lines=flags.open();header=list(map(int,next(lines).split()))
assert header==[stats['active'].get(str(i),0)for i in range(N)]
wanted=defaultdict(set);allflags=set();rows_needed=defaultdict(set)
counts=Counter();prefix=set();extra=0
for line in lines:
 r,z,side,s,origin,w=line.split();r,z,side,s,origin=map(int,(r,z,side,s,origin))
 f=(r,z,side,s,origin,w);assert f not in allflags;allflags.add(f)
 assert 0<=r<2*N*N*W and 0<=z<D and side in (0,1) and 0<=s<=6 and r!=62405
 rows_needed[r].add(z)
 if w=='-':extra+=1;assert s==0 and side==origin==0
 else:
  p=len(w)-s;assert p>=4 and p<19
  wanted[p,r].add(z);counts[(p,origin,w,s)]+=1
  if s:prefix.add((origin,w[:s]))
assert len(allflags)==meta['flags'] and extra==65 and len(prefix)==16
for r,line in enumerate(rows.open()):
 if r in rows_needed:
  runs=list(map(int,line.split()));assert all(any(a<=z<b for a,b in zip(runs[::2],runs[1::2]))for z in rows_needed[r])
assert r+1==2*N*N*W
unverified=set(wanted);premises=Counter();last=(-1,-1)
for pth in (low,bres):
 for line in pth.open():
  p,r,*band=map(int,line.split());assert last<(p,r);last=p,r
  key=(p,r)
  if key in wanted:
   assert all(any(a<=z<b for a,b in zip(band[::2],band[1::2])) for z in wanted[key])
   unverified.remove(key);premises[p]+=len(wanted[key])
assert not unverified
out=dict(flags=len(allflags),extra=extra,prefixes=len(prefix),min_remaining=min(p for p,_,_,_ in counts),rank_pass_distinct_atoms=dict(premises),flag_counts=[[p,origin,w,s,n]for (p,origin,w,s),n in sorted(counts.items())],status='all marked rows adopted; all nondeletion residual atoms unearned through required rank; rank strictly larger than remaining length')
print(json.dumps(out,indent=2))
