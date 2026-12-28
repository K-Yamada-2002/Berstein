"""Check exact quadratic/mixed-quadratic formula for each separated cap.
The finite-graph screen is required for the near-max uniqueness claim."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('origin22')
records=json.load(open(root/'history-family-screen.json'))
def mat(w):
 a,b,c,d=1,0,0,1
 for x in map(int,w):a,b,c,d=b,a+x*b,d,c+x*d
 return a,b,c,d
def qmul(x,y):return x[0]*y[0]+10*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def qadd(x,y):return x[0]+y[0],x[1]+y[1]
def scale(a,x):return a*x[0],a*x[1]
def div(x,y):return scale(1/(y[0]**2-10*y[1]**2),qmul(x,(y[0],-y[1])))
def mob(w,x):
 a,b,c,d=mat(w)
 return div(qadd(scale(a,x),(F(b),F(0))),qadd(scale(c,x),(F(d),F(0))))
# Exact fixed point of F_{1323}: solve c*t^2+(d-a)*t-b=0.
a,b,c,d=mat('1323');disc=(d-a)**2+4*b*c
assert disc%10==0 and isqrt(disc//10)**2==disc//10
period=(F(a-d,2*c),F(isqrt(disc//10),2*c))
x=mob('131133',period);r=mob('121123111223',period)
assert x==(F(1566,1997),F(-2,1997)) and r==(F(363167,503373),F(-2,503373))
S=10**250
def radical(k):
 m=isqrt(k*S*S);return F(m,S),F(m+1,S)
def enclosure(a,terms):
 lo=hi=a
 for n,b in terms:
  x,y=radical(n);u,v=sorted((b*x,b*y));lo+=u;hi+=v
 return lo,hi
out=[]
for n,rec in enumerate(records[:-1],1):
 assert rec['near_competitors']==rec['equal_tails']==1
 left='1123'+'12'*(n+2)+'131133'
 assert rec['outer_winner_tails']==[[left,'1323'],['121123111223','1323']]
 a,b=qadd((F(3),F(0)),qadd(r,mob(left,period)))
 lo,hi=enclosure(a,((10,b),))
 l,h=map(F,rec['exact_candidate_enclosure'])
 assert l<lo<=hi<h<=F(rec['upper'])
 out.append(dict(n=n,exact=[str(a),str(b)],contraction='(2+sqrt(3))^-2'))
regex=records[-1]
assert regex['near_competitors']==regex['equal_tails']==1
assert regex['outer_winner_tails']==[['11231212','12'],['121123111223','1323']]
assert mat('1123')==(3,10,5,17)
# alpha = positive fixed point of F_12 = sqrt(3)-1.
# F_1123(alpha) = (39+sqrt(3))/69.
r0=F(3)+r[0]+F(39,69);r3=F(1,69);r10=r[1]
assert (r0,r3,r10)==(F(49629427,11577579),F(1,69),F(-2,503373))
lo,hi=enclosure(r0,((3,r3),(10,r10)))
l,h=map(F,regex['exact_candidate_enclosure'])
assert l<lo<=hi<h<=F(regex['upper'])
print(json.dumps(dict(finite=out,regex_exact=dict(rational=str(r0),sqrt3=str(r3),sqrt10=str(r10)),scope='graph cap only, no covered height theorem'),indent=2))
