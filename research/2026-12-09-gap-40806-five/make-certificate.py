"""Finder only; all produced data are recomputed or verified by independent programs."""
import json
from pathlib import Path
from core import *

def strict_member(A):
 mlo=endpoint_hull(A)[0]
 # Provide concise reason on failure without exposing the finder as an auditor.
 try:
  prove_realization(A,mlo)
 except AssertionError:
  return False
 return True

res=[]
for p in sorted(Path('.').glob('g*.wide.json')):
 x=json.loads(p.read_text()); sides=[]; fail=[]
 for key,sgn in [('left',True),('right',False)]:
  s=x[key]
  if not s['top'] or s['counts'][-1]<1:
   fail.append(key+' incomplete'); continue
  A=s['top'][0][-1]
  lo,hi=map(Q,s['collar'])
  mlo,mhi=endpoint_hull(A)
  if not lo<mlo<=mhi<hi:
   fail.append(key+' outside collar');continue
  if not strict_member(A):
   fail.append(key+' guard or seam');continue
  B=necessary_bans(hi)
  sides.append(dict(collar=s['collar'],arms=A,bans=sorted(B)))
 if len(sides)==2:
  res.append(dict(name=x['name'],left=sides[0],right=sides[1]))
 print(x['name'],fail)
Path('certificate.json').write_text(json.dumps(res,indent=2)+'\n')
