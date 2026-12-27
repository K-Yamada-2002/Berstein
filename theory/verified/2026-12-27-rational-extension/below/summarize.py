from collections import Counter,defaultdict
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json,sys
from verify import cf

def prime(n):return n>1 and all(n%k for k in range(2,isqrt(n)+1))
def cost(w,z):a,b=cf(w),cf(z);return (a[2]+a[3])*(b[2]+b[3])
rows=[l.split() for l in Path(sys.argv[1]).read_text().splitlines()]
qs={Q(x[0]):x for x in rows}; assert len(qs)==len(rows)
summary={}
for name,x in [('4.1',Q('4.1')),('4.2',Q('4.2')),('frontier',Q('4.3118015905031683182196874739754'))]:
 for side in ['below','above']:
  eligible=[q for q in qs if (q<x if side=='below' else q>x)]
  if not eligible:continue
  q=min(eligible,key=lambda q:abs(q-x));r=qs[q]
  summary[name+' '+side]=dict(q=str(q),distance=str(abs(q-x)),kind=r[1],stem_lengths=list(map(len,r[2:4])),return_lengths=list(map(len,r[4:])),denominator_product=cost(r[4],r[6]))
counts=defaultdict(Counter)
for r in rows:
 n=Q(r[0]).denominator; counts['prime' if prime(n) else 'composite'][r[1]]+=1
print(json.dumps(dict(rows=len(rows),by_denominator_type=counts,over_2_50=sum(cost(r[4],r[6])>=2**50 for r in rows),max_word=max(len(s) for r in rows for s in r[2:]),max_stem=max(len(s) for r in rows for s in r[2:4]),near_targets=summary),indent=2))
