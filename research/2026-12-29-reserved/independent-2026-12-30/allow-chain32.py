from pathlib import Path
p=Path('verify-batched-shards.py');s=p.read_text();a=" require(len(pending)==old['remaining_count'],name+' cold count')\n return old,old_bytes,a,b,nf,nc,pending,stage_log"
b=""" if 'overlay_chain' in old:
  import re
  ch=old['overlay_chain'];pp=(root/ch['raw_file']).read_bytes();ll=(root/ch['log_file']).read_bytes()
  require(sha256(pp).hexdigest()==ch['raw_sha256'] and sha256(ll).hexdigest()==ch['log_sha256'],name+' chain pins')
  backing=set(rows(root/'pending'));cs={r[:2] for r in pending-backing};active={r for r in pending if r[:2] in cs}
  ls=ll.decode('ascii').splitlines();start=ch['start'];require(old['resume_from']<=start<=6,name+' chain start')
  require(f\"resume from {start} flags {len(active)}\" in ls,name+' selective chain input count')
  require(lines(ls,'shard ')==[(a,b,nf,nc)],name+' selective chain census')
  initial=lines(ls,'initial fail ');require(set(initial)==active and len(initial)==len(active),name+' selective chain input')
  rt=pp.decode('ascii');m=re.match(r'^(.*?),\"passes\":\\[',rt);require(bool(m),name+' chain header');h=json.loads(m.group(1)+'}')
  require(h['flags']==len(flags) and h['histories']==len(cuts) and h['cells']==len(cs),name+' chain full records')
  pos=m.end();dec=json.JSONDecoder();complete=[]
  while pos<len(rt):
   try: item,end=dec.raw_decode(rt,pos)
   except json.JSONDecodeError:break
   complete.append(item);pos=end
   if pos<len(rt) and rt[pos]==',':pos+=1
   else:break
  require(complete==[st['stage'] for st in ch['complete_stages']],name+' chain complete literal passes')
  for idx,st in enumerate(ch['complete_stages'],start):
   before=active.copy();res=stage_step(st['stage'],active,idx,name+' selective chain pass');removed=before-active
   require(res[1]==st['removed'] and res[2]==st['remaining_flags'] and removed<=pending,name+' selective chain pass handoff')
   pending-=removed;stage_log.append(res)
  cur=start+len(complete);require(cur<=old.get('resume_stage',old['resume_from'])<=6,name+' chain later continuation')
  part=ch['partial_stage'];m=re.match(r'\\{\"resolution\":(\\d+),\"depth\":(\\d+),\"cutoff\":(\\d+),\"local\":([01]),\"verified\":\\[',rt[pos:]);require(bool(m),name+' chain partial header')
  require(tuple(map(int,m.groups()))==PARAMS[cur]==tuple(part['params']),name+' chain partial params');pos+=m.end();require(pos==part['entries_offset'],name+' chain partial offset')
  cells=[]
  while pos<len(rt):
   try: cell,end=dec.raw_decode(rt,pos)
   except json.JSONDecodeError:break
   cells.append(cell);pos=end
   if pos<len(rt) and rt[pos]==',':pos+=1
   else:break
  require(cells==part['verified'],name+' chain literal partial cells');before=len(active)
  for i,z,*fs in cells:
   got={(i,z,*f) for f in fs};require(bool(got) and len(got)==len(fs) and got=={f for f in active if f[:2]==(i,z)}=={f for f in pending if f[:2]==(i,z)},name+' chain whole positive cell')
   active-=got;pending-=got
  require(before-len(active)==part['removed'] and len(active)==part['remaining_flags'] and len(pending)==ch['remaining_flags'],name+' chain positive count');stage_log.append([before,before-len(active),len(active)])
 require(len(pending)==old['remaining_count'],name+' cold count')
 return old,old_bytes,a,b,nf,nc,pending,stage_log"""
assert s.count(a)==1;s=s.replace(a,b)
a="def stage_step(data, pending, idx, label):\n require((data['resolution'],data['depth'],data['cutoff'],data['local'])==PARAMS[idx],label+' stage parameters')"
b="def stage_step(data, pending, idx, label, override=None):\n require((data['resolution'],data['depth'],data['cutoff'],data['local'])==(override or PARAMS[idx]),label+' stage parameters')"
assert s.count(a)==1;s=s.replace(a,b)
a=" for i,stage in enumerate(data['passes'],start):\n  stage_log.append(stage_step(stage,pending,i,name+' cold'))"
b=""" last=old.get('last_resolution',64);require(last in (32,64) and (last==64 or start==6),name+' mesh variant scope')
 for i,stage in enumerate(data['passes'],start):
  variant=(32,16,4,1) if i==6 and last==32 else None
  stage_log.append(stage_step(stage,pending,i,name+' cold',variant))"""
assert s.count(a)==1;s=s.replace(a,b);p.write_text(s)
