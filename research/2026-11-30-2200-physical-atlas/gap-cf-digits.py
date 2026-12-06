from fractions import Fraction as F
from math import isqrt
import json,sys
D=10**110
def root(n):
 x=isqrt(n*D*D)
 assert x*x<n*D*D<(x+1)*(x+1)
 return F(x,D),F(x+1,D)
def scale(a,v):return sorted((a*v[0],a*v[1]))
for s in open(sys.argv[1]):
 x=json.loads(s);a=F(x['const']); b,c=scale(F(x['sqrt26']),root(26)),scale(F(x['sqrt2805']),root(2805))
 lo,hi=a+b[0]+c[0],a+b[1]+c[1]
 seq=[]
 for _ in range(25):
  u,v=lo//1,hi//1
  assert u==v and lo>u
  seq.append(u);lo,hi=1/(hi-u),1/(lo-u)
 print(x['name'],seq)
 assert seq[:9]==[4,12,2,2,1,2,1,1,3]
 assert seq[9]==(10 if x['name']=='left' else 4)
