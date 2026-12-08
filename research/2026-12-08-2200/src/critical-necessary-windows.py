"""Sufficient local witnesses of a height above x, hence necessary bans for M<=x."""
from fractions import Fraction as F
import json,sys
x=json.load(open(sys.argv[1]))
C=x['critical']
def tails(a,p,n):
 s=(a+p*(1+n//len(p)))[:n];l,h=F(1,4),F(4,5)
 for k in reversed(s):l,h=1/(int(k)+h),1/(int(k)+l)
 return s,l,h
for v in C:
 a,b=v['left'];c,d=v['right'];L=[tails(a,b,k)for k in range(80)];R=[tails(c,d,k)for k in range(80)]
 g=F(v['hi'])
 for offset in (F(1,10**k) for k in [4,5,6,8,10,12,14,16,18]):
  t=g-offset
  w=min(((i+j+1,i,j)for i in range(80)for j in range(80)if 3+L[i][1]+R[j][1]>t))
  n,i,j=w;P=L[i][0][::-1]+'3'+R[j][0]
  print(json.dumps(dict(orientation=v['edge'][0][0],offset=str(offset),threshold=str(t),length=n,left_len=i,right_len=j,word=P,lower=str(3+L[i][1]+R[j][1]))))
