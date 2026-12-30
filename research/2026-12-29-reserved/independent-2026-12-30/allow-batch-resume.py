from pathlib import Path
p=Path('verify-batched-shards.py');s=p.read_text();a='def audit_batch(name,old,a,b,nf,nc,pending):\n stage_log=[]'
b="""def batch_checkpoint(name,cp,start,last,a,b,nf,nc,pending):
 import re
 require(cp['name']==name and cp['source_start']==start and cp['source_last_mesh']==last,name+' resumed source')
 pp=(root/cp['raw_file']).read_bytes();ll=(root/cp['log_file']).read_bytes()
 require(sha256(pp).hexdigest()==cp['raw_sha256'] and sha256(ll).hexdigest()==cp['log_sha256'],name+' batch checkpoint pins')
 ls=ll.decode('ascii').splitlines();rt=pp.decode('ascii')
 require(f\"resume from {start} flags {len(pending)}\" in ls,name+' batch checkpoint input count')
 require(lines(ls,'shard ')==[(a,b,nf,nc)],name+' batch checkpoint census')
 initial=lines(ls,'initial fail ');require(set(initial)==pending and len(initial)==len(pending),name+' batch checkpoint input set')
 m=re.match(r'^(.*?),\"passes\":\\[',rt);require(bool(m),name+' batch checkpoint header');h=json.loads(m.group(1)+'}')
 require(h['flags']==len(flags) and h['histories']==len(cuts) and h['cells']==len({f[:2]for f in pending}),name+' batch checkpoint full records')
 pos=m.end();dec=json.JSONDecoder();complete=[]
 while pos<len(rt):
  try: item,end=dec.raw_decode(rt,pos)
  except json.JSONDecodeError:break
  complete.append(item);pos=end
  if pos<len(rt) and rt[pos]==',':pos+=1
  else:break
 require(complete==[st['stage']for st in cp['complete_stages']],name+' batch checkpoint complete passes')
 reports=[]
 for idx,st in enumerate(cp['complete_stages'],start):
  result=stage_step(st['stage'],pending,idx,name+' checkpoint pass',(32,16,4,1)if idx==6 and last==32 else None)
  require(result[1]==st['removed'] and result[2]==st['remaining_flags'],name+' checkpoint completed handoff');reports.append(result)
 cur=start+len(complete)
 if cp['partial_stage'] is not None:
  require(not cp['full'],name+' incomplete checkpoint');part=cp['partial_stage'];m=re.match(r'\\{\"resolution\":(\\d+),\"depth\":(\\d+),\"cutoff\":(\\d+),\"local\":([01]),\"verified\":\\[',rt[pos:]);require(bool(m),name+' batch partial header')
  params=(32,16,4,1)if cur==6 and last==32 else PARAMS[cur];require(tuple(map(int,m.groups()))==params==tuple(part['params']),name+' batch partial params');pos+=m.end();require(pos==part['entries_offset'],name+' batch partial offset')
  cells=[]
  while pos<len(rt):
   try: cell,end=dec.raw_decode(rt,pos)
   except json.JSONDecodeError:break
   cells.append(cell);pos=end
   if pos<len(rt) and rt[pos]==',':pos+=1
   else:break
  require(cells==part['verified'],name+' batch partial literal cells');before=len(pending)
  for i,z,*fs in cells:
   got={(i,z,*f)for f in fs};require(bool(got) and len(got)==len(fs) and got=={f for f in pending if f[:2]==(i,z)},name+' batch partial positive whole cell');pending-=got
  require(before-len(pending)==part['removed'] and len(pending)==part['remaining_flags'],name+' batch partial count');reports.append([before,before-len(pending),len(pending)])
 else:
  require(cp['full'] and ls[-1]=='shard complete' and (root/(name+'.status')).read_text().strip()=='0',name+' complete previous probe')
  j=json.loads(rt);final=lines(ls,'fail ');require(set(final)==pending and len(final)==len(pending) and j['unresolved']==len({f[:2]for f in pending}),name+' complete previous probe residual');cur=min(cur,6)
 require(len(pending)==cp['remaining_flags'] and cp['resume_stage']==cur,name+' batch continuation count/index')
 require(cp['resume_last_mesh']in (32,64),name+' batch continuation mesh')
 return pending,reports,cp['resume_name'],cur,cp['resume_last_mesh']

def audit_batch(name,old,a,b,nf,nc,pending):
 stage_log=[]"""
assert s.count(a)==1;s=s.replace(a,b)
a=" start=old.get('resume_stage',old['resume_from'])\n require(old['resume_from']<=start<=6,name+' later-stage continuation')\n require((root/(name+'.status')).read_text().strip()=='0',name+' status')"
b=""" start=old.get('resume_stage',old['resume_from'])
 require(old['resume_from']<=start<=6,name+' later-stage continuation')
 last=old.get('last_resolution',64);require(last in (32,64) and (last==64 or start==6),name+' mesh variant scope')
 original_name=name;checkpoints=old.get('batch_resumes',{}).get(name,[])
 for f in checkpoints:
  cp=json.loads((root/f).read_bytes());pending,reports,name,start,last=batch_checkpoint(name,cp,start,last,a,b,nf,nc,pending);stage_log.extend(reports)
 require((root/(name+'.status')).read_text().strip()=='0',name+' status')"""
assert s.count(a)==1;s=s.replace(a,b)
a=" last=old.get('last_resolution',64);require(last in (32,64) and (last==64 or start==6),name+' mesh variant scope')\n for i,stage in enumerate(data['passes'],start):"
b=" require(last in (32,64) and (last==64 or start==6),name+' final mesh variant scope')\n for i,stage in enumerate(data['passes'],start):";assert s.count(a)==1;s=s.replace(a,b)
a=" return dict(name=name,stages=stage_log,remaining=len(pending),cross=cross,reserved=res,raw_sha256=sha256(raw).hexdigest()),pending"
b=""" r=dict(name=original_name,stages=stage_log,remaining=len(pending),cross=cross,reserved=res,raw_sha256=sha256(raw).hexdigest())
 if checkpoints:r.update(final_run=name,checkpoint_files=checkpoints)
 return r,pending"""
assert s.count(a)==1;s=s.replace(a,b);p.write_text(s)
