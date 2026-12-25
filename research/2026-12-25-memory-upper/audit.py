#!/usr/bin/env python3
from fractions import Fraction as F
j0,j1=F(1,4),F(4,5)
def bound(r):
    a,b=0,1
    for _ in range(r): a,b=b,a+b
    return 2*(j1-j0)/((a*j0+b)*(a*j1+b))
for n in (10,20,40,80,120):
    eps=F(1,10**n)
    r=0
    while bound(r)>eps:r+=1
    assert bound(r)<=eps and (r==0 or bound(r-1)>eps)
    print(n,r,2*r+1)
