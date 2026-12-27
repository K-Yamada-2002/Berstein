"""Independently match every completed later-phase receipt against the
exact first-refused flags; no mathematical acceptance of unrun jobs."""
from pathlib import Path
import json,sys,hashlib
from collections import defaultdict,Counter
flagpath,ids,phase=map(Path,sys.argv[1:4])
data=[x.split()for x in flagpath.read_text().splitlines()[1:]]
jobs=sorted(data,key=lambda x:int(x[0]))
pending=defaultdict(list);prev=-1
for line in ids.read_text().splitlines():
 ix=int(line);assert prev<ix<len(jobs);prev=ix
 r,z,h,n,o,w=jobs[ix];r,z,h,n=map(int,(r,z,h,n))
 pending[(r,z)].append((h,n,'' if w=='-' else w[n:]))
initial=len(pending);rec=[]
for file in sorted(phase.glob('phase[1-6].json')):
 x=json.load(open(file));p=x['phase'];assert p==len(rec)+1
 cells=sorted(pending);assert x['input_cells']==len(cells)
 accepted={}
 for r,z,*jobs0 in x['verified']:
  key=(r,z);assert key in pending and key not in accepted
  assert Counter(map(tuple,jobs0))==Counter(pending[key]);accepted[key]=jobs0
 seen=set();okset=set();stats=[0]*7
 for shard in sorted(phase.glob(f'phase{p}.part*.txt')):
  a=shard.read_text().splitlines();assert a[-1].startswith('END ')
  n,ok,*rest=map(int,a[-1].split()[1:]);assert len(a)-1==n
  got=0
  for l in a[:-1]:
   k,r,z,good=map(int,l.split());assert 0<=k<len(cells) and cells[k]==(r,z) and k not in seen and good in (0,1);seen.add(k);got+=good
   if good:okset.add((r,z))
  assert ok==got
  for j,c in enumerate([n,ok]+rest):stats[j]+=c
 assert len(seen)==len(cells) and okset==set(accepted) and stats[0]==len(cells) and stats[1]==len(accepted)
 for key in accepted:del pending[key]
 assert len(pending)==x['remaining']
 rec.append(dict(phase=p,input_cells=len(cells),accepted=len(accepted),remaining=len(pending),receipt_sha=hashlib.sha256(file.read_bytes()).hexdigest()))
# A partial shard is not accepted as a complete phase. Count only valid
# identity-bound complete lines for restart, never its missing tail.
partials=[]
p=len(rec)+1
cells=sorted(pending)
for file in sorted(phase.glob(f'phase{p}.part*.txt.tmp'))+sorted(phase.glob(f'phase{p}.part*.txt')):
 lines=file.read_text().splitlines()
 n=ok=0
 for l in lines:
  if l.startswith('END '):break
  try:k,r,z,good=map(int,l.split())
  except ValueError:break
  if not(0<=k<len(cells) and cells[k]==(r,z) and good in (0,1)):break
  n+=1;ok+=good
 partials.append(dict(file=file.name,complete_records=n,accepted_local_records=ok))
print(json.dumps(dict(initial_cells=initial,completed_phases=rec,unresolved_after_complete_phases=len(pending),partial_next_phase=partials,scope='exact partition and duty identity; partial shard output not a complete phase'),indent=2))
