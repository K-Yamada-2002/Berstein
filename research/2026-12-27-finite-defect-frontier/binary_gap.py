"""Exact Q(sqrt(3)) arithmetic. Compare all convex arm rectangles until target is excluded."""
from fractions import Fraction as F
from itertools import product
from dataclasses import dataclass
from functools import total_ordering
from decimal import Decimal,localcontext
import json,sys
@total_ordering
@dataclass(frozen=True)
class Q3:
 a:F;b:F=F(0)
 def __add__(x,y): return Q3(x.a+y.a,x.b+y.b)
 def __sub__(x,y): return Q3(x.a-y.a,x.b-y.b)
 def inv(x):
  norm=x.a*x.a-3*x.b*x.b
  return Q3(x.a/norm,-x.b/norm)
 def sign(x):
  a,b=x.a,x.b
  if a>=0 and b>=0:return int(a>0 or b>0)
  if a<=0 and b<=0:return -int(a<0 or b<0)
  norm=a*a-3*b*b
  return (1 if a>0 else -1)*(1 if norm>0 else -1)
 def __lt__(x,y):return (x-y).sign()<0
 def exact(x):return [str(x.a),str(x.b)]
 def dec(x):
  with localcontext() as ctx:
   ctx.prec=60
   return str(Decimal(x.a.numerator)/Decimal(x.a.denominator)+Decimal(x.b.numerator)/Decimal(x.b.denominator)*Decimal(3).sqrt())
lo,hi=Q3(F(-1,2),F(1,2)),Q3(F(-1),F(1))
def calc(word,x):
 for a in word[::-1]:x=(Q3(F(a))+x).inv()
 return x

def cylinders(w,d):
 out=[]
 for t in product('12',repeat=d):
  p=w+''.join(t);a,b=calc(p,lo),calc(p,hi)
  out.append((min(a,b),max(a,b),p))
 return out


def run(U,V,t,d):
 from bisect import bisect_left,bisect_right
 A=cylinders(U,d); B=sorted(cylinders(V,d))
 lows=[a for a,b,w in B]; highs=[b for a,b,w in B]
 assert highs==sorted(highs)
 t=t-Q3(F(3)); lower=upper=None;k=0
 for a,b,u in A:
  i=bisect_left(highs,t-b);j=bisect_right(lows,t-a)
  if i<j:k+=j-i
  if i>0:
   l=b+B[i-1][1]
   if lower is None or l>lower[0]:lower=(l,u,B[i-1][2])
  if j<len(B):
   h=a+B[j][0]
   if upper is None or h<upper[0]:upper=(h,u,B[j][2])
 print(d,k,file=sys.stderr)
 if not k:
  return dict(depth=d,marker=[U,V],target=(t+Q3(F(3))).exact(),left={"height":(lower[0]+Q3(F(3))).exact(),"decimal":(lower[0]+Q3(F(3))).dec(),"prefixes":lower[1:]},right={"height":(upper[0]+Q3(F(3))).exact(),"decimal":(upper[0]+Q3(F(3))).dec(),"prefixes":upper[1:]})
if __name__=='__main__':
 U,V=sys.argv[1:3];t=Q3(F(sys.argv[3]))
 for d in range(int(sys.argv[4])+1):
  r=run(U,V,t,d)
  if r: print(json.dumps(r,indent=2));break
