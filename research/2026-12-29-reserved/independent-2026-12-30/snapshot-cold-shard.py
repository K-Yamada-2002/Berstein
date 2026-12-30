"""Validate and extend an already certified ordinary shard prefix from cold execution."""
import sys,json,re
from pathlib import Path
from hashlib import sha256
oldpath=Path(sys.argv[1]);name=sys.argv[2];root=Path('.')
old=json.loads(oldpath.read_text())
pending={tuple(f) for f in old['initial_pending']}
for stage in old['complete_stages']:
 for i,z,*fs in stage['stage']['verified']:
  actual={(i,z,*v) for v in fs}
  assert actual=={v for v in pending if v[:2]==(i,z)}
  assert len(actual)==len(fs)
  pending-=actual
 assert len(pending)==stage['remaining_flags']
assert len(pending)==old['remaining_count']
raw=(root/(name+'.raw')).read_text()
log=(root/(name+'.log')).read_text().splitlines()
assert f"resume from {old['resume_from']} flags {len(pending)}" in log
a,b=old['range'];assert f"shard {a} {b} {old['flags']} {old['cuts']}" in log
initial=[tuple(map(int,l.split()[2:])) for l in log if l.startswith('initial fail ')]
assert set(initial)==pending and len(initial)==len(pending)
m=re.match(r'(.*?),"passes":\[',raw);assert m
head=json.loads(m.group(1)+'}')
assert head['flags']==2512758 and head['histories']==5772
pos=m.end();dec=json.JSONDecoder();complete=[]
while pos<len(raw):
 try:item,last=dec.raw_decode(raw,pos)
 except json.JSONDecodeError:break
 before=len(pending)
 for i,z,*fs in item['verified']:
  actual={(i,z,*v) for v in fs}
  assert actual=={v for v in pending if v[:2]==(i,z)}
  assert len(actual)==len(fs)
  pending-=actual
 assert item['remaining']==len({f[:2] for f in pending})
 complete.append(dict(stage=item,removed=before-len(pending),remaining_flags=len(pending)))
 pos=last
 if raw[pos:pos+1]!=',':break
 pos+=1
assert old['resume_from']+len(complete)<=7
out=old.copy();out['complete_stages']=old['complete_stages']+complete
out['resume_from']=len(out['complete_stages']);out['remaining_count']=len(pending)
out['cold_prefix_origin']=dict(previous_sha256=sha256(oldpath.read_bytes()).hexdigest(),cold_name=name,complete_new_stages=len(complete))
(root/(name+'-prefix.json')).write_text(json.dumps(out,indent=2)+'\n')
(root/(name+'-resume.txt')).write_text(''.join(' '.join(map(str,r))+'\n' for r in sorted(pending)))
print('updated prefix',out['resume_from'],'remaining flags',len(pending),'cells',len({f[:2] for f in pending}))
