#!/usr/bin/env python3
"""Compare a recurrent-cap bracket with the previously certified fixed-entry hole."""
from fractions import Fraction as F
from math import isqrt
from decimal import Decimal,getcontext
import json,sys
getcontext().prec=60
r=json.load(open(sys.argv[1]));assert r['point']=='4.2708151702061505' and r['spectrum']=='L'
S=10**60
def sqrtbounds(n):
 a=isqrt(n*S*S);return F(a,S),F(a+1,S)
d10=sqrtbounds(10);d437=sqrtbounds(437)
alo=(F(2606644)-1804*d10[1])/609003;ahi=(F(2606644)-1804*d10[0])/609003
blo=F(305667,78514)+F(2,37)*d10[0]+F(21,2122)*d437[0]
l,u=F(r['cap_lo']),F(r['cap_hi'])
assert ahi<F(r['point'])<l<u<blo
assert u-alo<F(23,10**11)
D=lambda x: str(Decimal(x.numerator)/Decimal(x.denominator))
out=dict(a_lo=str(alo),a_hi=str(ahi),b9_lo=str(blo),spectral_lo=str(l),spectral_hi=str(u),distance_lo=D(l-ahi),distance_hi=D(u-alo),distance_bound="23/100000000000",proven=True)
print(json.dumps(out,indent=2))
