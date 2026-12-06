"""A small exact checker for polyhedral bilinear CF relations.
The code is a prototype; callers must independently justify grammar/seams.
For a full closed certificate each leaf advances BOTH arms.
"""
from fractions import Fraction as F
from itertools import product

def value(v,x,y):
 a,b,c,d=v
 return a*x*y+b*x+c*y+d
def act(v,i,k):
 a,b,c,d=v
 return (c,d,a+k*c,b+k*d)if i==0 else (b,a+k*b,d,c+k*d)
def follow(v,l,r):
 for i,w in enumerate((l,r)):
  for d in w:v=act(v,i,int(d))
 return v
def mid(a,b):return tuple(F(x+y,2) for x,y in zip(a,b))
def signs(group,p,q):
 return all(value(v,*p)<=0<=value(v,*q)for v in group)
def solve_rays(v,ray):
 """Full column rank, arbitrary nonnegative conic weights."""
 n=len(ray)
 assert 1<=n<=4
 A=[list(map(F,row))+[F(v[i])] for i,row in enumerate(zip(*ray))]
 for j in range(n):
  i=next((i for i in range(j,4)if A[i][j]),None)
  if i is None:return None
  A[j],A[i]=A[i],A[j];p=A[j][j];A[j]=[x/p for x in A[j]]
  for i in range(4):
   if i==j or not A[i][j]:continue
   c=A[i][j];A[i]=[x-c*y for x,y in zip(A[i],A[j])]
 if any(A[i][-1] for i in range(n,4)):return None
 return [a[-1]for a in A[:n]]
def in_cone(v,rays):
 a=solve_rays(v,rays)
 return a is not None and min(a)>=0

def replay(node,rays,states,grammar,both=True):
 if 'split' in node:
  i,j=node['split']
  assert 0<=i<j<len(rays)
  m=mid(rays[i],rays[j])
  r0=list(rays);r1=list(rays);r0[j]=m;r1[i]=m
  return replay(node['left'],r0,states,grammar,both)+replay(node['right'],r1,states,grammar,both)
 l,r=node['move'];dest=states[node['dest']]
 assert (bool(l) and bool(r)) if both else (bool(l) or bool(r))
 assert grammar(l,r,node['dest'])
 assert all(in_cone(follow(v,l,r),dest) for v in rays)
 return 1

def polar(u,v):
 a,b,c,d=u;e,f,g,h=v
 return a*h+e*d-b*g-f*c
def nondegenerate(rays):
 # All conic weights are nonnegative. Mixed determinant polar terms
 # having one strict sign certify uniform separation from rank one.
 for sign in (1,-1):
  a=min(sign*polar(u,v)for u in rays for v in rays)
  if a>0:return sign,a
 raise AssertionError('cone not certified away from determinant zero')

def check_closed(states,tests,corners,grammar):
 assert len(states)==len(tests)==len(corners)>0
 for rays,(p,q) in zip(states,corners):
  assert signs(rays,p,q)
  nondegenerate(rays)
 # A one-sided move is fine: a fixed determinant and separation from
 # rank one bound unnormalized coefficients along the path. If either
 # side grows only finitely, invertibility forces the other side's
 # continuant product to be bounded, a contradiction.
 return sum(replay(test,rays,states,lambda l,r,j:grammar(i,l,r,j),False) for i,(test,rays) in enumerate(zip(tests,states)))
