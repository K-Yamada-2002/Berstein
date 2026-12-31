from fractions import Fraction as F
from itertools import product
from math import isqrt
import sys,json
Q=10**12;n=isqrt(3*Q*Q)
B=F(n-Q,2*Q),F(n+1-Q,Q)
def outer(a,b):return F(a*Q//1,Q),F(-((-b*Q)//1),Q)
B=(F(1,3),F(3,4))
for _ in range(80):
 a,b=B;B=outer(1/(2+b),1/(1+a))
def M(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def val(m,x):
 a,b,c,d=m;return (a*x+b)/(c*x+d)
def tr(m):a,b,c,d=m;return a,c,b,d
k,m=int(sys.argv[1]),int(sys.argv[2]);out=sys.argv[3]
S=['2'*k]+[w for w in map(''.join,product('12',repeat=k))if w!='2'*k]
I={w:i for i,w in enumerate(S)}
R=[outer(*sorted(val(tr(M(w)),x)for x in (F(0),F(1))))for w in S]
R=[(a-F(4,Q),b+F(4,Q))for a,b in R]
W=[w for n in range(1,m+1)for w in map(''.join,product('12',repeat=n))]
with open(out,'w')as f:
 print(len(S),Q,file=f)
 for i,p in enumerate(S):
  print('binary_'+p,*[int(x*Q)for x in (*B,*R[i])],len(W),file=f)
  for w in W:
   j=I[(p+w)[-k:]];T=M(w)
   assert all(R[j][0]<=val(tr(T),x)<=R[j][1]for x in R[i]),(i,w,j)
   assert all(B[0]<=val(T,x)<=B[1]for x in B)
   print(j,w,*T,file=f)
print(json.dumps(dict(states=len(S),moves=len(W),k=k,m=m,tail=[str(x)for x in B],past='arbitrary preceding ternary or binary word')))
