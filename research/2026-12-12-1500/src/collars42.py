from pathlib import Path
from itertools import product
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
import json, subprocess as sp
D=Path.cwd();R=D/'replay/research'; G=R/'2026-12-06-r7-outward/src'; E=R/'2026-12-03-w13-closed/src/audit-split-physical.mjs'
bounds=['840499/200000','840501/200000']
def one(t):
 name,w,a,b=t
 path=D/'fresh42'/name
 root=a+'/'+b
 s=path/'refined'/f'{a}-{b}';s.mkdir(parents=True,exist_ok=True)
 def run(c,out):
  with (s/out).open('w')as f,(s/(out+'.err')).open('w')as e:
   return sp.run(c,cwd=path,stdout=f,stderr=e,timeout=45).returncode
 je=lambda p:json.loads((s/p).read_text())
 x=run(['python3',str(G/'outward-guard.py'),bounds[0],'12',root,w],'guard.json')
 er=dict(root=root,grammar=name,guard_code=x)
 if x or not je('guard.json').get('passed'):return er
 er['guard']=True
 er['guard_independent']=0==run(['node',str(G/'outward-guard.mjs'),bounds[0],'12',root,w],'other-guard.json')
 env=dict(__import__('os').environ,PREFER_BALANCE='1',MIN_DEMAND='1')
 fn=str(s/'entry.json')
 with (s/'find.json').open('w')as f,(s/'find.err').open('w')as e:
  y=sp.run(['python3',str(D/'new/entry-safe.py'),'candidate.dat','candidate.json',root,*bounds,'5','seed.bin',fn,'yes'],cwd=path,env=env,stdout=f,stderr=e,timeout=45).returncode
 er['entry_code']=y
 if y:return er
 er['chain']=je('entry.json')['chain']
 if er['chain']:
  er['physical']=0==run(['node',str(E),'candidate.dat','candidate.json','seed.bin',fn,*bounds,root],'entry.audit.json')
 return er
configs=[(n,w,a+f,b+g)for (n,w),(a,b),(f,g)in product([('B323','131,323'),('B313','131,313')],[('13','23')],product('123',repeat=2))]
with ThreadPoolExecutor(2) as p:
 for x in p.map(one,configs): print(json.dumps(x),flush=True)
