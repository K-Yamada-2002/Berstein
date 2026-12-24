"""Rebuild independently checked finite proximity certificates; not intervals."""
import sys,os,json,subprocess,hashlib,tempfile
from pathlib import Path
from fractions import Fraction as F
R=Path(sys.argv[1]).resolve();D=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'research/2026-12-20-width'))
from chart import Chart,digits
E=R/'research/2026-12-22-cp26-net';G=R/'research/2026-12-04-finite-guard'
def run(cmd,**kwargs):
 p=subprocess.run(list(map(str,cmd)),capture_output=True,text=True,**kwargs);assert p.returncode==0,(cmd,p.stdout[-200:],p.stderr[-200:]);return p.stdout
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)
 for name in ('net','net_replay'):run(['g++','-O3','-std=c++20',E/(name+'.cpp'),'-o',p/name])
 for f in sorted(D.glob('*.json')):
  a=json.loads(f.read_text());bans=tuple(a['bans']);b=' '.join(bans);c=Chart(bans,80,320,'2.42',memory=1,group='23+12');chart=p/'chart';c.write(chart,64);assert hashlib.sha256(chart.read_bytes()).hexdigest()==a['chart_sha256']
  u,v=a['root'];i,j=a['states'];assert [c.index[c.key(digits(u))],c.index[c.key(digits(v))]]==[i,j]
  assert F(a['guard'])<F(a['lo'])-F(a['eps']);args=[a['guard'],24,'/'.join(a['root']),','.join(bans)]
  for cmd in ([sys.executable,'-B','-S',G/'finite-guard.py'],['node',G/'check-directed.mjs']):
   x=json.loads(run([*cmd,*args]));assert x['passed'] and x['root']==a['root'] and F(x['threshold'])==F(a['guard']) and set(x['bans'])==set(bans)
  args=[i,u,j,v,a['lo'],a['hi'],a['eps']];trace=p/'trace';env=os.environ.copy();env['LEAVES']=str(trace)
  out=run([p/'net',chart,*args,40000000,120],env=env);assert out.startswith('complete 1 covered 1 ')
  h=hashlib.sha256();n=0
  with trace.open('rb')as fd:
   for line in fd:h.update(line);n+=1
  assert h.hexdigest()==a['trace_sha256'] and n==a['leaf_count'];res=run([p/'net_replay',chart,b,*args,trace]);assert res.split(' elapsed ')[0]==a['independent'].split(' elapsed ')[0];trace.unlink();print(f.name,res.strip())
