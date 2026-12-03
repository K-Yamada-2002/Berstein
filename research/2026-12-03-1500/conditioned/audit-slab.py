"""Cross-check the one-rival formula and maximum by independent polygon edges."""
from fractions import Fraction as F
from random import Random
from itertools import pairwise
rng=Random(120326)
def cf(w,x):
 for d in reversed(w):x=1/(d+x)
 return x
count=0
for z in range(300):
 l=[rng.randrange(1,4) for _ in range(9)];r=[rng.randrange(1,4) for _ in range(9)]
 x0,y0=F(rng.randrange(1,20),24),F(rng.randrange(1,20),24)
 x,y=cf(l,x0),cf(r,y0);t=3+x+y
 for u,v,base in ((l,r,x),(r,l,y)):
  p,q,pp,qq=3,1,1,0
  other=cf(v,x0 if v is l else y0)
  in_tail=x0 if u is l else y0
  for j,d in enumerate(u,1):
   ratio=(q*other+p)*abs(q*(3+base)-p)
   direct=d+cf(u[j:],in_tail)+cf(list(reversed(u[:j-1]))+[3],other)
   assert direct==t/ratio
   assert ((q*(3+base)-p)>0)==(j%2==1)
   count+=1
   p,q,pp,qq=d*p+pp,d*q+qq,p,q

def clip(poly,c,sgn):
 if not poly:return []
 out=[]
 for (a,b),(x,y) in pairwise(poly+[poly[0]]):
  u=(a+b-c)*sgn;v=(x+y-c)*sgn
  if u>=0:out.append((a,b))
  if (u<0<v) or (u>0>v):
   t=u/(u-v);out.append((a+t*(x-a),b+t*(y-b)))
 return out
def maxpoly(ul,uh,vl,vh,c0,c1,sgn):
 a,b,c,d,e,f=map(F,(ul,uh,vl,vh,c0,c1))
 P=clip(clip([(a,c),(a,d),(b,d),(b,c)],e,1),f,-1)
 if not P:return None
 val=[sgn*x*y for x,y in P]
 for (a,b),(x,y) in pairwise(P+[P[0]]):
  h=x-a;k=y-b
  if h*k:
   t=-(h*b+k*a)/(2*h*k)
   if F(0)<t<F(1):val.append(sgn*(a+t*h)*(b+t*k))
 return max(val)
def new(u,U,v,V,L,H,s):
 if u+v>H or U+V<L:return None
 if s==1:
  c=min(H,U+V)
  a=min(max(F(c,2),max(u,c-V)),min(U,c-v))
  return a*(c-a)
 if U+v>H:U=H-v
 elif U+v<L:v=L-U
 return -U*v
for z in range(12000):
 u,U=sorted(rng.sample(range(1,61),2))
 w,W=sorted(rng.sample(range(0,61),2))
 L,H=sorted(rng.sample(range(-45,121),2))
 for s in (-1,1):
  v,V=(w,W) if s==1 else (-W,-w)
  a=maxpoly(u,U,v,V,L,H,s);b=new(u,U,v,V,L,H,s)
  assert a==b,(a,b,u,U,v,V,L,H)
print({'independent_exact_Perron_formula_cases':count,'polygon_branch_comparisons':24000})
