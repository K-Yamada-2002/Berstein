from itertools import product
from math import sqrt
import json
from fractions import Fraction as F
from time import monotonic
U=sqrt(2)-1
def cf(ds):
    a=U
    for d in reversed(ds): a=1/(d+a)
    return a
# Precompute suffixes; positive correction for all later steps.
words=[]
for n in range(0,8):
  for w in product((1,2,3),repeat=n):
    s=(3,)+w
    words.append((s,[cf(s[i+1:]) for i in range(len(s))]))
words.sort(key=lambda x: -x[1][0])
def best(t,q,l,h,sign):
  for s,zs in words:
    lo,hi=l,h;den=q
    ok=True
    for j,d in enumerate(s):
      A=d+hi+zs[j]
      correction=1/den**2 if j or sign==1 else -1/den**2
      if A*A-t*A+correction>=-1e-8:
        ok=False; break
      den*=d+lo
      lo,hi=1/(d+hi),1/(d+lo)
    if ok:
      return ''.join(str(x) for x in s[1:]),1/(3+l+zs[0])
  raise ValueError((t,q,l,h,sign))
def run(T):
 t=T/1000; rows=[]
 for q, l,h in [(1,0,0),(2,.5,.5),(3,1/3,1/3)]+[(4,i/1000,(i+1)/1000) for i in range(210,500)]:
   w,D=best(t,q,l,h,1); v,E=best(t,q,1-h,1-l,1 if q!=1 else -1)
   rows.append([q,str(F(l).limit_denominator(1000)),str(F(h).limit_denominator(1000)),w,v,D+E,D,E])
 print(t,'worst q>=4',max(r[5] for r in rows[3:]),'all',rows[:3], flush=True)
 return rows
if __name__=='__main__':
 start=monotonic()
 data={str(t):run(t) for t in (4100,4200,4300,4310)}
 open('tables.json','w').write(json.dumps(data,indent=2))
 print('elapsed',monotonic()-start)
