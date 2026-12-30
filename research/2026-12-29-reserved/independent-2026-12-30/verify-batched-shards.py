"""Audit split ordinary checks against complete, pinned exact input plans."""
import sys, pathlib, json
from collections import Counter
from hashlib import sha256
root=pathlib.Path(__file__).resolve().parent
base=[0,13,28,43,57,71,85]
TOTAL=2*42*42*419
def rows(path):
 return [tuple(map(int,l.split())) for l in path.read_text().splitlines()]
def require(cond,msg):
 if not cond: raise AssertionError(msg)
cuts={(i,z,h,(-1 if k==-1 else base[j]+k),-2) for i,z,h,j,k,l,r in rows(root/'holes')}
require(len(cuts)==5772,'cut count')
with (root/'alarms').open() as f:
 next(f); n=int(next(f)); [next(f) for _ in range(n)]; count=int(next(f))
 flags={tuple(map(int,l.split())) for l in f}
require(len(flags)==count==2512758,'flag count and uniqueness')
require(flags.isdisjoint(cuts),'type disjoint')
def lines(log,prefix):
 return [tuple(map(int,l[len(prefix):].split())) for l in log if l.startswith(prefix) and l[len(prefix):][:1].isdigit()]
def verify(name):
 status=(root/(name+'.status')).read_text().strip()
 require(status=='0',name+' status')
 raw=(root/(name+'.raw')).read_bytes()
 data=json.loads(raw)
 log=(root/(name+'.log')).read_text().splitlines()
 require(log[-1]=='shard complete',name+' complete')
 ((a,b,nf,nc),)=lines(log,'shard ')
 full={q for q in flags if a<=q[0]<b}
 obligatory={q for q in cuts if a<=q[0]<b}
 require((nf,nc)==(len(full),len(obligatory)),name+' census')
 require(data['flags']==len(flags) and data['histories']==len(cuts),name+' complete data read')
 initial=lines(log,'initial fail ')
 pending=set(initial)
 require(len(initial)==len(pending)==data['refused']+nc,name+' initial exact count')
 require(obligatory<=pending<=full|obligatory,name+' initial partition')
 require(len({f[:2] for f in pending})==data['cells'],name+' initial cells')
 stages=[]
 for idx,layer in enumerate(data['passes']):
  require((layer['resolution'],layer['depth'],layer['cutoff'],layer['local'])==PARAMS[idx],name+' stage parameters')
  before=len(pending)
  removed=set()
  for i,z,*fs in layer['verified']:
   expected={f for f in pending if f[:2]==(i,z)}
   actual={(i,z,*f) for f in fs}
   require(len(actual)==len(fs) and actual==expected and actual.isdisjoint(removed),name+' exact whole-cell handoff')
   removed.update(actual)
  pending-=removed
  require(layer['remaining']==len({f[:2] for f in pending}),name+' remaining cells')
  stages.append([before,len(removed),len(pending)])
 require(len(stages)==7 or not pending,name+' full stages')
 final=lines(log,'fail ')
 require(set(final)==pending and len(final)==len(pending),name+' final')
 require(data['unresolved']==len({f[:2] for f in pending}),name+' final cell count')
 ((cross),)=lines(log,'cross ')
 ((res),)=lines(log,'reserved ')
 require(res[0]==265,name+' reservations')
 return dict(name=name,range=[a,b],flags=nf,cuts=nc,initial=len(initial),stages=stages,remaining=len(pending),cross=cross,reserved=res,raw_sha256=sha256(raw).hexdigest()),pending

# A cold prefix is validated against the original full flags/cuts,
# then its entire unresolved set is bound to the cold resumed run.
PARAMS=[(16,8,6,0),(16,12,6,0),(16,12,5,0),(16,12,5,1),(16,12,4,0),(32,14,4,1),(64,16,4,1)]
def stage_step(data, pending, idx, label):
 require((data['resolution'],data['depth'],data['cutoff'],data['local'])==PARAMS[idx],label+' stage parameters')
 old=len(pending); removed=set()
 for i,z,*fs in data['verified']:
  actual={(i,z,*f) for f in fs}
  expected={f for f in pending if f[:2]==(i,z)}
  require(actual==expected and len(actual)==len(fs) and actual.isdisjoint(removed),label+' exact whole-cell handoff')
  removed.update(actual)
 pending-=removed
 require(data['remaining']==len({f[:2] for f in pending}),label+' remaining cells')
 return [old,len(removed),len(pending)]
def prefix_pending(name,prefix):
 old_bytes=(root/prefix).read_bytes()
 old=json.loads(old_bytes)
 a,b=old['range']; nf,nc=old['flags'],old['cuts']
 full={q for q in flags if a<=q[0]<b}
 obligatory={q for q in cuts if a<=q[0]<b}
 require((nf,nc)==(len(full),len(obligatory)),name+' census')
 pending={tuple(f) for f in old['initial_pending']}
 header=old['header']
 require(header['flags']==len(flags) and header['histories']==len(cuts),name+' prefix complete input')
 require(len(old['initial_pending'])==len(pending)==header['refused']+nc,name+' prefix initial count')
 require(obligatory<=pending<=full|obligatory,name+' prefix partition')
 require(header['cells']==len({f[:2] for f in pending}),name+' prefix cell count')
 stage_log=[]
 require(len(old['complete_stages'])==old['resume_from']<=6,name+' prefix length')
 for i,stage in enumerate(old['complete_stages']):
  report=stage_step(stage['stage'],pending,i,name+' prefix')
  require(report[1]==stage['removed'] and report[2]==stage['remaining_flags'],name+' prefix handoff')
  stage_log.append(report)
 # Positive cells emitted by an unfinished pass are valid separately.
 # Its failure count and unprinted work are never credited. Bind every
 # complete array to the frozen exact source and current pending cell.
 if 'partial_stage' in old:
  import re
  part=old['partial_stage'];pp=(root/part['raw_file']).read_bytes()
  require(sha256(pp).hexdigest()==part['raw_sha256'],name+' partial raw pin')
  rawtext=pp.decode('ascii');m=re.match(r'^(.*?),"passes":\[',rawtext);require(bool(m),name+' partial header')
  pos=m.end();dec=json.JSONDecoder();complete=[]
  while pos<len(rawtext):
   try: ob,end=dec.raw_decode(rawtext,pos)
   except json.JSONDecodeError:break
   complete.append(ob);pos=end
   if pos<len(rawtext) and rawtext[pos]==',':pos+=1
   else:break
  require(complete==[x['stage'] for x in old['complete_stages'][-len(complete):]] if complete else True,name+' partial full stages')
  m=re.match(r'\{"resolution":(\d+),"depth":(\d+),"cutoff":(\d+),"local":([01]),"verified":\[',rawtext[pos:]);require(bool(m),name+' partial stage header')
  require(tuple(map(int,m.groups()))==PARAMS[old['resume_from']]==tuple(part['params']),name+' partial params')
  pos+=m.end();require(pos==part['entries_offset'],name+' partial offset')
  cells=[]
  while pos<len(rawtext):
   try: cell,end=dec.raw_decode(rawtext,pos)
   except json.JSONDecodeError:break
   cells.append(cell);pos=end
   if pos<len(rawtext) and rawtext[pos]==',':pos+=1
   else:break
  require(cells==part['verified'],name+' partial literal cells')
  before=len(pending)
  for i,z,*fs in cells:
   actual={(i,z,*f) for f in fs};expected={f for f in pending if f[:2]==(i,z)}
   require(bool(actual) and actual==expected and len(actual)==len(fs),name+' exact partial whole cell')
   pending-=actual
  require(before-len(pending)==part['discharged'] and len(pending)==part['remaining_flags'],name+' partial count')
  stage_log.append([before,before-len(pending),len(pending)])
 # A second positive prefix may have been emitted by a prior selective
 # execution of the same pass. Its complete active input must equal the
 # set of whole remaining cells with a job outside the verified backing.
 if 'overlay_stage' in old:
  import re
  ov=old['overlay_stage'];pp=(root/ov['raw_file']).read_bytes();ll=(root/ov['log_file']).read_bytes()
  require(sha256(pp).hexdigest()==ov['raw_sha256'] and sha256(ll).hexdigest()==ov['log_sha256'],name+' overlay pins')
  backing=set(rows(root/'pending'));cells={r[:2] for r in pending-backing};active={r for r in pending if r[:2] in cells}
  log=ll.decode('ascii').splitlines()
  require(f"resume from {old['resume_from']} flags {len(active)}" in log,name+' overlay stage')
  require(lines(log,'shard ')==[(a,b,nf,nc)],name+' overlay census')
  initial=lines(log,'initial fail ');require(set(initial)==active and len(initial)==len(active),name+' overlay exact input')
  rawtext=pp.decode('ascii');m=re.match(r'^(.*?),"passes":\[',rawtext);require(bool(m),name+' overlay header');h=json.loads(m.group(1)+'}')
  require(h['flags']==len(flags) and h['histories']==len(cuts) and h['cells']==len(cells),name+' overlay full records')
  pos=m.end();m=re.match(r'\{"resolution":(\d+),"depth":(\d+),"cutoff":(\d+),"local":([01]),"verified":\[',rawtext[pos:]);require(bool(m),name+' overlay pass header')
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
 # It is unnecessary to repeat jobs already discharged by the complete,
 # fixed supplementary replay. Keep whole cells whenever any obligation
 # of the cell is not on that supplementary input list.
 omitted=set()
 if select:
  backing=set(rows(root/'pending'))
  extras=pending-backing
  require(bool(extras),name+' no selective work needed')
  cells={q[:2] for q in extras}
  active={q for q in pending if q[:2] in cells}
  omitted=pending-active
  require(omitted<=backing and active|omitted==pending and active.isdisjoint(omitted),name+' exact selective partition')
  pending=active
 return pending,omitted

def audit_batch(name,old,a,b,nf,nc,pending):
 stage_log=[]
 require((root/(name+'.status')).read_text().strip()=='0',name+' status')
 raw=(root/(name+'.raw')).read_bytes(); data=json.loads(raw)
 log=(root/(name+'.log')).read_text().splitlines()
 require(log[-1]=='shard complete',name+' complete')
 require(f"resume from {old['resume_from']} flags {len(pending)}" in log,name+' resume index')
 require(lines(log,'shard ')==[(a,b,nf,nc)],name+' cold target census')
 require(data['flags']==len(flags) and data['histories']==len(cuts),name+' cold complete input')
 initial=lines(log,'initial fail ')
 require(set(initial)==pending and len(initial)==len(pending),name+' cold exact handoff')
 require(data['cells']==len({f[:2] for f in pending}),name+' cold initial cells')
 for i,stage in enumerate(data['passes'],old['resume_from']):
  stage_log.append(stage_step(stage,pending,i,name+' cold'))
 require(old['resume_from']+len(data['passes'])==7 or not pending,name+' all stages')
 final=lines(log,'fail ')
 require(set(final)==pending and len(final)==len(pending),name+' final')
 require(data['unresolved']==len({f[:2] for f in pending}),name+' final cells')
 ((cross),)=lines(log,'cross ');((res),)=lines(log,'reserved ')
 require(res[0]==265,name+' reservations')
 return dict(name=name,stages=stage_log,remaining=len(pending),cross=cross,reserved=res,raw_sha256=sha256(raw).hexdigest()),pending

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
 return dict(name=name,range=[a,b],flags=nf,cuts=nc,stages=stage_log,batches=details,remaining=len(done)+len(omitted),selected=True,supplement_omitted=len(omitted),cross=cross,reserved=res,prefix_sha256=sha256(old_bytes).hexdigest()),done|omitted
# Pass normal shard name, or COLD_NAME:PREFIX_JSON; allow --partial
# to validate individual ranges without claiming complete partition.
args=sys.argv[1:]; partial='--partial' in args
names=[n for n in args if n!='--partial']
reports=[];done=set()
for n in names:
 if n.count(':')==2:
  name,prefix,mode=n.split(':');require(mode in ('select','multi'),name+' select/multi mode');r,pending=(multi(name,prefix) if mode=='multi' else cold(name,prefix,True))
 elif ':' in n:r,pending=cold(*n.split(':',1))
 else:r,pending=verify(n)
 reports.append(r)
 require(done.isdisjoint(pending),'pending sets disjoint')
 done.update(pending)
owner=set(rows(root/'pending'))
bounds=sorted(r['range'] for r in reports)
require(all(x[1]<=y[0] for x,y in zip(bounds,bounds[1:])), 'range disjointness')
report=dict(shards=reports,remaining=len(done),outside_owner=len(done-owner),outside_owner_rows=sorted(done-owner),partial=partial)
if not partial:
 require(bounds[0][0]==0 and bounds[-1][1]==TOTAL and all(x[1]==y[0] for x,y in zip(bounds,bounds[1:])), 'full range partition')
 require(sum(r['flags'] for r in reports)==count and sum(r['cuts'] for r in reports)==len(cuts),'full census')
 require(all(sum(r['cross'][j] for r in reports)>0 for j in range(4)),'aggregate cross exercised')
 require(all(sum(r['reserved'][j] for r in reports)>0 for j in (1,2)),'aggregate reservations exercised')
 report['subset']=done<=owner
 report['owner_missing']=len(owner-done)
 (root/'shards-pending.txt').write_text(''.join(' '.join(map(str,r))+'\n' for r in sorted(done)))
print(json.dumps(report,indent=2))
