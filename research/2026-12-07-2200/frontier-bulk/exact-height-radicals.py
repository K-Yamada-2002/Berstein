"""Symbolic identification of eventually periodic CFs in quadratic fields."""
from fractions import Fraction as F
from math import isqrt,gcd
import json,sys
def mat(s):
 a,b,c,d=1,0,0,1
 for z in map(int,s):a,b,c,d=b,a+z*b,d,c+z*d
 return a,b,c,d
def quadratic(r):
 p,k=r;a,b,c,d=mat(k)
 D=(d-a)**2+4*b*c
 a0=F(a-d,2*c);b0=F(1,2*c)
 # Normalize square-free radicand. Factor by trial division, efficient
 # for these small period matrices (test words under 24 digits).
 n=D; m=2; flag=0;o=1;u=1
 while m*m<=n:
  e=0
  while n%m==0:n//=m;e+=1
  if e:
   u*=m**(e//2)
   if e%2:o*=m
  m+=1 if m==2 else 2
 if n>1:o*=n
 D=o;b0*=u
 a,b,c,d=mat(p);A=a*a0+b;B=a*b0;C=c*a0+d;E=c*b0
 den=C*C-E*E*D
 assert den
 return (A*C-B*E*D)/den,(B*C-A*E)/den,D
def mark(r):
 a,b,D=quadratic(r['left']);c,d,E=quadratic(r['right'])
 assert D>1 and E>1
 x={D:b};x[E]=x.get(E,F(0))+d
 return a+c+3,x
for f in sys.argv[1:]:
 z=json.load(open(f))
 for r in z['critical']:
  v,h=mark(r)
  lo=hi=v
  for D,b in h.items():
   T=10**85;n=isqrt(T*T*D)
   a,c=F(n,T),F(n+1,T)
   if b<0:a,c=c,a
   lo+=b*a;hi+=b*c
  assert F(z['lower'])<=lo<=hi<=F(z['upper'])
  print(json.dumps(dict(path=f,edge=r['edge'],rational=str(v),irrational=[[str(b),D]for D,b in sorted(h.items())],checked=True)))
