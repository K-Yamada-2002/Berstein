"""Confirm the 10–19 word-length plateau symbolically, not by decimals."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json,sys
p=Path(sys.argv[1]);J=[]
for k in range(10,20):
 j=json.loads((p/f'independent-{k}.json').read_text())
 for r in j['critical']:
  A=F(3);B={10:F(0),252590:F(0)}
  for z in (r['left'],r['right']):
   a,b,d,c=map(int,z['surd']);A+=F(a,c)
   test=[(e,isqrt(e*d))for e in B if isqrt(e*d)**2==e*d]
   assert len(test)==1
   e,m=test[0];B[e]+=F(b*m,c*e)
  assert A==F(5065748,2312583) and B=={10:F(-2,1677),252590:F(6,1379)}
 J.append(dict(length=k,states=j['states'],noncentral_edges=j['center_cases'],maximizers=len(j['critical']),exactly_B19_cap=True))
print(json.dumps(J,indent=2))
