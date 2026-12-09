from pathlib import Path
from datetime import datetime,timezone
import json,sys
d=Path(sys.argv[1]);W=Path(sys.argv[2]);today=datetime.now(timezone.utc)
read=lambda p:p.read_text().strip()if p.is_file()else ''
def probe(w,p,kind='scoped'):
 x=d/w
 if kind=='rounds':
  log=x/(p+'.log')
 else:log=x/(p+'.jsonl')
 q=[]
 for a in read(log).splitlines():
  if not a.startswith('{'):continue
  try:q.append(json.loads(a))
  except json.JSONDecodeError:pass
 e=read(x/(p+'.exit')) or 'not observed'
 start=read(x/(p+'.begin')) if p!='mid' else read(x/'scope.begin')
 end=read(x/(p+'.end')) if p!='mid' else read(x/'scope.end')
 c=q[-1] if q else None
 last=next((r for r in q[::-1]if 'cells'in r),None)
 return dict(branch=w,variant=p,kind=kind,start_utc=start or None,end_utc=end or None,exit=e,last=last,reachable=c if c is not None and 'reachable'in c else None,
             final_audit=(read(x/'audit.exit')or 'not observed')if p=='mid' else None)
res=[]
for i,p in [
 ('1213111312121212131','normal'), ('1213111312121212131','compact-resume'), ('1213111312121212131','paged-recovery'),
 ('1312121212131113121','normal'), ('1312121212131113121','narrow-paged'), ('3121212131113121212','normal'), ('3121212131113121212','paged-resume'),
 ('1311131212121','normal'), ('1212121311131212121','prune-scope'), ('1212121311131212121','prune-paged'), ('1212121311131212121','late-scope'), ('static-3121212131113121212','static-test'),
 ('mid-200-111','mid'),('mid-200-133','mid'),('mid-220-232','mid'),('mid-220-sym','mid')]:
 res.append(probe(i,p))
for i in ('transfer-prune','prune-resume'):res.append(probe('1212121311131212121',i,'rounds'))
status=','.join(f'{p.branch if hasattr(p,"branch") else p["branch"]}/{p["variant"]}'for p in res if p['exit']=='0')
O=dict(start_utc=read(d/'start.utc'),observed_utc=today.strftime('%FT%TZ'),elapsed_seconds=(today-datetime.fromisoformat(read(d/'start.utc'))).total_seconds(),
 pinned_main='7c26e89fd3c04bce371b80e284f29a314ab532bb',status='Results are scoped search unless explicitly independently verified',
 concurrent_wall_not_additive=True, per_process_seconds_note='Resumed counters include prior cells; seconds reset at the start of a process; tool/network waiting was not instrumented separately.',
 possible_search_successes=status or None,jobs=res,checkpoint_loss_only_pins={p.name:json.loads(read(p))for p in sorted((W/'compact').glob('*.seed.json'))if p.stat().st_size})
print(json.dumps(O,indent=2))
