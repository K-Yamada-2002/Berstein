#!/usr/bin/env python3
"""Independent exact CF identities and Bernoulli weights for protected 4.1 return code."""
from fractions import Fraction as F
import json
P=('12221','1221122','122111112','122111212')
Q=('22112','2212211','221211111','221212111')
def mul(A,B):
    a,b,c,d=A; e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mat(w):
    A=(1,0,0,1)
    for k in w:
        A=mul(A,(0,1,1,int(k)))
    return A
def proportional(A,B):
    assert any(A) and any(B)
    return all(x*y1==y*x1 for x,y in zip(A,B) for x1,y1 in zip(A,B))
T=(-7,9,8,4)
D=(-10,11,0,10)
assert proportional(mul(D,mat('12')),mul(mat('21'),T))
assert all(proportional(mul(T,mat(p)),mul(mat(q),T)) for p,q in zip(P,Q))
for code in (P,Q):
    assert all(not q.startswith(p) for p in code for q in code if q!=p)
J=(F(1,3),F(3,4))
def act(A,x):
    a,b,c,d=A
    return (a*x+b)/(c*x+d)
for d in '12':
    lo,hi=sorted(act(mat(d),x) for x in J)
    assert J[0]<=lo<hi<=J[1]
margins=[]
for p in P:
    A=mat(p)
    lo,hi=sorted(act(A,x) for x in J)
    margins.append((lo,hi))
for i,(l,h) in enumerate(margins):
    for j,(L,H) in enumerate(margins):
        if i!=j:assert h<L or H<l
# s=7/50, minimum derivative powers = (c*3/4+d)^(-7/25)
# Round down independently to millionths via exact 25th powers.
S=10**6
weights=[]
for p in P:
    a,b,c,d=mat(p)
    base=1/(c*J[1]+d)
    power=base**7
    lo,hi=0,S+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**25*power.denominator<=S**25*power.numerator:lo=mid
        else:hi=mid
    assert lo**25*power.denominator<=S**25*power.numerator<(lo+1)**25*power.denominator
    weights.append(lo)
assert sum(weights)>S
print(json.dumps(dict(left=list(P),right=list(Q),scale=S,rounded_lower_weights=weights,
    lower_sum=sum(weights), exponent='7/50'),indent=2))
