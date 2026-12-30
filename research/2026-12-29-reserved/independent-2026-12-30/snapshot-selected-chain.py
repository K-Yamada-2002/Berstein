"""Bind a selective execution's completed passes plus fully emitted positive cells in its unfinished pass."""
from pathlib import Path
from hashlib import sha256
import json,re,sys
name,prefix=sys.argv[1:3];p=json.loads(Path(prefix).read_bytes());assert 'overlay_chain' not in p and 'overlay_stage' not in p
pending={tuple(f)for f in p['initial_pending']}
for st in p['complete_stages']:
 for i,z,*fs in st['stage']['verified']:
  got={(i,z,*f)for f in fs};assert got=={f for f in pending if f[:2]==(i,z)};pending-=got
 assert len(pending)==st['remaining_flags']
if 'partial_stage'in p:
 for i,z,*fs in p['partial_stage']['verified']:
  got={(i,z,*f)for f in fs};assert got=={f for f in pending if f[:2]==(i,z)};pending-=got
assert len(pending)==p['remaining_count']
S={tuple(map(int,l.split()))for l in Path('pending').read_text().splitlines()};c={f[:2]for f in pending-S};active={f for f in pending if f[:2]in c};omitted=pending-active;assert omitted<=S
raw=Path(name+'.raw').read_bytes();log=Path(name+'.log').read_bytes();rs=raw.decode('ascii');ls=log.decode('ascii').splitlines();start=p.get('resume_stage',p['resume_from'])
assert f'resume from {start} flags {len(active)}'in ls
assert f"shard {p['range'][0]} {p['range'][1]} {p['flags']} {p['cuts']}"in ls
initial=[tuple(map(int,l.split()[2:]))for l in ls if l.startswith('initial fail ')];assert set(initial)==active and len(initial)==len(active)
m=re.match(r'^(.*?),"passes":\[',rs);assert m;h=json.loads(m.group(1)+'}');assert h['flags']==2512758 and h['histories']==5772 and h['cells']==len(c)
pos=m.end();dec=json.JSONDecoder();stages=[];PARAMS=[[16,8,6,0],[16,12,6,0],[16,12,5,0],[16,12,5,1],[16,12,4,0],[32,14,4,1],[64,16,4,1]]
def discharge(cells):
 before=len(active)
 for i,z,*fs in cells:
  got={(i,z,*f)for f in fs};assert got and len(got)==len(fs) and got=={f for f in active if f[:2]==(i,z)}=={f for f in pending if f[:2]==(i,z)}
  active.difference_update(got);pending.difference_update(got)
 return before-len(active)
while pos<len(rs):
 try: ob,end=dec.raw_decode(rs,pos)
 except json.JSONDecodeError:break
 params=[ob[k]for k in ('resolution','depth','cutoff','local')];assert params==PARAMS[start+len(stages)]
 removed=discharge(ob['verified']);assert ob['remaining']==len({f[:2]for f in active});stages.append(dict(stage=ob,removed=removed,remaining_flags=len(active)))
 pos=end
 if pos<len(rs) and rs[pos]==',':pos+=1
 else:break
m=re.match(r'\{"resolution":(\d+),"depth":(\d+),"cutoff":(\d+),"local":([01]),"verified":\[',rs[pos:]);assert m
params=list(map(int,m.groups()));cur=start+len(stages);assert params==PARAMS[cur];pos+=m.end();offset=pos;positive=[]
while pos<len(rs):
 try: cell,end=dec.raw_decode(rs,pos)
 except json.JSONDecodeError:break
 positive.append(cell);pos=end
 if pos<len(rs) and rs[pos]==',':pos+=1
 else:break
removed=discharge(positive);rf=name+'-chain-raw.txt';lf=name+'-chain-log.txt';Path(rf).write_bytes(raw);Path(lf).write_bytes(log)
p['overlay_chain']=dict(raw_file=rf,raw_sha256=sha256(raw).hexdigest(),log_file=lf,log_sha256=sha256(log).hexdigest(),start=start,complete_stages=stages,partial_stage=dict(params=params,entries_offset=offset,verified=positive,removed=removed,remaining_flags=len(active)),remaining_flags=len(pending));p['remaining_count']=len(pending);p['resume_stage']=cur
Path(name+'-chain-prefix.json').write_text(json.dumps(p,indent=2)+'\n')
# New selection only if still includes all nonowner work; safe to skip owner-backed cells.
c={f[:2]for f in pending-S};a2={f for f in pending if f[:2]in c};assert pending-a2<=S
Path(name+'-chain-select.txt').write_text(''.join(' '.join(map(str,r))+'\n'for r in sorted(a2)))
print('complete selected stages',len(stages),'partial cells',len(positive),'partial items',removed,'stage',cur,'active',len(a2),'omitted',len(pending-a2),'active cells',len(c))
