"""Certify a >1/2 Hausdorff dimension lower bound via same-length return words."""
from itertools import product
from fractions import Fraction as F
import json
B=['131','313'];A='123'
def mat(w):
 c,d=0,1
 for v in map(int,w):c,d=d,c+d*v
 return c,d
def legal_return(w):
 return all(s not in w for s in B) and all(not w.endswith(s) for s in ['1','13','3','31'])
S=10**12
def down(c,d,r,q):
 # (n/S)^q ≤ (5/(4c+5d))^r; here r/q=2s.
 X=(4*c+5*d)**r;Y=S**q*5**r
 a,b=0,S+1
 while b-a>1:
  n=(a+b)//2
  if n**q*X<=Y:a=n
  else:b=n
 assert a**q*X<=Y<(a+1)**q*X
 return a
data=[]
for k in (5,6,7,8):
 Q=[mat(w) for p in product(A,repeat=k) if legal_return(w:=''.join(p))]
 # Identify the largest safe lower bound among dyadic multiples of 1/1024.
 l,h=512,640
 assert sum(down(*x,1,1)for x in Q)>S
 while h-l>1:
  j=(l+h)//2;r=F(j,512)
  if sum(down(*x,r.numerator,r.denominator)for x in Q)>S:l=j
  else:h=j
 r=F(l,512);a=sum(down(*x,r.numerator,r.denominator)for x in Q)
 assert a>S
 data.append(dict(length=k,return_words=len(Q),dimension_lower_exact=str(F(l,1024)),dimension_lower=float(F(l,1024)),minima_sum_exact=str(F(a,S))))
print(json.dumps(data,indent=2))
