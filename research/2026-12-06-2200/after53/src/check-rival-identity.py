"""Deterministic independent exact comparison with literal shifted CFs."""
from fractions import Fraction as F
from itertools import product
import json
def t(w,x):
 for d in w[::-1]:x=1/(int(d)+x)
 return x
def move(w,x,y):
 if not w:return 3+x+y
 j=len(w);r=w[-1];rest=w[:-1]
 f=F(r)+y
 # The forward and backward arms are recomputed at the actual j-shift.
 q=3+t(w,y)+x
 shifted=f+t(rest[::-1]+'3',x)
 # p/q is [3; rest], via an independent elementary continuant recurrence.
 P,P0,Q,Q0=3,1,1,0
 for d in map(int,rest):P,P0,Q,Q0=d*P+P0,P,d*Q+Q0,Q
 A=(Q*x+P)*abs(Q*(3+t(w,y))-P)
 assert shifted==q/A
 return q,shifted
count=0;bigger=0;equal=0
for n in range(1,7):
 for w in map(''.join,product('123',repeat=n)):
  for x,y in product([F(1,4),F(2,5),F(5,8),F(4,5)],repeat=2):
   z,q=move(w,x,y)
   bigger+=q>z;equal+=q==z;count+=1
print(json.dumps(dict(exact_shifted_arithmetic=True,comparisons=count,rival_larger=bigger,equal=equal)))
