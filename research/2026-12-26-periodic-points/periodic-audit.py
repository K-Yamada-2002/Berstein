#!/usr/bin/env python3
"""Independent exact periodic Perron maximum enclosure, no input graph."""
from fractions import Fraction as F
import argparse,json
from math import isqrt
p=argparse.ArgumentParser()
p.add_argument('period_file')
p.add_argument('target')
p.add_argument('radius',type=int)
p.add_argument('--local-hole',action='store_true')
a=p.parse_args()
d=json.load(open(a.period_file));w=d['period'];n=len(w);r=a.radius;t=F(a.target)
assert w and set(w)<=set('123') and 1<=r<=200
def bounds(arm):
 lo,hi=F(1,4),F(4,5)
 for q in arm[::-1]:lo,hi=1/(int(q)+hi),1/(int(q)+lo)
 return lo,hi
all_bounds=[]
for i in range(n):
 l,u=bounds(''.join(w[(i-j)%n] for j in range(1,r+1)))
 x,y=bounds(''.join(w[(i+j)%n] for j in range(1,r+1)))
 all_bounds.append((int(w[i])+l+x,int(w[i])+u+y))
lo=max(z[0] for z in all_bounds);hi=max(z[1] for z in all_bounds)
assert t<lo<=hi
out=dict(period=w,period_length=n,radius=r,all_positions=n,
         target=str(t),cap_lo=str(lo),cap_hi=str(hi),
         delta_lo=str(lo-t),delta_hi=str(hi-t))
if a.local_hole:
 S=10**60
 def root(n):
  z=isqrt(n*S*S);return F(z,S),F(z+1,S)
 d10=root(10);d437=root(437)
 alo=(F(2606644)-1804*d10[1])/609003;ahi=(F(2606644)-1804*d10[0])/609003
 blo=F(305667,78514)+F(2,37)*d10[0]+F(21,2122)*d437[0]
 assert ahi<lo<=hi<blo and hi-alo<F(23,10**11)
 out['local_hole_distance_bound']='23/100000000000'
 out['local_hole']=True
print(json.dumps(out,indent=2))
