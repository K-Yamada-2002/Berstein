#!/usr/bin/env python3
"""Independent periodic Perron maxima via exact quadratic Möbius roots."""
from fractions import Fraction as F
from math import isqrt
import argparse,json
p=argparse.ArgumentParser()
p.add_argument('period_file')
p.add_argument('target')
p.add_argument('--local-hole',action='store_true')
a=p.parse_args();record=json.load(open(a.period_file));w=record['period'];n=len(w);t=F(a.target)
assert w and set(w)<=set('123')
S=10**60
def root(D):
 z=isqrt(D*S*S);return F(z,S),F(z+1,S)
def tail(p):
 A,B,C,D=1,0,0,1
 for d in p:
  d=int(d);A,B,C,D=B,A+d*B,D,C+d*D
 assert C>0 and B>0
 x,y=root((D-A)**2+4*B*C)
 lo=(A-D+x)/(2*C);hi=(A-D+y)/(2*C)
 # Verify the enclosing roots by exact polynomial signs.
 f=lambda u:C*u*u+(D-A)*u-B
 assert 0<lo<=hi<1 and f(lo)<=0<=f(hi)
 return lo,hi
all_bounds=[]
for i in range(n):
 l,u=tail(''.join(w[(i-j)%n] for j in range(1,n+1)))
 x,y=tail(''.join(w[(i+j)%n] for j in range(1,n+1)))
 all_bounds.append((int(w[i])+l+x,int(w[i])+u+y))
lo=max(z[0] for z in all_bounds);hi=max(z[1] for z in all_bounds)
assert t<lo<=hi
out=dict(period=w,period_length=n,all_positions=n,target=str(t),
         cap_lo=str(lo),cap_hi=str(hi),delta_lo=str(lo-t),delta_hi=str(hi-t))
if a.local_hole:
 d10=root(10);d437=root(437)
 alo=(F(2606644)-1804*d10[1])/609003;ahi=(F(2606644)-1804*d10[0])/609003
 blo=F(305667,78514)+F(2,37)*d10[0]+F(21,2122)*d437[0]
 assert ahi<lo<=hi<blo and hi-alo<F(23,10**11)
 out['local_hole_distance_bound']='23/100000000000'
 out['local_hole']=True
print(json.dumps(out,indent=2))
