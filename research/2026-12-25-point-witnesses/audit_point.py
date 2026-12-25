"""Independent exact point proof by isolated eventually-2 defect.
Repeat the finite defect separated by growing all-2 runs for L.
No forbidden-language lemma or continuous interval claim required."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json,sys
for name in sys.argv[1:]:
 p=Path(name);src=json.loads((p/'point.json').read_text())
 u,v=[z[:-3] for z in src['tails']];assert src['tails']==[u+'(2)',v+'(2)']
 defect=u[::-1]+'3'+v;center=len(u)
 # [0;overline 2] = sqrt(2)-1. Evaluate outer prefixes by iterated
 # exact inversion in Q(sqrt(2)), independent of matrix discovery.
 def cf(w):
  a,b=F(-1),F(1)
  for d in map(int,w[::-1]):
   A=a+d;den=A*A-2*b*b;assert den
   a,b=A/den,-b/den
  return a,b
 Q=10**60;s=isqrt(2*Q*Q);S=(F(s,Q),F(s+1,Q))
 def bound(a,b):
  return sorted(a+b*x for x in S)
 marks=[]
 for i,d in enumerate(defect):
  if d!='3':continue
  a,b=cf(defect[:i][::-1]);c,e=cf(defect[i+1:]);r=a+c+3;t=b+e
  l,h=bound(r,t);marks.append(dict(i=i,central=i==center,radical=[str(r),str(t)],enclosure=[str(l),str(h)]))
 root=next(z for z in marks if z['central']);assert root['radical']==src['radical'];lo,hi=map(F,root['enclosure']);a,b=map(F,src['root_band']);assert a<lo<hi<b and lo>4
 other=[F(m['enclosure'][1])for m in marks if not m['central']]
 assert all(x<F(4)<lo for x in other)
 print(json.dumps(dict(language=name,defect=defect,center=center,root=root,noncentral_max_upper=str(max([F(4),*other])),marks=marks,
    theorem='exact radical is an element of M via isolated defect, L via growing 2-separated repeats; center 1 and 2 heights <4; no interval claimed'),indent=2))
