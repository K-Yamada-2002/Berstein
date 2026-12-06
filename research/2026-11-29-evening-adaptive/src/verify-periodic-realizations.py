"""A finite periodic-window test for all lengths n>=4 of these point witnesses."""
from fractions import Fraction as Q
from pathlib import Path
import json
B={'131','213','312','313'}
cap=Q('4.12822');low=Q('4.128222908932552');high=Q('4.128222908945686');radius=24
def bnd(w):
 l,h=Q(1,4),Q(4,5)
 for d in reversed(w):l,h=1/(int(d)+h),1/(int(d)+l)
 return l,h
def measure(w):
 l,c,r=w[:radius],int(w[radius]),w[radius+1:]
 a,b=bnd(l[::-1]);x,y=bnd(r);return c+a+x,c+b+y
for line in Path('guarded-shortlist.log').read_text().splitlines():
 z=json.loads(line)
 if not z['passed_M']:continue
 a,P=z['period_a'];b,Qp=z['period_b'];s=z['separator']
 assert len(P)==len(Qp)==6 and max(map(len,B))==3
 # At n>=9 each pure periodic region is longer than 2*radius; phases
 # unchanged as n increases. Every new centered radius window is interior
 # to a pure periodic region, whose full set of phases occurs already at n=10.
 n0=10
 def word(n):
  l,r=(a+P*n)[::-1],b+Qp*n
  return l+'3'+r+s,len(l)
 def windows(w,k):
  N=len(w);v=w[-radius:]+w+w[:radius]
  return v[k:k+2*radius+1]
 w,mark=word(n0); w2,m2=word(n0+1)
 W={windows(w,i) for i in range(len(w)) if i!=mark}
 assert W=={windows(w2,i) for i in range(len(w2)) if i!=m2}
 assert max(measure(x)[1] for x in W)<cap
 l,h=measure(windows(w,mark)); assert l>cap
 assert low<Q(z['j']['lo'])<=Q(z['j']['hi'])<high
 print(json.dumps(dict(value=z['j']['approx'],phase_bound_windows=len(W),center_bracket=[float(l),float(h)],separator=s,all_n_at_least=n0,valid_L_and_M=True)))
