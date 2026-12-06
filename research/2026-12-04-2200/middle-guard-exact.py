"""Exact checks behind shortened middle guards; no successor-closure claim."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
import json
M4=('1312','2131','1313','3131')
M6=tuple(sorted(M4+('11131','13111')))
M5=tuple(sorted(M4+('1113111',)))
A='123'; J=F(1,4),F(4,5)
assert all(J[0]<=1/(d+J[1])<=1/(d+J[0])<=J[1] for d in range(1,4))
def cf(w,x):
 for c in reversed(w):x=1/(int(c)+x)
 return x
def ok(w,B):return not any(b in w for b in B)
# If the displayed central 3 sits in 131, M4 forces each outward
# arm to start 11. M6 then forbids third digit 1 on either side.
# M5 only forbids third digit 1 on both sides simultaneously.
u=max(cf('11',1/(d+t)) for d in (2,3)for t in J)
v=max(cf('111',t)for t in J)
assert u==F(13,22) and v==F(9,14)
assert 3+2*u==F(46,11) and 3+u+v==F(326,77)<F('4.244')
# The other cases are compared by exact alternating cylinder order.
Z=10**60;G=isqrt(10*Z**2)
K=F(4*G,3*Z),F(4*(G+1),3*Z)
assert F(46,11)<K[0]<K[1]<F('4.244')
assert all(1/(d+J[0])<1/(d-1+J[1])for d in (2,3))
for B in (M4,M6,M5):
 for period in ('1323','2313'):
  p='3'+period*6
  assert ok(p,B)
  for i in range(1,len(p)):
   w=p[:i]
   if i==1:continue # first digit prescribed as 1 or 2
   for d in A:
    preferred=(d<p[i]) if i%2==1 else (d>p[i])
    if preferred:assert not ok(w+d,B),(B,period,w,d)
 D=('1323'*8)[::-1]+'3'+'2313'*8
 assert ok(D,B)
 for w in ('221131122','2211131122'):
  padded='2'*8+w+'2'*8
  if w=='221131122':assert ok(padded,B) and not ok(padded,('131',))
  if w=='2211131122':assert ok(padded,B)==(B in (M4,M5))
 # Reproducible word count from full short context, not quotient prefixes.
for b in M6:assert '131' in b
assert all(any(c in b for c in M6) for b in M5)
def tally(B):
 m=max(map(len,B))-1
 c={'':1}
 for _ in range(22):
  nxt=Counter()
  for p,k in c.items():
   for d in A:
    if ok(p+d,B):nxt[(p+d)[-m:]]+=k
  c=nxt
 return sum(c.values())
print(json.dumps(dict(background_cap_without_centered_131="4sqrt(10)/3",
 strict_inclusions=["avoid 131",M6,M5],
 count_at_22={','.join(B):tally(B) for B in [('131',),M6,M5]},
 guarded_centered131_caps={'M6':'46/11','M5':'326/77'}),indent=2))
