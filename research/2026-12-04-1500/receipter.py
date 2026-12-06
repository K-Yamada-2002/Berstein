from pathlib import Path
import json,re,struct,datetime
def logs(q,p):
 f=Path(q,p)
 if not f.exists():return None
 s=f.read_text().splitlines();out={}
 for l in s:
  if l.startswith('{'):
   try: z=json.loads(l)
   except ValueError:continue
   if 'cells'in z:out['latest_stats']=z
   if 'reachable'in z:out['reachable']=z
  elif l.startswith('status='):out['exit_status']=int(l[7:])
  elif 'UTC 2026'in l:out.setdefault('date_lines',[]).append(l)
  elif l.startswith(('real\t','user\t','sys\t')):out[l.split()[0]]=l.split()[1]
  elif 'root-eliminated' in l:out['root_eliminated_line']=l
 return out or None
def state(q):
 f=Path(q,'scope.state')
 if not f.is_file():return None
 with f.open('rb')as r:
  def rd(k=1):return struct.unpack('<'+str(k)+'Q',r.read(8*k))
  magic,n,t=rd(3);assert magic==0x53434f5045303031 and n%t==0
  r.seek(3*n,1);N=rd()[0];roots=rd(N);stats=rd(4);queue=rd()[0];r.seek(queue*8,1);recorded=rd()[0]
 return dict(cells=stats[0],atoms=stats[1],fails=stats[2],reopened=stats[3],cached=recorded,queued=queue,roots=roots,bytes=f.stat().st_size)
from datetime import timezone
now=datetime.datetime.now(timezone.utc)
start=datetime.datetime.fromisoformat('2026-12-04T06:05:40+00:00')
data=dict(wake='2026-12-04T06:00:00Z',start=start.isoformat(),recorded=now.isoformat(),elapsed_seconds=round((now-start).total_seconds(),1),cases={})
for q in ['x5','y5','x5tight','two-root','drop9','short-two','mid422','mid412-positive','mid412-two']:
 h={str(p):t for p in ('search.log','search-initial.log','search-midpoint-only.log')if (t:=logs(q,p))}
 data['cases'][q]=dict(logs=h,checkpoint=state(q),candidate_exists=Path(q,'closed.bin').is_file(),independent_final=Path(q,'final-closure.json').is_file())
print(json.dumps(data,indent=2))
