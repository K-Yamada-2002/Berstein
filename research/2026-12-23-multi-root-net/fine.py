"""Independent raw-language replay of a chosen set of guarded nets.
Regenerates all finite leaves and verifies the complete complement.
The actual proof adds verified all-2 witnesses for the residual windows."""
import json,subprocess,sys,os
from pathlib import Path
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
HERE=Path(__file__).resolve().parent
BASE=HERE.parent/'2026-12-22-cp26-net'
sys.path.insert(0,str(BASE));import replay as R
from scan import subtract,complement,ticks
SCOPE=['4.1','4.1699999']
KEYS=[(1,['21','1212']),(8,['22','122']),(16,['11','11']),(24,['11','11']),(26,['11','11'])]
E='0.00000001'
def one(pair,work):
 i,e=pair
 w=work/str(i);w.mkdir()
 c=R.Chart(tuple(e['bans']),24,64,'2.42',memory=1)
 chart=w/'chart';c.write(chart,64)
 assert R.digest(chart)==e['chart_sha256']
 for v,s in zip(e['pair'],e['state']):assert c.index[c.key(tuple(map(int,v)))]==s
 # Original independent routines consume the directed guard data.
 assert F(e['guard'])<F(e['lo'])-F(E)
 for cmd in ([sys.executable,'-B','-S',R.guard/'finite-guard.py'],['node',R.guard/'check-directed.mjs']):
  result=json.loads(R.run([*cmd,str(F(e['guard'])),24,'/'.join(e['pair']),','.join(e['bans'])]))
  assert result['passed'] and result['root']==e['pair'] and result['bans']==e['bans'] and F(result['threshold'])==F(e['guard'])
 a,b=e['pair'];s,t=e['state'];args=[s,a,t,b,e['lo'],e['hi'],E]
 tr=w/'trace';env=os.environ.copy();env['LEAVES']=str(tr)
 p=subprocess.run(list(map(str,[work/'net',chart,*args,300000000,10000])),capture_output=True,text=True,env=env)
 assert p.returncode in (0,2) and p.stdout.startswith('complete 1 '),(p.stderr,p.stdout[:1000])
 gs=w/'gaps';gs.write_text(''.join(x+'\n' for x in p.stdout.splitlines()[1:]))
 gaps=[tuple(map(int,l.split())) for l in gs.read_text().splitlines()]
 assert len(gaps)==int(p.stdout.split(' remaining ')[1].split()[0])
 v=R.run([work/'net_replay',chart,' '.join(e['bans']),*args,tr,*([gs] if gaps else [])])
 receipt={k:e[k] for k in ('mode','bans','chart_sha256','pair','state','lo','hi','guard')}
 receipt.update(eps=E,gaps=gaps,sha256=R.digest(tr),replay=v)
 tr.unlink()
 print(i,receipt['pair'],e['lo'],e['hi'],'gaps',len(gaps),v.strip().splitlines()[-1],flush=True)
 return i,receipt
def main():
 source=json.loads((HERE/'guarded-coarse-4.1.json').read_text())
 chosen=[next(e for e in source['chosen'] if (e['mode'],e['pair'])==key) for key in KEYS]
 M=[(ticks(SCOPE[0]),ticks(SCOPE[1],True))];done={}
 with TemporaryDirectory(dir=HERE) as temp:
  work=Path(temp)
  for n in ('net','net_replay'):R.run(['g++','-O3','-std=c++20',BASE/(n+'.cpp'),'-o',work/n])
  with ThreadPoolExecutor(max_workers=2) as ex:
   for i,e in ex.map(lambda p:one(p,work),enumerate(chosen)):
    done[i]=e
    M=subtract(M,complement(e['gaps'],ticks(e['lo']),ticks(e['hi'],True)))
    print('residual',len(M),sum(b-a for a,b in M)/(1<<60),flush=True)
    (HERE/'fine-manifest.json').write_text(json.dumps(dict(scope=SCOPE,eps=E,chosen=list(done.values()),gaps=M),indent=2))
 print('DONE',len(done),'residual windows',len(M))
if __name__=='__main__':main()
