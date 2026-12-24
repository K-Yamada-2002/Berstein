"""Independent rational positive-area polygon-clipping audit of the local tests.
No imports from the candidate search or either exact mask checker.
For this fixed Short13 donor the raw past updates are r and 1/(2+s).
"""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from pathlib import Path
import json,argparse

def mul(M,N):
 a,b,c,d=M;e,f,g,h=N
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def turn(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def convex(P):
 P=sorted(set(P));chain=[]
 for seq in (P,P[::-1]):
  out=[]
  for p in seq:
   while len(out)>1 and turn(out[-2],out[-1],p)<=0:out.pop()
   out.append(p)
  chain+=out[:-1]
 assert len(chain)>=3 and turn(*chain[:3])>0
 return chain
def twice_area(P):
 if len(P)<3:return 0
 return sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(P,P[1:]+P[:1]))
def clip(P,a,b):
 if not P:return []
 out=[]
 for p,q in zip(P,P[1:]+P[:1]):
  u,v=turn(a,b,p),turn(a,b,q)
  if u>=0:out.append(p)
  if (u<0<v)or(v<0<u):
   t=u/(u-v);out.append(tuple(x+t*(y-x) for x,y in zip(p,q)))
 return out
def intersect(P,T):
 for a,b in zip(T,T[1:]+T[:1]):
  P=clip(P,a,b)
  if len(P)<3:return []
 return P if twice_area(P)>0 else []
def mid(a,b):return tuple((x+y)/2 for x,y in zip(a,b))
def sub(T):
 a,b,c=T;d,e,f=mid(a,b),mid(b,c),mid(c,a)
 return [[a,d,f],[d,b,e],[f,e,c],[d,e,f]]
def tri(q,z,t):
 a,b,c,d=(F(q),F(z)),(F(q+1),F(z)),(F(q+1),F(z+1)),(F(q),F(z+1))
 return [a,b,c] if t==0 else [a,c,d]
# Fixed one-state input. Directly validate the geometry used.
G=Path('subset18only.graph').read_text().splitlines()
n,U=map(int,G[0].split());assert n==1
name,A,B,R,S,N=G[1].split();assert int(N)==len(G)-2
A,B,R,S=map(lambda v:F(int(v),U),(A,B,R,S))
assert '0 2 0 1 1 2' in G[2:]
with open('tri18-r0-1.mask','rb') as f:
 n,Q,Z,q0,z0=f.readline().decode().split();n,Q,Z=int(n),int(Q),int(Z);q0,z0=F(q0),F(z0);mask=f.read()
assert n==1 and Q==16 and Z==96 and len(mask)==4*Q*Z
dx=(1-2*q0)/Q;dy=2*z0/Z
# Direct continued-fraction conjugation of `2` by interval midpoint/halfwidth.
m=(A+B)/2;h=(B-A)/2
Rmat=mul(mul((1,-m,0,h),(0,1,1,2)),(h,m,0,1))
def image(T,rs,ss):
 V=[]
 for r,s,(x,y) in product(rs,ss,T):
  rho=r*h/(1+r*m);sigma=s*h/(1+s*m)
  q=q0+x*dx;z=-z0+y*dy
  # Parent sign minus; raw coefficients multiplied by the physical positive denominator.
  p=1+rho*sigma;aa=sigma*(1-q)-rho*q-rho*sigma*z
  H=(aa,(1-q)*p,-q*p,z*p+aa)
  a,b,c,d=mul(H,Rmat);den=b+c
  assert den>0
  X=(c/den-q0)/dx;Y=((d+a)/den+z0)/dy
  assert 0<=X<=Q and 0<=Y<=Z
  V.append((X,Y))
 return convex(V)

def occupied(H,depth):
 xl,xh=min(x for x,y in H),max(x for x,y in H)
 yl,yh=min(y for x,y in H),max(y for x,y in H)
 out=set();coarse=set()
 def descend(C,T,path,depth,b):
  if depth==0:out.add((b,path));return
  for k,U in enumerate(sub(T)):
   J=intersect(C,U)
   if J:descend(J,U,4*path+k,depth-1,b)
 for q in range(xl.__floor__(),xh.__ceil__()):
  for z in range(yl.__floor__(),yh.__ceil__()):
   for t in (0,1):
    b=(q*Z+z)*2+t;T=tri(q,z,t);C=intersect(H,T)
    if C:
     assert mask[b];coarse.add(b);descend(C,T,1,depth,b)
 assert out
 return coarse,out

def main(K,depth):
 bins=[R+(S-R)*k/K for k in range(K+1)]
 left=[(k,(x,y))for k,(x,y)in enumerate(zip(bins,bins[1:]))]
 p,q=1/(2+S),1/(2+R);assert R<=p<q<=S
 right=[]
 for k,(x,y)in enumerate(zip(bins,bins[1:])):
  a,b=max(p,x),min(q,y)
  if a<b:right.append((k,(1/b-2,1/a-2)))
 right_parts=sorted(v for _,v in right)
 assert right_parts[0][0]==R and right_parts[-1][1]==S
 assert all(a[1]==b[0]for a,b in zip(right_parts,right_parts[1:]))
 coarse=set();unif=set();conditional=defaultdict(set)
 for t in (0,1):
  T=tri(7,54,t)
  c,o=occupied(image(T,(R,S),(R,S)),depth);coarse|=c;unif|=o
  for (l,rr),(r,ss) in product(left,right):
   c,o=occupied(image(T,rr,ss),depth);conditional[l,r]|=o
 assert all(v<=unif for v in conditional.values())
 print(json.dumps({'independent_polygon_clipping':True,'closed_table':False,
  'K':K,'depth':depth,'coarse':len(coarse),'uniform_leaves':len(unif),
  'conditioned_counts':{str(k):len(v)for k,v in sorted(conditional.items())},
  'conditional_total':sum(map(len,conditional.values())),
  'uniform_total':len(conditional)*len(unif)},sort_keys=True))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--K',type=int,default=4);p.add_argument('--depth',type=int,default=2);a=p.parse_args();main(a.K,a.depth)
