"""Check genuinely irrational heights of the radius-seven net in Q(sqrt(2))."""
from fractions import Fraction as F
import json,sys
from math import isqrt
def reciprocal_fold(w):
 a,b=F(-1),F(1) # sqrt(2)-1
 for d in reversed(w):
  a+=int(d);den=a*a-2*b*b;assert den
  a,b=a/den,-b/den
 return a,b
N=int(sys.argv[1]);n=irr=0
for line in open(sys.argv[2]):
 r=json.loads(line);assert r['i']==n
 a,b=reciprocal_fold(r['left']);c,d=reciprocal_fold(r['right'])
 irr+=b+d!=0;n+=1
assert n==N
# Every nonzero sqrt(2) coefficient makes the exact height irrational.
assert irr==N
print(json.dumps(dict(witnesses=n,irrational=irr,field='Q(sqrt(2))')))
