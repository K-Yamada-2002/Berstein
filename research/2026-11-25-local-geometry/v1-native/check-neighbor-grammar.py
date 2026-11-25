"""Verify the uniform background caps for the new small 1/3-neighbor grammars."""
from fractions import Fraction as F
from itertools import product
import json,sys
J=F('0.2637'),F('0.7914')
def cf(w,t):
 for d in w[::-1]:t=1/(int(d)+t)
 return t
def cap(w):return max(cf(w,t) for t in J)
rules=json.load(open(sys.argv[1]));assert set(rules)=={w[::-1] for w in rules}
rad=max(map(len,rules))-1
S='123'
assert all(J[0]<=cf(d,t)<=J[1] for d,t in product(S,J))
W=[(''.join(w),cap(''.join(w))) for w in product(S,repeat=rad)]
maxH,a,b=max((3+x+y,a,b) for a,x in W for b,y in W if not any(w in a[::-1]+'3'+b for w in rules))
assert maxH<F('4.0999')
print('length',2*rad+1,'maximum',float(maxH),str(maxH),a,b)
