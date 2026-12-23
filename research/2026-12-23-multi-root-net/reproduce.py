"""Fixed exact proximity certificate. No heuristic candidate or search
result is trusted without replaying each finite leaf independently."""
import json,sys,os,subprocess,hashlib
from pathlib import Path
from fractions import Fraction as F
from tempfile import TemporaryDirectory
HERE=Path(__file__).resolve().parent
NET=HERE.parent/'2026-12-22-cp26-net'
WIDTH=HERE.parent/'2026-12-20-width'
GUARD=HERE.parent/'2026-12-04-finite-guard'
sys.path.insert(0,str(WIDTH))
from chart import Chart
from audit_witnesses import audit,bounds
Q=1<<60
def ticks(s,up=False):
 f=F(s)*Q
 return f.__ceil__() if up else f.__floor__()
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  while b:=f.read(1<<20):h.update(b)
 return h.hexdigest()
def run(args,ok=(0,),env=None):
 r=subprocess.run(list(map(str,args)),capture_output=True,text=True,env=env)
 assert r.returncode in ok,(args,r.returncode,r.stdout[-1000:],r.stderr[-1000:])
 return r.stdout
def covered(e):
 l,h=ticks(e['lo']),ticks(e['hi'],True);p=l;out=[]
 for a,b in e['gaps']:
  assert p<=a<b<=h
  if p<a:out.append((p,a))
  p=b
 if p<h:out.append((p,h))
 return out
def missing(scope,covers):
 l,h=ticks(scope[0]),ticks(scope[1],True);p=l;gaps=[]
 for a,b in sorted(covers):
  a,b=max(l,a),min(h,b)
  if a>=b:continue
  if b<=p:continue
  if a>p:gaps.append([p,a])
  p=max(p,b)
 if p<h:gaps.append([p,h])
 return gaps
def replay_one(e,work,i):
 w=work/f'entry{i}';w.mkdir()
 c=Chart(tuple(e['bans']),24,64,'2.42',memory=1)
 chart=w/'chart';c.write(chart,64)
 assert sha(chart)==e['chart_sha256']
 for v,s in zip(e['pair'],e['state']):
  assert c.index[c.key(tuple(map(int,v)))]==s
 assert e['eps']=='0.00000001' and F(e['guard'])<F(e['lo'])-F(e['eps'])
 for cmd in ([sys.executable,'-B','-S',GUARD/'finite-guard.py'],['node',GUARD/'check-directed.mjs']):
  z=json.loads(run([*cmd,str(F(e['guard'])),24,'/'.join(e['pair']),','.join(e['bans'])]))
  assert z['passed'] and z['root']==e['pair'] and z['bans']==e['bans'] and F(z['threshold'])==F(e['guard'])
 a,b=e['pair'];s,t=e['state'];args=[s,a,t,b,e['lo'],e['hi'],e['eps']]
 trace=w/'trace';env=os.environ.copy();env['LEAVES']=str(trace)
 if 'targets' in e:
  f=w/'targets';f.write_text(''.join(f'{a} {b}\n' for a,b in e['targets']))
  env['TARGETS']=str(f);binary=work/'target_net'
 else:binary=work/'net'
 out=run([binary,chart,*args,300000000,10000],ok=(0,2),env=env)
 assert out.startswith('complete 1 ') and sha(trace)==e['sha256']
 gaps=w/'gaps';gaps.write_text(''.join(x+'\n' for x in out.splitlines()[1:]))
 assert [list(map(int,l.split())) for l in gaps.read_text().splitlines()]==e['gaps']
 proof=run([work/'net_replay',chart,' '.join(e['bans']),*args,trace,*([gaps] if e['gaps'] else [])])
 assert proof.split(' elapsed ')[0]==e['replay'].split(' elapsed ')[0]
 print(i,e['pair'],proof.strip().splitlines()[-1],flush=True)
 trace.unlink()
def main():
 j=json.loads((HERE/'certificate.json').read_text());assert j['scope']==['4.1','4.1699999'] and j['eps']=='0.00000001'
 entries=[json.loads((HERE/p).read_text()) for p in j['entries']]
 assert len(entries)==14
 if '--composition-only' not in sys.argv:
  with TemporaryDirectory() as tmp:
   w=Path(tmp)
   for n,p in [('net',NET/'net.cpp'),('net_replay',NET/'net_replay.cpp'),('target_net',HERE/'target_net.cpp')]:
    run([os.environ.get('CXX','c++'),'-O3','-std=c++20',p,'-o',w/n])
   for i,e in enumerate(entries):replay_one(e,w,i)
 else:print('Composition-only: assumes the 14 previously replayed net receipts.',flush=True)
 G=missing(j['scope'],[p for e in entries for p in covered(e)])
 assert G==j['remaining']
 witnesses=json.loads((HERE/'final-witnesses.json').read_text())
 assert witnesses['gaps']==G and F(witnesses['epsilon'])==F(j['eps'])
 audit(HERE/'final-witnesses.json')
 print('Certified distance <= 1e-8 to L3 intersection M3 throughout [4.1,4.1699999].')
if __name__=='__main__':main()
