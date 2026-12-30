"""Extract only completed, exact whole-cell pass prefix from an ongoing shard."""
import sys,json,re
from pathlib import Path
name=sys.argv[1];root=Path('.')
raw=(root/(name+'.raw')).read_text()
log=(root/(name+'.log')).read_text().splitlines()
m=re.match(r'(.*?),"passes":\[',raw)
assert m,'initial raw receipt absent'
head=json.loads(m.group(1)+'}')
shards=[l.split() for l in log if re.match(r'^shard \d',l)]
assert len(shards)==1
a,b,nf,nc=map(int,shards[0][1:])
assert head['flags']==2512758 and head['histories']==5772
initial=[tuple(map(int,l.split()[2:])) for l in log if l.startswith('initial fail ')]
assert len(initial)==len(set(initial))==head['refused']+nc
pending=set(initial)
assert len({x[:2] for x in pending})==head['cells']
assert all(a<=x[0]<b for x in pending)
# Confirm all expected cut obligations and the initial alarm complement against
# exact full input. Keep only the target range in memory.
base=[0,13,28,43,57,71,85]
cuts=set()
for l in (root/'holes').read_text().splitlines():
 i,z,h,j,k,p,q=map(int,l.split())
 if a<=i<b: cuts.add((i,z,h,-1 if k==-1 else base[j]+k,-2))
flags=set()
with (root/'alarms').open() as f:
 next(f);n=int(next(f))
 for _ in range(n):next(f)
 count=int(next(f));seen=0
 for l in f:
  row=tuple(map(int,l.split()));seen+=1
  if a<=row[0]<b:flags.add(row)
assert seen==count==head['flags'] and len(flags)==nf and len(cuts)==nc
assert cuts<=pending<=cuts|flags
decoded=[];pos=m.end();dec=json.JSONDecoder()
while pos<len(raw):
 try:item,last=dec.raw_decode(raw,pos)
 except json.JSONDecodeError:break
 before=len(pending)
 removed=[]
 for i,z,*fs in item['verified']:
  actual={(i,z,*f) for f in fs}
  assert len(actual)==len(fs)
  assert actual=={f for f in pending if f[:2]==(i,z)}
  pending-=actual
  removed.extend(sorted(actual))
 assert item['remaining']==len({f[:2] for f in pending})
 decoded.append(dict(stage=item,removed=len(removed),remaining_flags=len(pending)))
 pos=last
 if raw[pos:pos+1]!=',':break
 pos+=1
assert len(decoded)<=7
report=dict(name=name,range=[a,b],flags=nf,cuts=nc,header=head,initial_pending=initial,complete_stages=decoded,resume_from=len(decoded),remaining_count=len(pending))
(root/(name+'-prefix.json')).write_text(json.dumps(report,indent=2)+'\n')
(root/(name+'-resume.txt')).write_text(''.join(' '.join(map(str,r))+'\n' for r in sorted(pending)))
print(name,len(decoded),len(pending))
