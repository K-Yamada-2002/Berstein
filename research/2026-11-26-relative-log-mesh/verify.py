"""Exact verification of the two binary return conjugacies and independent units."""
from fractions import Fraction as F
from math import gcd, isqrt
J=F(1,3),F(3,4);q=F(11,10)
P=('12221','1221122');Q=('22112','2212211')
def m(w):
 a,b,c,d=1,0,0,1
 for z in map(int,w):a,b,c,d=b,a+z*b,d,c+z*d
 return a,b,c,d
def prod(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def equivalent(a,b):return all(x*y==z*u for x,u in zip(a,b) for y,z in zip(b,a))
def cf(M,x):
 a,b,c,d=M;return (a*x+b)/(c*x+d)
def hull(M,z=J):return sorted(cf(M,x) for x in z)
for d in '12':
 assert J[0]<=hull(m(d))[0]<=hull(m(d))[1]<=J[1]
L,R,T,reflect=m('12'),m('21'),(-7,9,8,4),(-10,11,0,10)
assert equivalent(prod(R,T),prod(reflect,L))
for p,t in zip(P,Q):
 assert equivalent(prod(T,m(p)),prod(m(t),T))
 assert equivalent(prod(T,m(p+p)),prod(m(t+t),T))
 assert set(p+t)<=set('12')
 assert J[0]<=hull(m(p+p))[0]<=hull(m(p+p))[1]<=J[1]
assert hull(m(P[0]))[0]>hull(m(P[1]))[1] or hull(m(P[1]))[0]>hull(m(P[0]))[1]
for word,A,B,D in zip(P,(18,68),(5,5),(13,185)):
 a,b,c,d=m(word)
 assert min(a,b,c,d)>0 and a*d-b*c==-1 and a+d==2*A
 assert (a+d)**2+4==4*B**2*D and A*A-B*B*D==-1
 assert D>1 and all(D%(k*k) for k in range(2,isqrt(D)+1))
 assert 1+(a+d)**2==sum(prod(m(word),m(word))[i] for i in (0,3))-1
# Distinct squarefree radicals imply distinct quadratic fields.
assert isqrt(13*185)**2 != 13*185
print('exact two return pairs, separated fixed tails, units 18+5sqrt(13), 68+5sqrt(185)')
