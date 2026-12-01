"""Exact Q(sqrt(d)) search for an independent marked 4.2 realization."""
from math import gcd,isqrt
from itertools import product
import json,sys
B=('131','31323','32313')
good=lambda s:not any(q in s for q in B)
def M(w):
 a,b,c,d=1,0,0,1
 for x in map(int,w):a,b,c,d=b,a+x*b,d,c+x*d
 return a,b,c,d
def comp(A,B):
 a,b,c,d=A;e,f,g,h=B
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def norm(a,b,c):
 g=gcd(gcd(a,b),c);g= -g if c<0 else g
 assert c!=0
 return a//g,b//g,c//g
def add(x,k):a,b,c=x;return norm(a+k*c,b,c)
def inv(x,N):a,b,c=x;return norm(a*c,-b*c,a*a-b*b*N)
def apply(P,x,N):
 a,b,c,d=P;u,v,w=x
 e,f,g,h=a*u+b*w,a*v,c*u+d*w,c*v
 return norm(e*g-f*h*N,f*g-e*h,g*g-h*h*N)
def sgn(x,N):
 a,b,c=x
 if a>=0 and b>=0:return 1 if a or b else 0
 if a<=0 and b<=0:return -1
 v=a*a-b*b*N
 return (1 if v>0 else -1)*(1 if a>0 else -1)
def represent(q,x,N):
 k=q;seen={};out=[]
 while len(out)<600:
  key=(x,k[-4:])
  if key in seen:
   t=seen[key]
   return ''.join(out[:t]),''.join(out[t:])
  seen[key]=len(out)
  z=inv(x,N)
  d=next((i for i in (1,2,3)if sgn(add(z,-i),N)>=0 and sgn(add(z,-i-1),N)<0),None)
  if d is None:return None
  k+=str(d)
  if not good(k[-5:]):return None
  out.append(str(d));x=add(z,-d)
roots=[r['root']for r in json.load(open(sys.argv[1]))['passed']]
n=0;ans=[]
for p,q in roots:
 qa,qb,qc,qd=M(q); h=comp((qd,-qb,-qc,qa),comp((-5,6,0,5),M(p)))
 for k in range(1,int(sys.argv[2])+1):
  for w in map(''.join,product('123',repeat=k)):
   if not good(p+w*5):continue
   a,b,c,d=M(w);D=(d-a)**2+4*b*c
   assert isqrt(D)**2!=D
   x=norm(a-d,1,2*c);y=apply(h,x,D);n+=1
   if sgn(y,D)<=0 or sgn(add(y,-1),D)>=0:continue
   out=represent(q,y,D)
   if out:ans.append(dict(left=[p,w],right=[q+out[0],out[1]],radical=D,x=x,y=y))
  if ans:break
 if ans:break
print(json.dumps(dict(tested=n,witnesses=ans),indent=2))
