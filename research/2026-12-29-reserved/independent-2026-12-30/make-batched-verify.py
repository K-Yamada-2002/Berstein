from pathlib import Path
s=Path('verify-selective-shards.py').read_text()
s=s.replace('def cold(name,prefix,select=False):','def prefix_pending(name,prefix):',1)
a=" require(len(pending)==old['remaining_count'],name+' cold count')\n # It is unnecessary"
b=""" # A second positive prefix may have been emitted by a prior selective
 # execution of the same pass. Its complete active input must equal the
 # set of whole remaining cells with a job outside the verified backing.
 if 'overlay_stage' in old:
  import re
  ov=old['overlay_stage'];pp=(root/ov['raw_file']).read_bytes();ll=(root/ov['log_file']).read_bytes()
  require(sha256(pp).hexdigest()==ov['raw_sha256'] and sha256(ll).hexdigest()==ov['log_sha256'],name+' overlay pins')
  backing=set(rows(root/'pending'));cells={r[:2] for r in pending-backing};active={r for r in pending if r[:2] in cells}
  log=ll.decode('ascii').splitlines()
  require(f\"resume from {old['resume_from']} flags {len(active)}\" in log,name+' overlay stage')
  require(lines(log,'shard ')==[(a,b,nf,nc)],name+' overlay census')
  initial=lines(log,'initial fail ');require(set(initial)==active and len(initial)==len(active),name+' overlay exact input')
  rawtext=pp.decode('ascii');m=re.match(r'^(.*?),\"passes\":\\[',rawtext);require(bool(m),name+' overlay header');h=json.loads(m.group(1)+'}')
  require(h['flags']==len(flags) and h['histories']==len(cuts) and h['cells']==len(cells),name+' overlay full records')
  pos=m.end();m=re.match(r'\\{\"resolution\":(\\d+),\"depth\":(\\d+),\"cutoff\":(\\d+),\"local\":([01]),\"verified\":\\[',rawtext[pos:]);require(bool(m),name+' overlay pass header')
  require(tuple(map(int,m.groups()))==PARAMS[old['resume_from']]==tuple(ov['params']),name+' overlay params')
  pos+=m.end();require(pos==ov['entries_offset'],name+' overlay offset')
  dec=json.JSONDecoder();positive=[]
  while pos<len(rawtext):
   try: cell,end=dec.raw_decode(rawtext,pos)
   except json.JSONDecodeError:break
   positive.append(cell);pos=end
   if pos<len(rawtext) and rawtext[pos]==',':pos+=1
   else:break
  require(positive==ov['verified'],name+' overlay literal cells');before=len(pending)
  for i,z,*fs in positive:
   actual={(i,z,*f)for f in fs};expected={f for f in pending if f[:2]==(i,z)}
   require(bool(actual) and actual==expected and actual<=active and len(actual)==len(fs),name+' overlay complete whole cell')
   pending-=actual;active-=actual
  require(before-len(pending)==ov['discharged'] and len(pending)==ov['remaining_flags'],name+' overlay count')
  stage_log.append([before,before-len(pending),len(pending)])
 require(len(pending)==old['remaining_count'],name+' cold count')
 return old,old_bytes,a,b,nf,nc,pending,stage_log

def select_backed(name,pending,select):
 # It is unnecessary"""
assert s.count(a)==1;s=s.replace(a,b)
a="  pending=active\n require((root/(name+'.status')).read_text().strip()=='0',name+' status')"
b="""  pending=active
 return pending,omitted

def audit_batch(name,old,a,b,nf,nc,pending):
 stage_log=[]
 require((root/(name+'.status')).read_text().strip()=='0',name+' status')"""
assert s.count(a)==1;s=s.replace(a,b)
a="return dict(name=name,range=[a,b],flags=nf,cuts=nc,stages=stage_log,remaining=len(pending)+len(omitted),selected=select,supplement_omitted=len(omitted),cross=cross,reserved=res,raw_sha256=sha256(raw).hexdigest(),prefix_sha256=sha256(old_bytes).hexdigest()),pending|omitted"
b="""return dict(name=name,stages=stage_log,remaining=len(pending),cross=cross,reserved=res,raw_sha256=sha256(raw).hexdigest()),pending

def cold(name,prefix,select=False):
 old,old_bytes,a,b,nf,nc,pending,stage_log=prefix_pending(name,prefix)
 pending,omitted=select_backed(name,pending,select)
 r,pending=audit_batch(name,old,a,b,nf,nc,pending)
 return dict(name=name,range=[a,b],flags=nf,cuts=nc,stages=stage_log+r['stages'],remaining=len(pending)+len(omitted),selected=select,supplement_omitted=len(omitted),cross=r['cross'],reserved=r['reserved'],raw_sha256=r['raw_sha256'],prefix_sha256=sha256(old_bytes).hexdigest()),pending|omitted

def multi(name,prefix):
 old,old_bytes,a,b,nf,nc,pending,stage_log=prefix_pending(name,prefix)
 active,omitted=select_backed(name,pending,True)
 groups=[];seen=set();cells_seen=set()
 for batch in old['batch_names']:
  records=rows(root/(batch+'-select.txt'));part=set(records);cells={r[:2] for r in part}
  require(len(records)==len(part)>0 and part<=active and seen.isdisjoint(part) and cells_seen.isdisjoint(cells),batch+' disjoint input/whole cells')
  require(part=={r for r in active if r[:2] in cells},batch+' complete groups')
  groups.append((batch,part));seen.update(part);cells_seen.update(cells)
 require(seen==active,name+' batch input union')
 done=set();details=[]
 for batch,part in groups:
  r,rem=audit_batch(batch,old,a,b,nf,nc,part);require(done.isdisjoint(rem),batch+' disjoint output');done.update(rem);details.append(r)
 cross=[sum(r['cross'][j]for r in details)for j in range(4)]
 res=[265]+[sum(r['reserved'][j]for r in details)for j in (1,2)]
 return dict(name=name,range=[a,b],flags=nf,cuts=nc,stages=stage_log,batches=details,remaining=len(done)+len(omitted),selected=True,supplement_omitted=len(omitted),cross=cross,reserved=res,prefix_sha256=sha256(old_bytes).hexdigest()),done|omitted"""
assert s.count(a)==1;s=s.replace(a,b)
a="  name,prefix,mode=n.split(':');require(mode=='select',name+' select mode');r,pending=cold(name,prefix,True)"
b="  name,prefix,mode=n.split(':');require(mode in ('select','multi'),name+' select/multi mode');r,pending=(multi(name,prefix) if mode=='multi' else cold(name,prefix,True))"
assert s.count(a)==1;s=s.replace(a,b)
Path('verify-batched-shards.py').write_text(s)
