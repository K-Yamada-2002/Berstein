"""Uniform upper bound for ordinary Newhouse thickness on rooted short-rule tails.

For an extremal path whose next digit 3 follows a 1, test that digit 2
would also be legal. Then the endpoint-side bridge lies in the 3-child;
there is an actual digit 3/2 gap. Prefix Möbius distortion is accounted for
exactly. This does not preclude any arithmetic-sum interval.
"""
from fractions import Fraction as F
from itertools import product
from collections import deque
import json
A='123'
J=F(1,4),F(4,5)
assert all(J[0]<=1/(d+J[1])<=1/(d+J[0])<=J[1] for d in range(1,4))
assert 1/(3+J[0])<1/(2+J[1])<1/(2+J[0])<1/(1+J[1])
# Following 13 excludes digit 1, so the inner tail is in [5/19,4/9].
l=1/(3+1/(2+J[0]))
a=1/(3+1/(3+J[1]))
b=1/(2+J[1])
assert (l,a,b)==(F(9,31),F(19,62),F(5,14))
T=(a-l)/(b-a)*(1+b)/(1+l)
assert T==F(589,1760) and T*T<1
def verify(B):
 P={w[:i] for w in B for i in range(len(w))}
 def st(u):return max((p for p in P if u.endswith(p)),key=len)
 def followed(s,d):return not any((s+d).endswith(w)for w in B)
 Q=deque([('', '')]);seen=set(Q);edge={}
 while Q:
  s,c=Q.popleft();child={}
  for d in A:
   if not followed(s,d):continue
   key=(st(s+d),d);child[d]=key
   if key not in seen:seen.add(key);Q.append(key)
  assert child, (B,s,c)
  edge[s,c]=child
 # Every reachable finite prefix has an infinite legal completion.
 # Verify both alternating lexicographic orders (maximum/minimum in any prefix parity).
 maxn=0;bad=[];ex={}
 for start,p in product(sorted(seen),range(2)):
  s=start; checked=set();w=''
  while (s,p) not in checked:
   checked.add((s,p));z=edge[s];d=sorted(z)[0 if p==0 else -1]
   if s[1]=='1' and d=='3' and '2' in z:
    maxn=max(maxn,len(checked));ex[start,p]=w+'3';break
   w+=d;s=z[d];p=1-p
  else:bad.append([start,w])
 return dict(bans=B,states=len(seen),cases=2*len(seen),bad_count=len(bad),
    example_failure=bad[:2],maximum_steps_to_certified_extremal_cylinder=maxn,
    upper=str(T) if not bad else None)
R=[verify(B)for B in [('131',),('131','12121'),('131','21212'),('131','313'),
           ('131','323'),('131','333'),('131','12121','21212')]]
assert all(q['upper']==str(T)for q in R[:3])
print(json.dumps(R,indent=2))
