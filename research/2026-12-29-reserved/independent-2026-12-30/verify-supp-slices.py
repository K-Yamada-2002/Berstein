"""Verify staged slices of a frozen active list; no partial job is accepted."""
from hashlib import sha256
from pathlib import Path
import sys,json
root=Path('.')
stage=int(sys.argv[1]);path=Path(sys.argv[2]);names=sys.argv[3:]
active=[tuple(map(int,l.split())) for l in path.read_text().splitlines()]
assert len(active)==len(set(active))
ranges=[]
all_defers=[]
for name in names:
 assert (root/(name+'.status')).read_text().strip()=='0'
 data=json.loads((root/(name+'.raw')).read_text())
 log=(root/(name+'.log')).read_text().splitlines()
 m=log[-1].split()
 assert m[:2]==['slice','complete'] and m[2]==str(stage) and m[5]=='active' and int(m[6])==len(active)
 a,b=map(int,m[3:5]); assert 0<=a<b<=len(active)
 ((round_),)=data['rounds']
 assert data['jobs']==len(active) and round_['tested']==b-a
 found=[tuple(map(int,l.split()[1:5])) for l in log if l.startswith('defer ')]
 assert all(p==stage and c>=0 for p,i,v,c in found)
 unresolved=[(i,v) for p,i,v,c in found];key=set(unresolved)
 assert len(key)==len(unresolved)==data['remaining']==round_['remaining']
 assert unresolved==[x for x in active[a:b] if x in key]
 ranges.append((a,b,name)); all_defers+=found
ranges.sort()
assert ranges[0][0]==0 and ranges[-1][1]==len(active)
assert all(x[1]==y[0] for x,y in zip(ranges,ranges[1:]))
order={x:i for i,x in enumerate(active)}
all_defers.sort(key=lambda r:order[r[1:3]])
result=''.join(f'{i} {v}\n' for p,i,v,c in all_defers)
trace=''.join('defer %d %d %d %d\n'%r for r in all_defers)
(root/f'active-{stage+1}.txt').write_text(result)
(root/f'slice-trace-{stage}.txt').write_text(trace)
print(json.dumps(dict(stage=stage,active=len(active),remaining=len(all_defers),ranges=ranges,trace_sha256=sha256(trace.encode()).hexdigest()),indent=2))
