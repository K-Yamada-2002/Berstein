"""Exact pressure bounds for the complete binary projection of the 4.1 fiber."""
from itertools import product
from fractions import Fraction as Q
import math

A=['12221','1221122','122111112','122111212']
assert all(a==b or not a.startswith(b) for a in A for b in A)
s=10**12
def pressure(n,p,q,endpoint):
    N,D=endpoint.numerator,endpoint.denominator
    target=s**q*D**(2*p)
    acc=0
    for batch in product(A,repeat=n):
        c,d=0,1
        for a in ''.join(batch):c,d=d,c+int(a)*d
        den=N*c+D*d
        W=den**(2*p)
        guess=math.floor(s*math.exp((2*p/q)*(math.log(D)-math.log(den))))
        # Float proposes only, every inequality checked with exact integers.
        while guess**q*W>target:guess-=1
        while (guess+1)**q*W<=target:guess+=1
        assert guess**q*W<=target<(guess+1)**q*W
        acc+=guess
    return acc
a=pressure(5,55,384,Q(3,4))
b=pressure(6,16,111,Q(1,3))
assert a>s and b+4**6<s
print("lower",55,384,a,s,"words",4**5)
print("upper",16,111,b+4**6,s,"words",4**6)
