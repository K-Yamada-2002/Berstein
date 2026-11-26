"""Exact modular construction of independent return scales."""
from itertools import count
I=(1,0,0,1)
def multiply(A,B,m=None):
 out=tuple(sum(A[i*2+k]*B[k*2+j] for k in range(2)) for i in range(2) for j in range(2))
 return tuple(t%m for t in out) if m is not None else out
def matrix(w):
 r=I
 for d in map(int,w):r=multiply(r,(0,1,1,d))
 return r
def inv(A):
 a,b,c,d=A
 return d,-b,-c,a
def trace(A):return A[0]+A[3]
def det(A):return A[0]*A[3]-A[1]*A[2]
def power(A,k,m):
 p=I
 while k:
  if k%2:p=multiply(p,A,m)
  A=multiply(A,A,m);k//=2
 return p
P,Q=('12221','22112'),('1221122','2212211')
A,B=matrix(P[0]),matrix(Q[0])
T=(-7,9,8,4)
def equiv(a,b):return all(x*v==y*u for x,y in zip(a,b) for u,v in zip(a,b))
for l,r in [P,Q]:assert equiv(multiply(T,matrix(l)),multiply(matrix(r),T))
assert det(A)==det(B)==-1
U=multiply(tuple(-x for x in inv(A)),B);N=tuple(u-i for u,i in zip(U,I))
assert multiply(N,N)==(0,0,0,0)
AA=multiply(A,A)
assert trace(AA)==1298 and trace(multiply(AA,N))==3600
def at(o,j,m):
 U=multiply(power(A,o-1,m),B,m)
 return multiply(power(A,2,m),power(U,j,m),m)
def prime(p):return p>1 and all(p%i for i in range(2,1+int(p**.5)))
want=[]
for p in count(7,2):
 if not prime(p):continue
 if any((trace(at(o,j,p))**2-4)%p==0 for _,o,j in want):continue
 m=p*p
 X=power(A,1,m);o=1
 while X!=I:
  X=multiply(X,A,m);o+=1
 j=((2+p-1298)*pow(3600,-1,m))%m
 M=at(o,j,m)
 assert o%2==0 and det(M)%m==1
 assert trace(M)%m==(2+p)%m
 assert (trace(M)**2-4)%m==4*p%m
 want.append((p,o,j))
 if len(want)>=6:break
print('independent squareclass witnesses (fresh prime, order mod p², exponent)',want)
