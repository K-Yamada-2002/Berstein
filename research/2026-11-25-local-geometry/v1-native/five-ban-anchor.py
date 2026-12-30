"""Independent localized exact-q example in the five-ban language."""
from math import gcd
from fractions import Fraction as F
from pathlib import Path
import json
J=F('0.2637'),F('0.7914')
l=('1212312123121121111111','32113211');r=('21233133121111111211','2221111111')
D=json.load(open('near-safe-low.rules.json'))
def mul(x,y):
 a,b,c,d=x;e,f,g,h=y
 return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def inv(x):
 a,b,c,d=x;return d,-b,-c,a
def M(w):
 x=(1,0,0,1)
 for d in map(int,w):x=mul(x,(0,1,1,d))
 return x
def hull(w):
 a,b,c,d=M(w);return sorted((a*x+b)/(c*x+d) for x in J)
def conj(p,R):return mul(mul(p,R),inv(p))
def fix(p):
 a,b,c,d=p
 w=(c,d-a,-b);k=gcd(*w)*(1 if c>0 else -1)
 return tuple(z//k for z in w)
def bound(p):return hull(p[0]+p[1]*20)
x=fix(conj(M(l[0]),M(l[1])))
y=fix(conj((-10,11,0,10),conj(M(r[0]),M(r[1]))))
assert x==y
p,q=bound(l),bound(r);B=[F('1.1')-q[1],F('1.1')-q[0]]
V=F(-x[1],2*x[0])
assert p[1]<V and B[1]<V or V<p[0] and V<B[0]
# In either periodic representative, test every window and the constant-2 cap.
def sparse(w):
 for i in range(7,len(w)-7):
  if w[i]=='3' and 3+hull(w[i-7:i][::-1])[1]+hull(w[i+1:i+8])[1]>=F('4.0999'):return False
 return True
L=l[0]+l[1]*20;R=r[0]+r[1]*20
for arm,w in ((l,L),(r,R)):
 assert not any(a in w[13-len(a)+1:] for a in D)
 assert sparse(w[-14:]+'2'*28)
w=L[::-1]+'3'+R
M0=max(3+hull(w[k-7:k][::-1])[1]+hull(w[k+1:k+8])[1]
  for k in range(7,len(w)-7) if k!=len(L) and w[k]=='3')
assert M0<F('4.0999')
print('exact q with five bans and all-2 capping; noncentral bound',float(M0),'polynomial',x)
