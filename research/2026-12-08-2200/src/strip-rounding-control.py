"""Independent rational checks for the directed inverse used in the strip diagnostic."""
from fractions import Fraction as F
from random import Random
from itertools import product
import json
S=10**24
r=Random(202612082200)
def f(w,x):
 for k in reversed(w):x=1/(int(k)+x)
 return x
def matrix(w):
 a,b,c,d=1,0,0,1
 for x in w:a,b,c,d=b,a+int(x)*b,d,c+int(x)*d
 return a,b,c,d
def trial(u,I,h,sgn):
 a,b,c,d=matrix(u);p=sgn*(S*a-h*c);q=sgn*S*(h*d-b*S)
 l,r=I
 if p>0:r=min(r,-(-q//p))
 elif p<0:l=max(l,q//p)
 elif q<0:return None
 return (l,r) if l<=r else None
cnt=0;empty=0;shrunk=0
for m in range(5):
 for digits in product("123",repeat=m):
  w=''.join(digits)
  for _ in range(40):
   a,b=sorted((r.randrange(S//4,4*S//5),r.randrange(S//4,4*S//5)))
   fa,fb=sorted((S*f(w,F(a,S)),S*f(w,F(b,S))))
   n=r.randrange(-5,106)
   t=(fa+(fb-fa)*n/100)
   h=t.numerator//t.denominator
   for s in (1,-1):
    I=trial(w,(a,b),h,s)
    if not I:
     assert (fa>h if s==1 else fb<h)
     empty+=1
    else:
     shrunk+=I!=(a,b)
     for x in [F(a), F(b), F(a+b,2), F(a*3+b,4), F(a+b*3,4), F(I[0]), F(I[1])]:
      if a<=x<=b and s*(S*f(w,x/S)-h)<=0:
       assert I[0]<=x<=I[1]
    cnt+=1
print(json.dumps(dict(cases=cnt,empty=empty,strictly_shrunk=shrunk,exact_checked=True)))
