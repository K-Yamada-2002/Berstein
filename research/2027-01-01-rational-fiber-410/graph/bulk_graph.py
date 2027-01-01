from pathlib import Path
import subprocess,json,sys,os
root=Path.cwd();d=root/'bulk';d.mkdir(exist_ok=True)
for w in sorted(root.parent.glob('bulk/*/accepted.json'),key=lambda p:int(p.parent.name)):
 p=w.parent.name;g=d/p;g.mkdir(exist_ok=True);x=json.load(open(w));u,v=(w.parent/'base-prefix.txt').read_text().split();base=g/'base.json';base.write_text(json.dumps({'t':x['t'],'prefix':[u,v]},indent=2)+'\n');core=w.parent/'core0.txt'
 with (g/'pressure.log').open('w')as log:r=subprocess.run(['python3',str(root/'graph_pressure.py'),str(core),str(g/'p'),'1/4','2/9','1/5','2/11','1/6','1/7','1/8'],stdout=log,stderr=subprocess.STDOUT,env={**os.environ,'OPENBLAS_NUM_THREADS':'1'},timeout=60)
 from fractions import Fraction as F
 certs=sorted(g.glob('p-*.json'),key=lambda p:F(json.load(open(p))['s']),reverse=True)
 if not certs:print('NO',x['t'],flush=True);continue
 for cert in certs:
  with (g/'audit.json').open('w')as log:r=subprocess.run(['python3','-BS',str(root/'audit_core.py'),str(base),str(core),str(cert)],stdout=log,stderr=subprocess.STDOUT,timeout=30)
  if r.returncode==0:
   a=json.load(open(g/'audit.json'));print('PASS',x['t'],a['s'],a['states'],a['compressed_nodes'],flush=True);cert.rename(g/'accepted.json')
   for q in g.glob('p-*.json'):q.unlink()
   break
 else:print('FAIL audit',x['t'],flush=True)
