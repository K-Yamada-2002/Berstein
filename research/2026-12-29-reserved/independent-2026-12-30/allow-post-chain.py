from pathlib import Path
p=Path('verify-batched-shards.py');s=p.read_text();a=" require(len(pending)==old['remaining_count'],name+' cold count')\n return old,old_bytes,a,b,nf,nc,pending,stage_log"
b=""" if 'post_chain' in old:
  import re
  ov=old['post_chain'];pp=(root/ov['raw_file']).read_bytes();ll=(root/ov['log_file']).read_bytes()
  require(sha256(pp).hexdigest()==ov['raw_sha256'] and sha256(ll).hexdigest()==ov['log_sha256'],name+' post-chain pins')
  backing=set(rows(root/'pending'));cells={r[:2] for r in pending-backing};active={r for r in pending if r[:2] in cells}
  log=ll.decode('ascii').splitlines();start=old['resume_stage'];require(ov['start']==start,name+' post-chain start')
  require(f\"resume from {start} flags {len(active)}\" in log,name+' post-chain stage')
  require(lines(log,'shard ')==[(a,b,nf,nc)],name+' post-chain census')
  initial=lines(log,'initial fail ');require(set(initial)==active and len(initial)==len(active),name+' post-chain exact input')
  rt=pp.decode('ascii');m=re.match(r'^(.*?),\"passes\":\\[',rt);require(bool(m),name+' post-chain header');h=json.loads(m.group(1)+'}')
  require(h['flags']==len(flags) and h['histories']==len(cuts) and h['cells']==len(cells),name+' post-chain full input')
  pos=m.end();m=re.match(r'\\{\"resolution\":(\\d+),\"depth\":(\\d+),\"cutoff\":(\\d+),\"local\":([01]),\"verified\":\\[',rt[pos:]);require(bool(m),name+' post-chain pass header')
  require(tuple(map(int,m.groups()))==PARAMS[start]==tuple(ov['params']),name+' post-chain params');pos+=m.end();require(pos==ov['entries_offset'],name+' post-chain offset')
  dec=json.JSONDecoder();positive=[]
  while pos<len(rt):
   try:cell,end=dec.raw_decode(rt,pos)
   except json.JSONDecodeError:break
   positive.append(cell);pos=end
   if pos<len(rt) and rt[pos]==',':pos+=1
   else:break
  require(positive==ov['verified'],name+' post-chain positive entries');before=len(pending)
  for i,z,*fs in positive:
   got={(i,z,*f)for f in fs};require(bool(got) and len(got)==len(fs) and got=={f for f in pending if f[:2]==(i,z)} and got<=active,name+' post-chain whole cell')
   pending-=got;active-=got
  require(before-len(pending)==ov['removed'] and len(pending)==ov['remaining_flags'],name+' post-chain count');stage_log.append([before,before-len(pending),len(pending)])
 require(len(pending)==old['remaining_count'],name+' cold count')
 return old,old_bytes,a,b,nf,nc,pending,stage_log"""
assert s.count(a)==1;s=s.replace(a,b);p.write_text(s)
