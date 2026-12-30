"""Alternative convex cone with a shorter finite determinant range and a symmetric explicit identity neighborhood."""
from fractions import Fraction as F
from itertools import product
import json
D=json.load(open('source/ordinary.json'));U=D['unit'];R=D['radii'];cuts=D['cuts'];C=D['charts'][3]
assert cuts[-1]*2==U
def coeff(a,b,c,d):
 e,f,g,h=C
 r,s,t,k=a*h-b*g,b*e-a*f,c*h-d*g,d*e-c*f
 return e*r+f*t,g*s+h*k,g*r+h*t,-e*s-f*k
def check(A,B,C):
 out=[]
 for e,b,c in product(A,B,C):
  p,q,g,z=coeff(1+e,b,c,1-e);S=p+q;assert S>0
  margins=(min(p,q)*U-cuts[10]*S,R[3]*S-U*abs(g),4*S-16*abs(z)-abs(g))
  assert all(v>0 for v in margins)
  out.append([str(x) for x in (e,b,c,*margins)])
 return out
# This is the normalized primitive representative 2M/s; at s>=284 the
# square-root bounds decrease, and sqrt(568)<24.
assert 24**2>568;v=F(25,284);w=F(2,284)
cases=check((F(0),-v),(-v,v),(F(0),w))
assert 4*20022<283**2<4*20023
# A trace-two identity neighborhood of norm <.043, all signs.
r=F(43,1000);sym=check((-r,r),(-r,r),(-r,r))
print(json.dumps(dict(first_determinant_covered=20023,finite_prefix_length=20022,asymmetric_vertices=cases,symmetric_cube_radius=str(r),symmetric_vertices=sym),indent=2))
