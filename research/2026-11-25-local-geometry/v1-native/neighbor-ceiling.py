"""Compile maximal local safe choices at a fixed radius, using minimal bad rectangles."""
from pathlib import Path
import sys,json
from functools import cache
from itertools import product
from fractions import Fraction as F
J=(F('0.2637'),F('0.7914'));cut=F('4.0999');D='123'
@cache
def cf(s,x):
 for d in s[::-1]:x=1/(int(d)+x)
 return x
@cache
def top(w):return max(cf(w,x) for x in J)
assert all(J[0]<=cf(d,x)<=J[1] for d,x in product(D,J))
assert 3+top('1')+top('3')<cut and 3+2*top('2')<cut
for n in map(int,sys.argv[1:]):
 @cache
 def mn(s):
  return min(top(s+''.join(x)) for x in product(D,repeat=n-len(s)))
 def safe(a,b):return 3+mn(a)+mn(b)<cut
 l=[c+''.join(w) for k in range(n) for w in product(D,repeat=k) for c in '1']
 r=[c+''.join(w) for k in range(n) for w in product(D,repeat=k) for c in '2']
 R=set(['131'])
 for a,b in product(l,r):
  if safe(a,b):continue
  if len(a)>1 and not safe(a[:-1],b):continue
  if len(b)>1 and not safe(a,b[:-1]):continue
  s=a[::-1]+'3'+b;R|={s,s[::-1]}
 full=set()
 for a,b in product([w for w in l if len(w)==n],[w for w in r if len(w)==n]):
  reject=any(a.startswith(x) and b.startswith(y) for z in R for j in range(1,len(z)-1)
            if z[j]=='3' for x,y in [(z[:j][::-1],z[j+1:])] if x[0]=='1' and y[0]=='2')
  assert reject==(not safe(a,b)),(a,b,reject)
  if not reject:full.add((a,b))
 P={s[:k] for s in R for k in range(len(s))}
 print(n,len(R),'rules;',len(P),'proper-prefix states;',len(full),'of',3**(2*n-2),'local 1/2 pairs allowed')
 Path(f'ceiling-r{n}.json').write_text(json.dumps(sorted(R))+'\n')
