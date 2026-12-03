"""Exact partial-fraction rational-function Bernstein bounds on chart shape."""
from fractions import Fraction as F
from itertools import product
from math import comb
from functools import reduce

def add(a,b):
 out=[F(0)]*max(len(a),len(b))
 for p in (a,b):
  for j,x in enumerate(p):out[j]+=x
 return out
def mul(a,b):
 out=[F(0)]*(len(a)+len(b)-1)
 for j,x in enumerate(a):
  for i,y in enumerate(b):out[i+j]+=x*y
 return out
def scale(a,c):return [x*c for x in a]
def coeff(poly,n):
 return [sum(poly[j]*F(comb(i,j),comb(n,j)) for j in range(min(i+1,len(poly)))) for i in range(n+1)]
def rform(x,R):return [1+x*R[0],x*(R[1]-R[0])]
def lower(S,C,R):
 if not C:return F(0)
 # Use monotone endpoint limits in x/(1+r*x) and allow the anchor
 # factor to act independently of the endpoints it may also appear in.
 X=[S['tail'][j][int(c<0)] for j,c in C]
 Q=[rform(x,R) for x in X]
 den=reduce(mul,Q,[F(1)])
 f=[F(0)]
 for i,(x,(_,c)) in enumerate(zip(X,C)):
  p=reduce(mul,(q for j,q in enumerate(Q) if i!=j),[F(1)])
  f=add(f,scale(p,c*x))
 bound=[]
 for a in S['tail'][S['anchor']]:
  p=rform(a,R);b=mul(mul(f,p),p);n=max(len(b),len(den))-1
  db=coeff(den,n);assert min(db)>0
  bound.extend(u/v for u,v in zip(coeff(b,n),db))
 return min(bound)
def split_lower(S,C,level=0):
 a,b=S['shape']
 W=[a+(b-a)*F(i,2**level) for i in range(2**level+1)]
 return min(lower(S,C,(l,r)) for l,r in zip(W,W[1:]))

def classical_lower(S,C):
 if not C:return F(0)
 out=[]
 A=S['tail'][S['anchor']]
 def pI(r,x):return 1+r*x
 def delta(x,y):
  X,Y=S['tail'][x],S['tail'][y]
  def rr(X):
   return [pI(z,a)/pI(z,x) for z,a,x in product(S['shape'],A,X)]
  a,b=rr(X),rr(Y)
  return min(d*u*v for d,u,v in product([X[0]-Y[1],X[1]-Y[0]],[min(a),max(a)],[min(b),max(b)]))
 x=[(j,c)for j,c in C if c>0];y=[(j,-c)for j,c in C if c<0]
 for w in (y,y[::-1]):
  r=[list(p) for p in x];s=[list(p) for p in w];i=j=0;a=F(0)
  while i<len(r) and j<len(s):
   t=min(r[i][1],s[j][1]);a+=t*delta(r[i][0],s[j][0]);r[i][1]-=t;s[j][1]-=t
   if not r[i][1]:i+=1
   if not s[j][1]:j+=1
  assert i==len(r) and j==len(s)
  out.append(a)
 return max(out)

def assemble(S,au,at,bu,bt):
 C={}
 for j,s in zip((*S['moves'][au][-2:],*S['moves'][bu][-2:]),(1-at,at,bt-1,-bt)):
  C[j]=C.get(j,0)+(-1 if S['par'] else 1)*s
 return sorted([(j,v) for j,v in C.items() if v])
def nominal(S,C):
 X=[(a+b)/2 for a,b in S['tail']];r=sum(S['shape'])/2;a=X[S['anchor']]
 return (1+r*a)**2*sum(c*X[j]/(1+r*X[j]) for j,c in C)
