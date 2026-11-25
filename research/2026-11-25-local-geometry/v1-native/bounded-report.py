"""Summarize the last complete round, not the currently executing pass."""
from pathlib import Path
import json,hashlib
from fractions import Fraction as F
C=[
 ('w8','w8-run.log','w8-study.json'),
 ('w8-d5','w8-d5-run.log','w8-d5-study.json'),
 ('tuned-w8','tuned-w8-run.log','tuned-w8-study.json'),
 ('w17','w17-run.log','w17-study.json'),
 ('w17-ratio','w17-ratio-run.log','w17-ratio-study.json'),
 ('near-safe-low','near-safe-low-rescan.log','near-safe-low-rescan.json'),
 ('near-safe-expanded','near-safe-expanded-run.log','near-safe-expanded-study.json')]
for case,f,out in C:
 p=Path(out+'.checkpoint.bin')
 if not p.is_file():continue
 log=[json.loads(x) for x in Path(f).read_text().splitlines() if x.startswith('{')]
 d=p.read_bytes()
 row=dict(case=case,last=log[-1]['round'],alive=log[-1]['alive'],
     elapsed_to_last_round=log[-1]['seconds'],mask_sha256=hashlib.sha256(d).hexdigest())
 assert sum(d)==row['alive'], 'mask/log changed during read; rerun after completion'
 row['actual_q_candidate_bits']=[]
 if case.endswith('-ratio'):
  a=json.load(open(case+'.json'));orig=json.load(open('w17.json'))
  n=a['width'];T=a['types'];K=len(a['cuts'])-1
  roots=a['roots'];W=orig['root']
 else:
  a=json.load(open(case+'.json'));n=a['width'];T=a['grid'];N=len(a['geometry']);K=2*n+1
  W=a['root'];roots=[]
  for r in W:
   if not r:
    roots.append([]);continue
   g=r['geom'];i,j=divmod(g,N)
   roots.append([(g,k,k) for k in r['bins']]+[(j*N+i,-1-k,-1-k) for k in r['bins']])
 for r,geom in zip(W,roots):
  if not r:continue
  l,h=F(str(r['lower'][0])),F(str(r['upper'][1]))
  y=(F('4.1')-l)/(h-l)
  if not 0<=y<=1:continue
  wanted=[0]+[i+1 for i in range(T-1) if F(i,T)<=y<=F(i+2,T)]
  for g,b,_ in geom:
   address=(g*K+b+n)*T
   row['actual_q_candidate_bits'].append([g,b,[t for t in wanted if d[address+t]]])
 print(json.dumps(row))
