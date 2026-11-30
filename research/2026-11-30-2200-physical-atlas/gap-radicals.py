from fractions import Fraction as Q
from math import isqrt
import json
def matrix(w):
 a,b,c,d=1,0,0,1
 for j in map(int,w):a,b,c,d=b,a+j*b,d,c+j*d
 return a,b,c,d
def cf(p,t):
 a,b,c,d=matrix(t)
 D=(a+d)**2-4*(a*d-b*c);s=next(i for i in range(isqrt(D),0,-1) if D%(i*i)==0)
 R=D//(s*s);u,v=Q(a-d,2*c),Q(s,2*c)
 assert v and R>1
 for j in t: assert j in '123'
 a,b,c,d=matrix(p)
 A,B=a*u+b,a*v;C,E=c*u+d,c*v
 m=C*C-R*E*E;assert b*c-a*d in (-1,1)
 U=(A*C-R*B*E)/m; V=(B*C-A*E)/m
 assert V
 return U,V,R
x='1211331132'
for name,p,q,t in [('left',x,'21321331','231113'),('right',x,'21321','113231')]:
 a,A,n=cf(p,t);b,B,m=cf(q,'3313')
 assert (n,m)==(26,2805)
 print(json.dumps(dict(name=name,const=str(3+a+b),sqrt26=str(A),sqrt2805=str(B))))
