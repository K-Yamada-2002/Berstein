"""Exact lower pressure certificate dim_H K({1,2})>1/2."""
from fractions import Fraction as F
from itertools import product
Q=10**12
row=[(0,1)]
for _ in range(3):
 row=[(d,c+k*d) for c,d in row for k in (1,2)]
score=sum(Q*10000//(d*10000+c*7914) for c,d in row)
assert score==1019611636484>Q
# Independently compose the three digit matrices from the left.
direct=[]
for w in product((1,2),repeat=3):
 a,b,c,d=1,0,0,1
 for k in reversed(w):a,b,c,d=c,d,a+k*c,b+k*d
 direct.append((c,d))
assert sorted(direct)==sorted(row)
value=sum(1/(d+c*F('0.7914')) for c,d in direct)
assert value>F(score,Q)>1
print(len(row),score,Q,str(value))
