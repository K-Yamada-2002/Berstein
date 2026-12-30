"""Independent directed rational interval replay of opposed endpoint lines."""
from fractions import Fraction as F
from math import isqrt
from itertools import combinations
from ast import literal_eval
from pathlib import Path
import json,sys
from endpoints import PER,height_root,apply,EX,LOW
class I:
 def __init__(self,a,b=None):
  self.a,self.b=F(a),F(a if b is None else b);assert self.a<=self.b
 def __add__(self,t):
  if not isinstance(t,I):t=I(t)
  return I(self.a+t.a,self.b+t.b)
 __radd__=__add__
 def __neg__(self):return I(-self.b,-self.a)
 def __sub__(self,t):return self+-t
 def __rsub__(self,t):return -self+t
 def __mul__(self,t):
  if not isinstance(t,I):t=I(t)
  p=[a*b for a in (self.a,self.b)for b in(t.a,t.b)];return I(min(p),max(p))
 __rmul__=__mul__
 def invert(self):
  assert self.a>0 or self.b<0
  return I(1/self.b,1/self.a)
 def __truediv__(self,t):
  if not isinstance(t,I):t=I(t)
  return self*t.invert()
 def sq(self):
  lo=min(self.a**2,self.b**2)if self.a*self.b>0 else F(0)
  return I(lo,max(self.a**2,self.b**2))
 def nonzero(self):return self.a>0 or self.b<0
 def abs_lo(self):return min(abs(self.a),abs(self.b))if self.nonzero() else F(0)
 def abs_hi(self):return max(abs(self.a),abs(self.b))
 def sqrt(self):
  assert self.a>=0
  s=10**60
  def b(x):return isqrt(x.numerator*s*s//x.denominator)
  return I(F(b(self.a),s),F(b(self.b)+1,s))
def qi(q):
 n=10**70;z=isqrt(q.D*n*n);return I(q.a)+I(F(z,n),F(z+1,n))*q.b
def norm2(z):return 2*z[0].sq()+z[1].sq()+z[2].sq()
def dotw(x,y):return x[0]*y[0]/2+x[1]*y[1]+x[2]*y[2]
def row(x,y):return (x+y,I(1),-x*y)
def inc(x,y,X,Y):
 u,v=row(x,y),row(X,Y);a,b,c=dotw(u,u),dotw(u,v),dotw(v,v)
 D=a*c-b.sq();assert D.a>0
 h,k=y-x,Y-X
 A,B=(h*c-k*b)/D,(k*a-h*b)/D
 z=tuple((A*p+B*q)/(2 if j==0 else 1)for j,(p,q)in enumerate(zip(u,v)))
 return norm2(z)
def line(x,y,X,Y):
 p,q=(x+X)/2,(y+Y)/2;r,s=x-X,y-Y
 assert r.a>0 and s.a>0
 a=(s-r)/(s+r);b=q-p-(p+q)*a;c=(r*q+s*p)/(r+s);d=p*q+r*s/4-(p+q)*c
 return a,b,c,d
def floordec(t,places=20):
 n=10**places
 a,b=int(t.a*n//1),int(t.b*n//1)
 assert a==b
 return str(a)
if __name__=='__main__':
 keys=[literal_eval(k)for k in json.load(open(sys.argv[1]))['cp35']['far']]
 V={k:(qi(x:=apply(k[1],height_root(PER[k[0]],(26,2805)[k[0]]))),qi(x.conj())) for k in keys}
 vals=[];lines=[];other=0
 for k in keys:
  if len(k[1])%2:continue
  x,X=V[k]
  for j in LOW:
   y,Y=V[j]
   d=inc(x,y,X,Y)
   if k not in EX:assert d.a>F(1,4);other+=1;continue
   assert d.b<F(1,4)
   vals.append((d.sqrt(),k,j))
   a,b,c,e=line(x,y,X,Y)
   lines.extend([(a,b,c,e),(-a,-b,c,e)])
 checks=[0,0,0]
 for (a,b,c,d),(A,B,C,D) in combinations(lines,2):
  h,k=A-a,B-b;p,q=c-C,d-D
  if (h*q-k*p).nonzero():checks[0]+=1;continue
  if h.abs_lo()>p.abs_hi()/2 or k.abs_lo()>q.abs_hi()/2:checks[1]+=1;continue
  v=(h*p+k*q)/(p.sq()+q.sq());assert norm2((a+c*v,b+d*v,v)).a>F(1,4)
  checks[2]+=1
 assert sum(checks)==496 and other==48
 vals.sort(key=lambda x:x[0].a)
 assert vals[0][0].b<vals[1][0].a and vals[1][0].b<vals[2][0].a and all(d.a>F(3,10)for d,k,j in vals[2:])
 assert vals[0][1:]==((1,'33'),(0,'31113')) and vals[1][1:]==((0,''),(0,'31113'))
 print(json.dumps(dict(other=other,lines=len(lines),disjoint=checks,minimum=[floordec(d) for d,_,_ in vals[:2]],ordered=[[floordec(d),k,j]for d,k,j in vals]),indent=2))
