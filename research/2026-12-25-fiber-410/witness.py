#!/usr/bin/env python3
"""Exact Q(sqrt(185)) audit of an explicit marked 4.1 witness."""
from fractions import Fraction as F
import json
D=185
def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):return x[0]*y[0]+D*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def inv(x):
    a,b=x;d=a*a-D*b*b
    assert d!=0
    return a/d,-b/d
def apply(w,x):
    for k in w[::-1]:x=inv(add((F(int(k)),F(0)),x))
    return x
def bounds(x):
    a,b=x
    zz=[a+b*F(13),a+b*F(14)]
    return min(zz),max(zz)
assert 13*13<D<14*14
u,v='121221122122','212212211221';a,b='1122122','2211221'
X=(F(-41,46),F(5,46));Y=(F(-1,2),F(5,74))
# Positive fixed points, hence unique infinite periodic CF tails.
assert all(0<bounds(z)[0]<=bounds(z)[1]<1 for z in (X,Y))
assert apply(a,X)==X and apply(b,Y)==Y
x=apply(u,X);y=apply(v,Y)
assert x==(F(1,20),F(1,20))
assert y==(F(21,20),F(-1,20))
assert add(x,y)==(F(11,10),F(0))
assert set(u+v+a+b)<={'1','2'}
print(json.dumps(dict(left_stem=u,left_period=a,right_stem=v,right_period=b,left=[str(z) for z in x],right=[str(z) for z in y],sum=str(add(x,y)[0]),height='41/10'),indent=2))
