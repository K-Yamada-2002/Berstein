"""Exact derivative lower sums for equal-length returning CF blocks."""
from fractions import Fraction as F
import json
J=F(1,4),F(4,5);D=10**18
# A word ending in 22 resets the suffix to the initial context in all cases listed below.
cases=[('binary','12',()),('near41','123',('131','213','312','313')),
       ('M6','123',('11131','13111','1312','1313','2131','3131')),
       ('M5','123',('1113111','1312','1313','2131','3131'))]
def scan(A,B,n):
 m=max((len(b)for b in B),default=3)-1
 st=lambda w:w[-m:]
 legal=lambda w:not any(w.endswith(b)for b in B)
 suffix=st('22')
 assert m>=2
 M=0; count=0; biggest=0
 def visit(w,p,q,i):
  nonlocal M,count,biggest
  if i==n:
   if not w.endswith('22'):return
   # To make this an exact return rather than just ending in 22, no
   # suffix crossing the next block can depend on digits before the 22.
   assert not any(x.endswith('22') and len(x)>2 for b in B for a in range(1,len(b)) for x in (b[:a],))
   den=5*q+4*p
   M+=(5*D)//den;count+=1;biggest=max(biggest,den)
   return
  for d in A:
   if i>=n-2 and d!='2':continue
   v=w+d
   if legal(v):visit(st(v),q,int(d)*q+p,i+1)
 visit(suffix,0,1,0)
 # Every derivative >= 16^-n; ln(16)<14/5. Therefore for
 # δ=1/1000 the derivative^δ>=1-14n/5000.
 delta=F(1,1000); factor=1-F(14*n,5000)
 return dict(n=n,blocks=count,lower_at_half=str(F(M,D)),lower_approx=M/D,
             lower_exceeds_one_at_501_over_1000=F(M,D)*factor>1)
out={}
for label,A,B in cases:
 out[label]=[]
 for n in (6,8,10,12,14,16):
  x=scan(A,B,n);out[label].append(x)
  if x['lower_exceeds_one_at_501_over_1000']:break
print(json.dumps(out,indent=2))
