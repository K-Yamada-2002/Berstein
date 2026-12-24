"""Explicit W17 but not W9 witness at the exact height 4.1."""
from fractions import Fraction as F
from functools import reduce
import json
R=json.load(open("safe-rule-5-8.json"))
A,B="12123121231211","2123313312111"
L="12123121231211221111213"
H="2123313312111122112132"
U="3133211111211213212132121111111213"
V="1213212111111121331332111112112132"
T=(-10,11,0,10); I=(1,0,0,1)
J=(F(2637,10000),F(3957,5000))
def m(x,y):
 a,b,c,d=x;e,f,g,h=y
 return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def cf(w):return reduce(m,((0,1,1,int(x)) for x in w),I)
def inv(x):
 a,b,c,d=x
 return (d,-b,-c,a)
def app(x,y):
 a,b,c,d=x
 return (a*y+b)/(c*y+d)
def same(x,y):
 j=next(k for k,t in enumerate(y) if t)
 return x[j]!=0 and all(a*y[j]==b*x[j] for a,b in zip(x,y))
G=m(m(inv(cf(H)),T),cf(L))
assert same(G,(19,-2,-7,6))
assert same(m(cf(V),G),m(G,cf(U)))
# Finite enclosure for x=[0;overline(U)], away from the pole. The
# conjugate G(x) lies in J, and hence is the positive fixed point of M_V.
K=[app(cf(U),t) for t in J]
assert all(-7*x+6>0 for x in K)
assert all(J[0]<=app(G,x)<=J[1] for x in K)
assert L.startswith(A) and H.startswith(B)
for w,p,z in [(L,A,U),(H,B,V)]:
 s=w[len(p)-max(map(len,R))+1:]+z*2
 assert not any(r in s for r in R)
assert "12132" in H[len(B)-4:] or "23121" in H[len(B)-4:]
# audit-guard.py checks the accompanying fixed-core and all bulk caps.
print("Exact 4.1; legal under W17, violates W9 in the variable continuation.")
