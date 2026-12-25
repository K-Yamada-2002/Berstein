#!/usr/bin/env python3
"""Effective separated-family state lower bounds from an exact LOWER
fiber pressure certificate. Assumes uniform strict guard proof and
gradient bound have been verified as described in the accompanying theorem.
The pressure graph may initialize ratios at stems; using full-prefix
ratios in J is still enclosed by its remembered suffix bounds.
"""
from fractions import Fraction as F
from pathlib import Path
import sys,json
J=(F(5,19),F(19,24))
def mat(w):
 a,b,c,d=1,0,0,1
 for x in w:
  i=int(x);a,b,c,d=b,a+i*b,d,c+i*d
 return a,b,c,d
def hull(w):
 a,b=J
 for x in reversed(w):a,b=1/(int(x)+b),1/(int(x)+a)
 return a,b
def ceil_power_ratio(r,z,power):
 # floor(r*z**power) exact integer using rational power comparison.
 # r=vmin/vmax; z=(E_init * 4 B epsilon / gamma)^-1.
 n=power.denominator;m=power.numerator
 q=r**n*z**m
 a,b=0,1
 while b**n<=q:b*=2
 while b-a>1:
  c=(a+b)//2
  if c**n<=q:a=c
  else:b=c
 assert a**n<=q<b**n
 return a

def bound(report,n):
 assert report['pressure']
 s=max((t for t in report['pressure']if t.get('min_slack')and not t['upper']), key=lambda t:F(t['power']))
 p=F(s['power']);r=F(int(s['min_entry']),int(s['max_entry']))
 assert F(s['min_entry'])>0 and int(s['min_slack'])>0
 K=F(report['base']['gradient_K']);B=3*K/J[0]
 gamma=min(hull(str(d))[0]-hull(str(d+1))[1]for d in (1,2))
 assert gamma>0
 costs=[F(mat(w)[1],2)+mat(w)[3]for w in report['arms']]
 E=costs[0]*costs[1]
 eps=F(1,10**n);h=4*B*eps/gamma
 assert E*h<1,"error too large for nontrivial antichain"
 states=ceil_power_ratio(r,1/(E*h),p)
 return dict(q=report['q'],power=str(p),gradient_K=str(K),comparability=str(B),gamma=str(gamma),starts=report['arms'],initial_product=str(E),ratio_minmax=str(r),eps_power=n,stop_scale=str(h),separated_witnesses_lower=states)
if __name__=='__main__':
 r=json.loads(Path(sys.argv[1]).read_text())
 print(json.dumps([bound(r,int(n))for n in sys.argv[2:]],indent=2))
