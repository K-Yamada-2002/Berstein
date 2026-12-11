"""Exact outer search for the one-mark binary-arm model, not for full M."""
from fractions import Fraction as F
from functools import lru_cache
import sys,json,decimal
@lru_cache(maxsize=200000)
def hull(w):
 a,b=(F(-1,2),F(1,2)),(F(-1),F(1))
 for z in reversed(w):
  def f(x):
   p,q=x;d=int(z)+p;s=d*d-3*q*q
   return (d/s,-q/s)
  a,b=f(b),f(a)
 return a,b
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def sign(x):
 a,b=x
 if a>=0 and b>=0:return int(bool(a or b))
 if a<=0 and b<=0:return -int(bool(a or b))
 t=a*a-3*b*b
 return (int(t>0)-int(t<0))*(1 if a>0 else -1)
def cmp(x,y):return sign(sub(x,y))
def report(x):
 if x is None:return None
 with decimal.localcontext() as c:
  c.prec=50
  D=decimal.Decimal
  a,b=x[0];r,q=x[1]
  return dict(a=str(a),b=str(b),approx=str(D(a.numerator)/D(a.denominator)+D(3).sqrt()*D(b.numerator)/D(b.denominator)),prefixes=[r,q])
def seek(value,cap):
 q=(F(value)-3,F(0));below=above=None; todo=[('','')];visits=0;left=0
 while todo:
  a,b=todo.pop();visits+=1
  al,ah=hull(a);bl,bh=hull(b)
  x,y=add(al,bl),add(ah,bh)
  if cmp(q,x)<0:
   if above is None or cmp(x,above[0])<0:above=(x,(a,b))
  elif cmp(q,y)>0:
   if below is None or cmp(y,below[0])>0:below=(y,(a,b))
  elif len(a)==len(b)==cap:
   left+=1
  elif len(b)==cap or (len(a)<cap and cmp(sub(ah,al),sub(bh,bl))>=0):
   todo.extend((a+c,b)for c in '12')
  else:todo.extend((a,b+c)for c in '12')
 def plus3(z):return ((z[0][0]+3,z[0][1]),z[1]) if z is not None else None
 print(json.dumps(dict(target=value,cap=cap,visited=visits,unresolved=left,
    lower=report(plus3(below)),upper=report(plus3(above)),exact_model_gap=left==0 and below is not None and above is not None)))
for q in sys.argv[1:]:seek(q,17)
