"""Independent exact-Fraction check of the multiplicative width bound."""
from fractions import Fraction as F
from random import Random

def A(m,M,r,z):
    return (z-m)/(M-m)*(1+r*M)/(1+r*z)
def W(m,M,r,l,h):
    return A(m,M,r,h)-A(m,M,r,l)
def bounds(m,M,r0,r1,l,h):
    a,b=W(m,M,r0,l,h),W(m,M,r1,l,h)
    q=(r1-r0)**2/16
    return min(a,b),max(a,b)/(1-q),max(a,b)+q

m,M=F(1,4),F(3,4)
r0,r1=F(0),F(1,10)
t=F(81,164)
l=m+(M-m)*(t-F(1,200000))
h=m+(M-m)*(t+F(1,200000))
low,up,old=bounds(m,M,r0,r1,l,h)
actual=W(m,M,F(1,20),l,h)
assert low<=actual<=up<old
print("Narrow child: actual midpoint",float(actual),"multiplicative",float(up),"additive",float(old))
rng=Random(20261223)
for _ in range(50000):
    m,l,h,M=map(lambda x:F(x,100000),sorted(rng.sample(range(0,100001),4)))
    r0,r,r1=map(lambda x:F(x,100000),sorted(rng.sample(range(0,100001),3)))
    lo,hi,old=bounds(m,M,r0,r1,l,h)
    exact=W(m,M,r,l,h)
    assert lo<=exact<=hi
print("independent exact width enclosure tests",50000)
