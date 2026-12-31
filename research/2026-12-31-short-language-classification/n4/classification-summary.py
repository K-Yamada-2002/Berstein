import json,hashlib
from pathlib import Path
from fractions import Fraction as F
out=[]
for cap in ('4.1','4.15','4.2','4.25','4.3'):
 for n in (3,4):
  R=4 if cap=='4.2' else 5
  z=json.load(open(f'constraints-{n}-{R}-{cap}.json'));a=json.load(open(f'maximal-{n}-{R}-{cap}.json'))
  row=dict(cap=cap,n=n,R=R,unsafe_windows=z['unsafe_windows'],minimum_clauses=len(z['constraints']),minimal_masks=len(z['masks']),maximal=[])
  for x in a:
   assert x['safe'] and F(x['high'])<=F(cap)
   m=x['mask'];rn=sorted(w for w in x['bans']if w<=w[::-1]);
   row['maximal'].append(dict(mask=m,nblocks=x['live'],states=x['states'],bans_reversal_reps=rn,lo=x.get('lower'),hi=x['high']))
  out.append(row)
print(json.dumps(out,indent=2))
