"""Target only the exact remaining complement, but verify every accepted
leaf and the entire root complement with the original independent checker."""
import json,sys,subprocess,os
from fractions import Fraction as F
from tempfile import TemporaryDirectory
from pathlib import Path
from fine import HERE,BASE,R,E,SCOPE
from scan import ticks,complement,subtract,slength
def key(e):return e['mode'],*e['pair']
def choose(M,entries,used):
 score=[]
 for i,e in enumerate(entries):
  if key(e) in used:continue
  C=complement(e['gaps'],ticks(e['lo']),ticks(e['hi'],True))
  gain=slength(M)-slength(subtract(M,C))
  score.append((gain,i))
 return max(score,default=(0,-1))
def one(e,M,work):
 chart=work/'chart';c=R.Chart(tuple(e['bans']),24,64,'2.42',memory=1);c.write(chart,64)
 assert R.digest(chart)==e['chart_sha256'] and F(e['guard'])<F(e['lo'])-F(E)
 for v,s in zip(e['pair'],e['state']):assert c.index[c.key(tuple(map(int,v)))]==s
 for cmd in ([sys.executable,'-B','-S',R.guard/'finite-guard.py'],['node',R.guard/'check-directed.mjs']):
  result=json.loads(R.run([*cmd,str(F(e['guard'])),24,'/'.join(e['pair']),','.join(e['bans'])]))
  assert result['passed'] and result['root']==e['pair'] and result['bans']==e['bans'] and F(result['threshold'])==F(e['guard'])
 lo,hi=ticks(e['lo']),ticks(e['hi'],True)
 targets=[(max(a,lo),min(b,hi)) for a,b in M if max(a,lo)<min(b,hi)]
 assert targets
 (work/'targets').write_text(''.join(f'{a} {b}\n' for a,b in targets))
 a,b=e['pair'];s,t=e['state'];args=[s,a,t,b,e['lo'],e['hi'],E]
 tr=work/'trace';env=os.environ.copy();env.update(LEAVES=str(tr),TARGETS=str(work/'targets'))
 p=subprocess.run(list(map(str,[work/'target_net',chart,*args,300000000,10000])),capture_output=True,text=True,env=env)
 assert p.returncode in (0,2) and p.stdout.startswith('complete 1 '),(p.stderr,p.stdout[:1000])
 if tr.stat().st_size==0:
  tr.unlink();return None,M
 gs=work/'gaps';gs.write_text(''.join(x+'\n' for x in p.stdout.splitlines()[1:]))
 gaps=[tuple(map(int,l.split())) for l in gs.read_text().splitlines()]
 assert len(gaps)==int(p.stdout.split(' remaining ')[1].split()[0])
 v=R.run([work/'net_replay',chart,' '.join(e['bans']),*args,tr,*([gs] if gaps else [])])
 receipt={k:e[k] for k in ('mode','bans','chart_sha256','pair','state','lo','hi','guard')}
 receipt.update(eps=E,gaps=gaps,targets=targets,sha256=R.digest(tr),replay=v)
 tr.unlink()
 return receipt,subtract(M,complement(gaps,lo,hi))
def main():
 source=json.loads((HERE/'guarded-0.000001.json').read_text())
 initial=json.loads((HERE/'fine-manifest.json').read_text());assert len(initial['chosen'])==5
 M=initial['gaps'];used=set(map(key,initial['chosen']));done=[]
 with TemporaryDirectory(dir=HERE) as temp:
  work=Path(temp)
  R.run(['g++','-O3','-std=c++20',HERE/'target_net.cpp','-o',work/'target_net'])
  R.run(['g++','-O3','-std=c++20',BASE/'net_replay.cpp','-o',work/'net_replay'])
  for k in range(25):
   if not M or slength(M)<(1<<60)*2e-5:break
   gain,i=choose(M,source['chosen'],used)
   if not gain:break
   e=source['chosen'][i];used.add(key(e))
   print(k,key(e),'coarse predicted gain',gain/(1<<60),flush=True)
   rec,M=one(e,M,work)
   if rec:done.append(rec)
   print('residual',len(M),slength(M)/(1<<60),'max',max([b-a for a,b in M],default=0)/(1<<60),flush=True)
   (HERE/'fine-repair-manifest.json').write_text(json.dumps(dict(scope=SCOPE,eps=E,chosen=done,gaps=M),indent=2))
 print('FINAL',len(M),slength(M)/(1<<60),len(done),flush=True)
if __name__=='__main__':main()
