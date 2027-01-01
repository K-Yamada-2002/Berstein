from itertools import product
from math import gcd,isqrt,prod
from fractions import Fraction as F
import json
R=json.load(open('period-budget.json'))
def disc(w):
 # Independent direct root polynomial by Möbius coefficient extraction.
 # Trace invariant gives discriminant of fixed-point polynomial before gcd reduction.
 a,b,c,d=1,0,0,1
 for k in reversed(w):a,b,c,d=c,d,a+k*c,b+k*d
 # f_w(x)=(ax+b)/(cx+d): primitive polynomial c x²+(d-a)x-b.
 g=gcd(gcd(c-b,c),d-a)
 assert abs(a*d-b*c)==1
 return ((a+d)**2-4*(a*d-b*c))//g**2
def split(D,p):
 e=0
 while D%p==0:D//=p;e+=1
 if e%2:return False,e
 if p==2:return D%8==1,e
 return any(x*x%p==D%p for x in range(1,p)),e
out=[]
Ds=set();rows={x['period_budget']:x for x in R}
for l in range(1,max(rows)+1):
 for w in product(range(1,4),repeat=l):Ds.add(disc(w))
 if l not in rows:continue
 r=rows[l];t=F(r['t']);assert F('4.311350055452570359')<t<F('4.4')
 n=t.denominator;assert n==prod(p**e for p,e,_,_ in r['choices'])
 assert len(Ds)==r['discriminants']
 seen=set();mx=[]
 for p,e,oldmax,oldnew in r['choices']:
  vals=[(D,split(D,p)) for D in Ds]
  bad={D for D,(sp,v) in vals if not sp}
  v=max(v for D,(sp,v) in vals if not sp)
  assert v==oldmax and v<2*e and len(bad-seen)==oldnew
  seen|=bad;mx.append(v)
 assert seen==Ds
 out.append(dict(t=str(t),P=l,distinct_discriminants=len(Ds),n=n,non_split_max_valuations=mx))
# separate 4.1001: test all pairs of period <= 4, even without height bans.
D4={disc(w)for l in range(1,5)for w in product(range(1,4),repeat=l)}
compat=[]
for a in D4:
 for b in D4:
  if isqrt(a*b)**2!=a*b:continue
  if any(not split(a,p)[0] and max(split(a,p)[1],split(b,p)[1])<8 for p in (2,5)):continue
  compat.append((a,b))
assert not compat
print(json.dumps(dict(period_budgets=out,exact_41001_period_le4_pairs=0,exact_41001_discriminants=len(D4)),indent=2))
