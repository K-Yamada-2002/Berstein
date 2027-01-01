from fractions import Fraction as F
from math import gcd
import json
from pathlib import Path
R=Path(__file__).resolve().parent.parent
M=json.load(open(R/'mesh/manifest.json'));lo,hi=F('4.1'),F('4.102');A=set()
for q in range(1,221):
 for p in range((lo*q).numerator//(lo*q).denominator,1+int(hi*q)):
  if gcd(p,q)==1 and lo<=F(p,q)<=hi:A.add(F(p,q))
assert A==set(map(F,M['known_rationals'])) and len(A)==30
print(json.dumps({'target_window':[str(lo),str(hi)],'denominator_max':220,'reduced_rational_count':len(A),'all_levels':list(map(str,sorted(A)))},indent=2))
