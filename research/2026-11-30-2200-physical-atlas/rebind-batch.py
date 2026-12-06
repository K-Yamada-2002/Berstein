"""Repeat exact root binding after observed finite proof support losses."""
from pathlib import Path
import sys,json,subprocess,hashlib,os,time
d=Path(__file__).resolve().parent
seed,stem,cd,subset,cap=sys.argv[1:];cap=int(cap);cd=int(cd)
seed=Path(seed).resolve()
r0='11133/12132'
floor=os.environ.get('GRAFT_FLOOR','4.37332')
r1=r0+',11132/12133'
tools=d.parent/'num_20261128_2200'/'src'
a=d/'restore/research/2026-11-30-1500-two-root'
def run(*p,stdout=None,stderr=None):
 return subprocess.run([str(q)for q in p],stdout=stdout or subprocess.PIPE,stderr=stderr or subprocess.PIPE,text=True)
def rcheck(*p):
 r=run(*p)
 if r.returncode:raise RuntimeError(r.stderr+r.stdout)
 return json.loads(r.stdout)
def choose(seed,pref):
 l=rcheck(sys.executable,'-B',tools/'bind.py','candidate',seed,cd,floor,'4.37355',r0,pref+'-lo.json')
 u=rcheck(sys.executable,'-B',tools/'bind.py','candidate',seed,cd,'4.37354','4.3736768',r1,pref+'-hi.json')
 f=rcheck(sys.executable,'-B',a/'bind-union.py',seed,floor,'4.3736768',pref,pref+'-lo.json',pref+'-hi.json')
 return l,u,f
for m in range(cap):
 p=stem+'-'+str(m)
 l,u,f=choose(seed,p)
 print(json.dumps(dict(stage=m,bind=f,left_components=l['components'],right_components=u['components'],seed=hashlib.sha256(seed.read_bytes()).hexdigest())),flush=True)
 if not f['full']:break
 before=seed.read_bytes()
 flog=p+'.log';ferr=p+'.fail';dst=p+'.out.bin'
 with open(flog,'w')as log,open(ferr,'w')as err:
  rc=run('timeout',subset,d/'batch-rebind','candidate.dat',seed,p+'.demand.bin',7500,dst,'regular',stdout=log,stderr=err).returncode
 if rc not in (0,1,3,124):raise RuntimeError(f'checker failure {rc}: '+Path(ferr).read_text()[-1000:])
 print(json.dumps(dict(stage=m,rc=rc,log=Path(flog).read_text().splitlines()[-2:],fail=Path(ferr).read_text().splitlines()[-1:])),flush=True)
 if rc in (0,124):break
 seed=Path(dst+'.partial').resolve();after=seed.read_bytes();assert len(after)==len(before)
 loss=sum(before)-sum(after);assert loss>0
 print(json.dumps(dict(stage=m,loss=loss)),flush=True)
