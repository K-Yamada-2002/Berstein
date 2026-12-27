"""Independent exact rational and matrix audit of the narrow q=4.1 proof."""
from fractions import Fraction as Q
from itertools import product
import json
I=(Q(1,3),Q(3,4)); J=(Q(5,19),Q(19,24))
def mm(m,n):
 return tuple(sum(m[2*i+k]*n[2*k+j] for k in (0,1)) for i in (0,1) for j in (0,1))
def cf(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def det(m):a,b,c,d=m;return a*d-b*c
def evalm(m,x):a,b,c,d=m;return (a*x+b)/(c*x+d)
def hull(w,H):return sorted(evalm(cf(w),x) for x in H)
def repeller_certificate(A,B):return det(tuple(x-y for x,y in zip(mm(A,B),mm(B,A))))
def power_bound():
 # Conjugation by F_u costs at most ((1+maxJ)/(1+minJ))^2;
 # positive even return of length at least 2 has bottom row >= (1,2).
 return ((1+J[1])/(1+J[0])/(2+J[0]))**2
for d in '12':
 l,h=hull(d,I);assert I[0]<=l<h<=I[1]
for d in '123':
 l,h=hull(d,J);assert J[0]<=l<h<=J[1]
binary=[''.join(w) for w in product('12',repeat=2)]
bands=sorted(hull(w,I) for w in binary)
assert I[0]<bands[0][0] and bands[-1][1]<I[1]
assert all(h<l for (_,h),(l,_) in zip(bands,bands[1:]))
Z=sum(Q(1)/(cf(w)[2]*I[1]+cf(w)[3]) for w in binary)
assert Z>1 and Z==Q(6476,6435)
assert repeller_certificate(cf('11'),cf('22'))==4
T=(-7,9,8,4);D=(-10,11,0,10)
assert mm(cf('21'),T)==mm(D,cf('12'))
assert -Q(T[3],T[2])<0 and Q(T[0],T[2])<0
A=['12221'*2,'1221122'*2]; B=['22112'*2,'2212211'*2]
for a,b in zip(A,B):
 assert det(cf(a))==det(cf(b))==1
 assert mm(T,cf(a))==mm(cf(b),T)
 for w in (a,b):
  l,h=hull(w,J);assert J[0]<l<h<J[1]
assert hull(A[0],J)[1]<hull(A[1],J)[0] or hull(A[1],J)[1]<hull(A[0],J)[0]
N=repeller_certificate(*map(cf,A));assert N==239708160000
assert power_bound()<Q(1,2)
assert 2+2*J[1]<3+2*I[0]
print(json.dumps(dict(binary_sum=str(Z),binary_commutator=4,return_commutator=N,return_matrices=[cf(w) for w in A+B],T=T,contraction_upper=str(power_bound()),binary_bands=[[str(x) for x in row] for row in bands],return_bands=[[str(x) for x in hull(w,J)] for w in A+B]),indent=2))
