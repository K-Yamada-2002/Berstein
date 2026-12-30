"""Exact accepted subset of one selected batch interrupted (or a completed alternative probe)."""
from pathlib import Path
from hashlib import sha256
import json,sys,re
name,inputfile,start,dest=sys.argv[1:5];start=int(start);lastmesh=int(sys.argv[5])if len(sys.argv)>5 else 64
pending={tuple(map(int,l.split()))for l in Path(inputfile).read_text().splitlines()};assert pending
raw=Path(name+'.raw').read_bytes();log=Path(name+'.log').read_bytes();ls=log.decode('ascii').splitlines();rt=raw.decode('ascii');assert f'resume from {start} flags {len(pending)}'in ls
initial=[tuple(map(int,l.split()[2:]))for l in ls if l.startswith('initial fail ')];assert set(initial)==pending and len(initial)==len(pending)
m=re.match(r'^(.*?),"passes":\[',rt);assert m;h=json.loads(m.group(1)+'}');assert h['flags']==2512758 and h['histories']==5772 and h['cells']==len({f[:2]for f in pending})
PARAMS=[[16,8,6,0],[16,12,6,0],[16,12,5,0],[16,12,5,1],[16,12,4,0],[32,14,4,1],[lastmesh,16,4,1]]
def discharge(cells):
 before=len(pending)
 for i,z,*fs in cells:
  q={(i,z,*f)for f in fs};assert q and len(q)==len(fs) and q=={f for f in pending if f[:2]==(i,z)};pending.difference_update(q)
 return before-len(pending)
pos=m.end();dec=json.JSONDecoder();stages=[];full=False
while pos<len(rt):
 try: ob,end=dec.raw_decode(rt,pos)
 except json.JSONDecodeError:break
 idx=start+len(stages);assert [ob[k]for k in ('resolution','depth','cutoff','local')]==PARAMS[idx]
 rem=discharge(ob['verified']);assert ob['remaining']==len({f[:2]for f in pending});stages.append(dict(stage=ob,removed=rem,remaining_flags=len(pending)));pos=end
 if pos<len(rt) and rt[pos]==',':pos+=1
 else:
  full=True;break
partial=None;cur=start+len(stages)
if not full:
 m=re.match(r'\{"resolution":(\d+),"depth":(\d+),"cutoff":(\d+),"local":([01]),"verified":\[',rt[pos:]);assert m
 params=list(map(int,m.groups()));assert params==PARAMS[cur];pos+=m.end();offset=pos;cells=[]
 while pos<len(rt):
  try: c,end=dec.raw_decode(rt,pos)
  except json.JSONDecodeError:break
  cells.append(c);pos=end
  if pos<len(rt) and rt[pos]==',':pos+=1
  else:break
 removed=discharge(cells);partial=dict(params=params,entries_offset=offset,verified=cells,removed=removed,remaining_flags=len(pending))
else:
 assert Path(name+'.status').read_text().strip()=='0' and ls[-1]=='shard complete'
 assert set(tuple(map(int,l.split()[1:]))for l in ls if l.startswith('fail '))==pending
 cur=min(cur,6)
rf=name+'-batch-snapshot.raw';lf=name+'-batch-snapshot.log';Path(rf).write_bytes(raw);Path(lf).write_bytes(log)
record=dict(name=name,source_start=start,source_last_mesh=lastmesh,raw_file=rf,raw_sha256=sha256(raw).hexdigest(),log_file=lf,log_sha256=sha256(log).hexdigest(),complete_stages=stages,partial_stage=partial,full=full,remaining_flags=len(pending),resume_name=dest,resume_stage=cur,resume_last_mesh=64)
Path(name+'-batch-checkpoint.json').write_text(json.dumps(record,indent=2)+'\n');Path(dest+'-select.txt').write_text(''.join(' '.join(map(str,r))+'\n'for r in sorted(pending)))
print(name,'complete',len(stages),'partial positive',len(partial['verified'])if partial else 0,'remaining',len(pending),'cells',len({r[:2]for r in pending}),'resume',cur)
