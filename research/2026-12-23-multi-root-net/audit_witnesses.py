"""Independent verification of finite/all-2 witnesses, using continuant
matrices and integer quadratic-root bounds. No search code imported."""
from fractions import Fraction as F
from math import isqrt
import json,sys
from pathlib import Path
D=10**80; z=isqrt(2*D*D)-D
assert (z+D)**2<2*D*D<(z+D+1)**2
def tail(w):
 a,b,c,d=1,0,0,1
 for t in w:
  k=int(t);assert 1<=k<=3
  a,b,c,d=b,a+k*b,d,c+k*d
 vals=[F(a*y+b*D,c*y+d*D) for y in (z,z+1)]
 return min(vals),max(vals)
def bounds(w,v):
 x,X=tail(w);y,Y=tail(v)
 l,h=3+x+y,3+X+Y
 tape=w[::-1]+'3'+v
 assert l>F(18,5)
 for k,t in enumerate(tape):
  if t!='3' or k==len(w):continue
  a,b=tail(tape[:k][::-1]);c,d=tail(tape[k+1:])
  assert 3+b+d<l, (w,v,k)
 return l,h
def audit(path):
 j=json.loads(Path(path).read_text());E=F(j['epsilon']);Q=1<<60
 cov=[]
 for w,v in j['arms']:
  l,h=bounds(w,v)
  assert l<=h and h-l<2*E
  cov.append((h-E,l+E))
 cov.sort()
 i=0
 for a,b in j['gaps']:
  lo,hi=F(a,Q),F(b,Q)
  while i<len(cov) and cov[i][1]<lo:i+=1
  front=lo
  k=i
  while k<len(cov) and cov[k][0]<=front:
   front=max(front,cov[k][1]);k+=1
   if front>=hi:break
  assert front>=hi,(a,b,front)
 print('All-2 strict marked witnesses',len(cov),'cover',len(j['gaps']),'closed target windows with epsilon',E)
if __name__=='__main__':audit(sys.argv[1])
