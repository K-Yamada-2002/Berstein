"""Check the proposed exact maximum for both eventually periodic arms."""
from functools import cache
from fractions import Fraction as F
from pathlib import Path
import json,sys
@cache
def hv(w):
 l,h=F(1,4),F(4,5)
 for d in reversed(w):
  l,h=1/(int(d)+h),1/(int(d)+l)
 return l,h
@cache
def matrix(w):
 a,b,c,d=1,0,0,1
 for z in map(int,w):a,b,c,d=b,a+z*b,d,c+z*d
 return a,b,c,d
@cache
def squarefree(n):
 a=1;j=2
 while j*j<=n:
  if j>1000000:raise ValueError('surd denominator not normalized')
  while n%(j*j)==0:n//=j*j;a*=j
  j+=1
 return a,n
@cache
def expr(w,p):
 a,b,c,d=matrix(p);k,D=squarefree((a-d)**2+4*b*c)
 x,y=F(a-d,2*c),F(k,2*c)
 a,b,c,d=matrix(w);u,v=a*x+b,a*y;z,s=c*x+d,c*y
 N=z*z-D*s*s
 return (u*z-v*s*D)/N,(v*z-u*s)/N,D
def verify(L,R):
 p,q=L;u,v=R
 assert q and v
 def d(i):
  if not i:return '3'
  if i<0:
   n=-i-1
   return p[n] if n<len(p) else q[(n-len(p))%len(q)]
  n=i-1
  return u[n] if n<len(u) else v[(n-len(u))%len(v)]
 def at(i,r):
  x=hv(''.join(d(i-j) for j in range(1,r+1)))
  y=hv(''.join(d(i+j) for j in range(1,r+1)))
  z=int(d(i));return z+x[0]+y[0],z+x[1]+y[1]
 def outward(i,k):
  x='';j=i+k
  def stable(j):return j<-len(p) if k<0 else j>len(u)
  while not stable(j):
   x+=d(j);j+=k
  per=''.join(d(j+k*h)for h in range(len(q) if k<0 else len(v)))
  return expr(x,per)
 def total(i):
  C={1:F(int(d(i)))}
  for k in (-1,1):
   a,b,D=outward(i,k);C[1]+=a;C[D]=C.get(D,F(0))+b
  return {k:v for k,v in C.items() if v}
 a,b=at(0,max(110,len(p),len(u)))
 for n in [15,22,30,46,60]:
  extent=(-len(p)-n-len(q),len(u)+n+len(v))
  out=[(at(j,n)[1],j) for j in range(extent[0],extent[1]+1)if j!=0]
  distinct=[(h,i) for (h,i) in out if h>=a]
  equals=[]
  if n>=22:
   equals=[i for h,i in distinct if h-a<F(1,10**10) and total(i)==total(0)]
  h,i=max((z for z in out if z[1] not in equals),default=(F(0),0))
  if a>h:return dict(certified=True,exact_arms=[L,R],radius=n,checked=len(out),rival_index=i,
   equal_centers=equals,expression={k:str(v) for k,v in total(0).items()},
   rival_bound=str(h),central=[str(a),str(b)],slack=float(a-h),approx=float(a))
 return dict(certified=False,arms=[L,R],lower=str(a),upper=str(b),failed_rival=i,rival_bound=str(h),slack=float(a-h))
j=json.loads(Path(sys.argv[1]).read_text())
a=[[verify(*r) for _,r,_ in W] for W in j['winners']]
print(json.dumps(a,indent=2))
