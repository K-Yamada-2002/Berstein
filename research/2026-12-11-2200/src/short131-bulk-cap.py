"""Exact greedy CF maxima for the *whole* two-sided 131-free language."""
from fractions import Fraction as F
from itertools import product
from decimal import Decimal,localcontext
import json
def side(first):
 w=first
 seen={}
 while True:
  s=(w[-2:],len(w)%2)
  if s in seen:return w[:seen[s]],w[seen[s]:]
  seen[s]=len(w)
  w+=next(c for c in ('321' if len(w)%2 else '123') if not (w+c).endswith('131'))
def box(p,c):
 a,b=F(0),F(1)
 for d in reversed(p+c*36):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
T={d:side(d)for d in '123'}
H={d:box(*t)for d,t in T.items()}
A=sorted((3+H[a][0]+H[b][0],3+H[a][1]+H[b][1],a+b)for a,b in product('123',repeat=2)if a<=b and a+b!='11')
lo,hi,win=A[-1]
assert all(u<lo for l,u,_ in A[:-1])
assert F('4.216')<lo<=hi<F('4.218')
def approx(x):
 with localcontext() as c:
  c.prec=51
  return str(Decimal(x.numerator)/Decimal(x.denominator))
print(json.dumps(dict(greedy=T,winning_first_digits=win,lower=approx(lo),upper=approx(hi),finite_enclosure_width=approx(hi-lo),other_pairs=[ [p,approx(h)]for l,h,p in A[:-1]])))
