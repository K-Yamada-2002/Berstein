"""Bind positive cells emitted during an already-selective pass, then partition the rest into whole-cell batches."""
from pathlib import Path
from hashlib import sha256
import json,re,sys
name,prefix=sys.argv[1:3];parts=int(sys.argv[3]);p=json.loads(Path(prefix).read_bytes())
assert 'overlay_stage' not in p
pending={tuple(x)for x in p['initial_pending']}
for st in p['complete_stages']:
 for i,z,*fs in st['stage']['verified']:
  actual={(i,z,*f)for f in fs};assert actual=={f for f in pending if f[:2]==(i,z)};pending-=actual
 assert len(pending)==st['remaining_flags']
if 'partial_stage'in p:
 for i,z,*fs in p['partial_stage']['verified']:
  actual={(i,z,*f)for f in fs};assert actual=={f for f in pending if f[:2]==(i,z)};pending-=actual
assert len(pending)==p['remaining_count']
owner={tuple(map(int,l.split()))for l in Path('pending').read_text().splitlines()};cells={f[:2]for f in pending-owner};active={f for f in pending if f[:2]in cells};omitted=pending-active;assert omitted<=owner
log=Path(name+'.log').read_bytes();raw=Path(name+'.raw').read_bytes();ls=log.decode('ascii').splitlines();rs=raw.decode('ascii');
assert f"resume from {p['resume_from']} flags {len(active)}" in ls
assert f"shard {p['range'][0]} {p['range'][1]} {p['flags']} {p['cuts']}" in ls
initial=[tuple(map(int,l.split()[2:]))for l in ls if l.startswith('initial fail ')];assert set(initial)==active and len(initial)==len(active)
m=re.match(r'^(.*?),"passes":\[',rs);assert m;h=json.loads(m.group(1)+'}');assert h['flags']==2512758 and h['histories']==5772 and h['cells']==len(cells)
pos=m.end();m=re.match(r'\{"resolution":(\d+),"depth":(\d+),"cutoff":(\d+),"local":([01]),"verified":\[',rs[pos:]);assert m
params=list(map(int,m.groups()));stage=p['resume_from'];assert params==[[16,8,6,0],[16,12,6,0],[16,12,5,0],[16,12,5,1],[16,12,4,0],[32,14,4,1],[64,16,4,1]][stage]
pos+=m.end();offset=pos;dec=json.JSONDecoder();positive=[];before=len(pending)
while pos<len(rs):
 try:cell,last=dec.raw_decode(rs,pos)
 except json.JSONDecodeError:break
 i,z,*fs=cell;got={(i,z,*f)for f in fs};assert got and got=={f for f in pending if f[:2]==(i,z)} and got<=active;pending-=got;active-=got;positive.append(cell);pos=last
 if pos<len(rs) and rs[pos]==',':pos+=1
 else:break
rawfile=name+'-overlay-raw.txt';logfile=name+'-overlay-log.txt';Path(rawfile).write_bytes(raw);Path(logfile).write_bytes(log)
p['overlay_stage']=dict(params=params,raw_file=rawfile,raw_sha256=sha256(raw).hexdigest(),log_file=logfile,log_sha256=sha256(log).hexdigest(),entries_offset=offset,verified=positive,discharged=before-len(pending),remaining_flags=len(pending));p['remaining_count']=len(pending)
# Round-robin complete cells equalizes clustered slow cases (no split within a cell).
groups=[set()for _ in range(parts)];cm={k:[]for k in sorted({r[:2]for r in active})}
for r in sorted(active):cm[r[:2]].append(r)
for i,(k,v)in enumerate(cm.items()):groups[i%parts].update(v)
assert set.union(*groups)==active and sum(map(len,groups))==len(active)
p['batch_names']=[f'{name}b{i}'for i in range(parts)]
Path(name+'-batch-prefix.json').write_text(json.dumps(p,indent=2)+'\n')
for n,g in zip(p['batch_names'],groups):Path(n+'-select.txt').write_text(''.join(' '.join(map(str,r))+'\n'for r in sorted(g)))
print('positive',len(positive),'discharged',before-len(pending),'omitted',len(omitted),'groups',[(n,len(g),len({r[:2]for r in g}))for n,g in zip(p['batch_names'],groups)])
