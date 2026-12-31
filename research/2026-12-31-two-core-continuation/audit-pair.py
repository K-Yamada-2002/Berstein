"""Exact audit of disjoint ordinary pair checker receipts, including explicit
positive whole-cell arrays from interrupted passes. No uncovered obligations
are assumed accepted. A completed failed test is not an exclusion proof."""
from pathlib import Path
from hashlib import sha256
import json,re,sys
from collections import defaultdict
P=Path('.')
PARAMS=[(16,8,6,0),(16,12,6,0),(16,12,5,0),(16,12,5,1),(16,12,4,0),(32,14,4,1),(64,16,4,1)]
plan=P/'pair-live.plan'; assert sha256(plan.read_bytes()).hexdigest()=='3692d43c11ea4afdbe0fea172f4d7801ee187494c55a8e3b125958336da70787'
f=plan.open();next(f);nr=int(next(f));assert nr==2;[next(f)for _ in range(nr)];count=int(next(f));flags=[tuple(map(int,l.split()))for l in f];assert count==len(flags)==len(set(flags))==1167207 and flags==sorted(flags)
R=json.load(open('ranges.json'));assert R[0][0]==0 and R[-1][1]==1478232 and all(a[1]==b[0]for a,b in zip(R,R[1:]));assert sum(x[2]for x in R)==count

def line_records(ls,pref):
 return [tuple(map(int,l[len(pref):].split()))for l in ls if l.startswith(pref)]

def proof(name,a,b,initial=None,start=0,last_mesh=64,params_override=None):
 # An exact immutable snapshot is used if explicitly named by the caller.
 raw=(P/(name+'.raw')).read_bytes();log=(P/(name+'.log')).read_bytes();ls=log.decode('ascii').splitlines();s=raw.decode('ascii');sel={v for v in flags if a<=v[0]<b};st=line_records(ls,'initial complete ');assert len(st)==1 and st[0][:3]==(a,b,len(sel)),(name,'initial complete')
 F=line_records(ls,'initial fail ');pending=set(F);assert len(F)==len(pending)==st[0][3] and pending<=sel,(name,'initial fail set')
 # Bundled initial runs emit explicit exact accepted sets (even when
 # the hull spans absent cells). Confirm union and no duplicate claims.
 bc=line_records(ls,'bundle census ')
 if bc:
  assert len(bc)==1 and initial is None
  tests,accepted,splits=bc[0];ac=line_records(ls,'bundle accept ');assert len(ac)==accepted and tests==accepted+len(F)+splits
  by=defaultdict(set)
  for i,z,h,k,j in sel:by[i,h,k,j].add(z)
  done=set()
  for i,h,k,j,l,r in ac:
   assert 0<=l<r<=208
   q={(i,z,h,k,j)for z in by[i,h,k,j]if l<=z<r}
   assert q and min(x[1]for x in q)==l and max(x[1]for x in q)==r-1 and done.isdisjoint(q)
   done.update(q)
  assert done.isdisjoint(pending) and done|pending==sel,(name,'bundle partition')
 if initial is not None:
  assert pending==initial and f'resume from {start} flags {len(initial)}' in ls,(name,'resume exact list')
 else:assert not any(l.startswith('resume from ')for l in ls)
 m=re.match(r'^(.*?),"passes":\[',s);assert m,(name,'header missing');h=json.loads(m.group(1)+'}');assert h['selected']==len(sel) and h['flags']==count and h['refused']==len(pending) and h['cells']==len({f[:2]for f in pending}),(name,'header count')
 pos=m.end();stages=[];dec=json.JSONDecoder();params=[tuple(r)for r in params_override] if params_override else PARAMS[:-1]+[(last_mesh,16,4,1)];complete=False;partial=None
 def discharge(cells):
  before=len(pending)
  for i,z,*fs in cells:
   q={(i,z,*r)for r in fs};assert q and len(q)==len(fs) and q=={f for f in pending if f[:2]==(i,z)},(name,'whole cell',i,z)
   pending.difference_update(q)
  return before-len(pending)
 # For all complete JSON pass objects, enforce the exact expected stage and whole-cell records.
 while pos<len(s) and s[pos]!=']':
  try:o,end=dec.raw_decode(s,pos)
  except json.JSONDecodeError:break
  stage=start+len(stages);assert tuple(o[k]for k in ('resolution','depth','cutoff','local'))==params[stage],(name,'stage',stage)
  n=discharge(o['verified']);assert o['remaining']==len({f[:2]for f in pending});stages.append(dict(stage=stage,removed=n,remaining=len(pending),remaining_cells=o['remaining']));pos=end
  if pos<len(s) and s[pos]==',':pos+=1
  else:break
 if pos<len(s) and s[pos]==']':
  z=json.loads(s);assert z['unresolved']==len({f[:2]for f in pending});fail=line_records(ls,'fail ');assert set(fail)==pending and len(fail)==len(pending),(name,'exact residual');assert any(l.startswith('pair complete ')for l in ls)
  status=(P/(name+'.status')).read_text().strip();assert status==('0'if not pending else '1'),(name,'status',status)
  complete=True;nextstage=min(start+len(stages),len(params)-1)
 else:
  stage=start+len(stages);assert stage<len(params)
  # A raw partial pass contributes only fully emitted complete positive arrays.
  m=re.match(r'\{"resolution":(\d+),"depth":(\d+),"cutoff":(\d+),"local":([01]),"verified":\[',s[pos:]);assert m,(name,'partial header',s[pos:pos+80]);assert tuple(map(int,m.groups()))==params[stage];pos+=m.end();cells=[]
  while pos<len(s):
   try:c,end=dec.raw_decode(s,pos)
   except json.JSONDecodeError:break
   assert isinstance(c,list);cells.append(c);pos=end
   if pos<len(s)and s[pos]==',':pos+=1
   else:break
  removed=discharge(cells);partial={'stage':stage,'removed':removed,'remaining':len(pending),'remaining_cells':len({f[:2]for f in pending})};nextstage=stage
 return dict(run=name,range=[a,b],selected=len(sel),initial_fails=len(F),stages=stages,partial=partial,finished=complete,remaining=len(pending),next_stage=nextstage,raw_sha256=sha256(raw).hexdigest(),log_sha256=sha256(log).hexdigest()),pending

def saved(name,a,b):
 r,p=proof(name,a,b)
 return r,p

if __name__=='__main__':
 # `audit-pair.py pair0 pair1 ...` accepts any complete set of distinct ranges.
 # `audit-pair.py --snapshot pair0 snapshot0` preserves immutable bytes and list for a retry.
 if sys.argv[1]=='--snapshot':
  name,dest=sys.argv[2:4];idx=int(re.match(r'pair(\d+)',name).group(1));a,b,_=R[idx];r,p=proof(name,a,b);assert p
  for ext in ('.raw','.log','.status'):
   q=P/(name+ext)
   if q.exists():(P/(dest+ext)).write_bytes(q.read_bytes())
  (P/(dest+'-pending.txt')).write_text(''.join(' '.join(map(str,x))+'\n' for x in sorted(p)))
  (P/(dest+'.json')).write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2));sys.exit()
 result=[];pending=set();bounds=[]
 for name in sys.argv[1:]:
  idx=int(re.match(r'pair(\d+)',name).group(1));a,b,_=R[idx];r,p=proof(name,a,b);assert pending.isdisjoint(p);pending|=p;result.append(r);bounds.append((a,b))
 bounds.sort();assert all(a[1]<=b[0]for a,b in zip(bounds,bounds[1:]));full=len(bounds)==len(R) and all(list(v)==x[:2]for v,x in zip(bounds,R));print(json.dumps(dict(ranges=result,full_partition=full,targets=sum(x['selected'] for x in result),remaining=len(pending),remaining_cells=len({v[:2]for v in pending}),closed=full and not pending and all(x['finished'] for x in result)),indent=2))
