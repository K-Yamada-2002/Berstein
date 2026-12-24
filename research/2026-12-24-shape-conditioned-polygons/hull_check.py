#!/usr/bin/env python3
"""Exact verifier of a fixed physical q,z triangular mask and split-tree receipts.

No search. Run trie_audit.py separately for CF path legality, exact state hulls,
past-shape invariance and nonzero progress. This verifier checks all rows,
shape boxes, subdivision leaves, and containment of all image hulls in the
same admitted mask. Affine toy control is explicitly not a CF result.
"""
import argparse,json,sys
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from collections import Counter
def mat(w):
 a,b,c,d=1,0,0,1
 for x in map(int,w):a,b,c,d=b,a+x*b,d,c+x*d
 return a,b,c,d
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B
 return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def tr(M):a,b,c,d=M;return a,c,b,d
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def hull(pts):
 P=sorted(set(pts));L=[];R=[]
 for p in P:
  while len(L)>1 and cross(L[-2],L[-1],p)<=0:L.pop()
  L.append(p)
 for p in reversed(P):
  while len(R)>1 and cross(R[-2],R[-1],p)<=0:R.pop()
  R.append(p)
 return L[:-1]+R[:-1]
def intersects_interior(H,T):
 # Standard separating axis theorem for full-dimensional convex polygons.
 for A,B in ((H,T),(T,H)):
  for a,b in zip(A,A[1:]+A[:1]):
   if max(cross(a,b,p) for p in B)<=0:return False
 return True
def midpoint(a,b):return tuple((x+y)/2 for x,y in zip(a,b))
def split(T):
 a,b,c=T;d,e,f=midpoint(a,b),midpoint(b,c),midpoint(c,a)
 return [(a,d,f),(d,b,e),(f,e,c),(d,e,f)]
def tri(x,y,t):
 x,y=F(x),F(y)
 return [(x,y),(x+1,y),(x+1,y+1)] if not t else [(x,y),(x+1,y+1),(x,y+1)]
class C:
 def __init__(self,path,mask,toy=False):
  txt=Path(path).read_text().splitlines();self.N,U=map(int,txt[0].split())
  self.S=[];self.M=[];k=1
  for i in range(self.N):
   name,a,b,r,s,n=txt[k].split();k+=1
   a,b,r,s=map(lambda v:F(int(v),U),(a,b,r,s))
   assert 0<=a<b<=1 and 0<=r<=s<=1
   self.S.append((name,a,b,r,s,r*(b-a)/(2+r*(b+a)),s*(b-a)/(2+s*(b+a))))
   v=[]
   for j in range(int(n)):
    k_,w,*m=txt[k].split();k+=1;k_=int(k_);m=tuple(map(int,m))
    assert 0<=k_<self.N
    if toy:
     assert self.N==1 and (w,m) in [('11',(2,0,0,5)),('22',(2,3,0,5)),('11',(3,0,0,5)),('22',(3,2,0,5))]
     assert (r,s) in [(F(0),F(0)),(F(0),F(1,1000))]
    else:
     assert m==mat('' if w=='~' else w)
    v.append((k_,w,m))
   self.M.append(v)
  assert k==len(txt)
  for i,E in enumerate(self.M):
   _,a,b,r,s,_,_=self.S[i]
   frm=(2,-(a+b),0,b-a)
   for k,(j,w,m) in enumerate(E):
    _,l,h,_,_,_,_=self.S[j]
    to=(h-l,h+l,0,2);E[k]=(j,w,mul(mul(frm,m),to))
   E.append((i,'-',(1,0,0,1)))
  with open(mask,'rb') as f:
   N,Q,Z,q,z=f.readline().decode().split()
   assert int(N)==self.N
   self.Q,self.Z=int(Q),int(Z);self.q0,self.z0=F(q),F(z)
   self.B=f.read()
  assert len(self.B)==4*self.N*self.N*self.Q*self.Z and set(self.B)<={0,1}
  assert 0<self.q0<F(1,2) and 0<self.z0<1
  self.dx=(1-2*self.q0)/self.Q;self.dy=2*self.z0/self.Z
  self.leaves=0;self.hull_hits=0;self.max_depth=0
 def id(self,i,j,s,q,z,t):
  return (((((i*self.N+j)*2+s)*self.Q+q)*self.Z+z)*2+t)
 def dec(self,i):
  i,t=divmod(i,2);i,z=divmod(i,self.Z);i,q=divmod(i,self.Q);i,s=divmod(i,2);i,j=divmod(i,self.N)
  return i,j,s,q,z,t
 def H(self,r,t,x,y,s):
  e=(-1)**s;q=self.q0+self.dx*x;z=-self.z0+self.dy*y
  assert 1-e*r*t>0
  # Multiply by positive denominator explicitly. Affine in q,z and
  # multi-affine in independent r,t at fixed q,z.
  d=1-e*r*t;A=t*(1-q)+r*e*q-r*t*z
  return A,(1-q)*d,e*q*d,z*d-e*A
 def monotone(self,i,j,s,T):
  *_,l,h=self.S[i];*_,a,b=self.S[j]
  for r,t,p in product((l,h),(a,b),T):
   A,B,C,D=self.H(r,t,*p,s)
   assert abs(A)<min(B,abs(C)),(i,j,s,T,'nonmonotone')
 def check_image(self,i,j,s,T,P,a,b):
  u,w,L=self.M[i][a];v,z,R=self.M[j][b]
  assert not (w=='-' and z=='-')
  e=1 if w in ('-','~') else (-1)**len(w)
  eps=(-1)**s*e*(1 if z in ('-','~') else (-1)**len(z))
  V=[]
  for r,t,p in product(P[:2],P[2:],T):
   A,B,C,D=mul(mul(tr(L),self.H(r,t,*p,s)),R)
   d=e*(B+eps*C);assert d>0,('nonpositive_den',i,j,s,a,b)
   X=(e*eps*C/d-self.q0)/self.dx
   Y=(e*(D+eps*A)/d+self.z0)/self.dy
   assert 0<=X<=self.Q and 0<=Y<=self.Z,('outside',i,j,s,a,b,str(X),str(Y))
   V.append((X,Y))
  H=hull(V);assert len(H)>=3 and cross(H[0],H[1],H[2])>0
  xl,xh=min(p[0] for p in H),max(p[0] for p in H)
  yl,yh=min(p[1] for p in H),max(p[1] for p in H)
  deps=0
  for q in range(xl.__floor__(),xh.__ceil__()):
   for z in range(yl.__floor__(),yh.__ceil__()):
    for t in (0,1):
     k=self.id(u,v,int(eps<0),q,z,t)
     if not self.B[k] and intersects_interior(H,tri(q,z,t)):
      raise AssertionError(('missing_child',self.dec(k),i,j,s,a,b))
     # Count exact touched dependency only in receipt stats if requested.
     if self.B[k] and intersects_interior(H,tri(q,z,t)):deps+=1
  assert deps>0
  self.hull_hits+=deps
 def row(self,k,parts):
  i,j,s,q,z,t=self.dec(k)
  T=tri(q,z,t);self.monotone(i,j,s,T)
  ps0=None;seen=set()
  for pi,ti,ps,leafs in parts:
   assert ps>=1 and 0<=pi<ps and 0<=ti<ps
   if ps0 is None:ps0=ps
   assert ps==ps0 and (pi,ti) not in seen
   seen.add((pi,ti))
   *_,l,h=self.S[i];*_,r,u=self.S[j]
   D=((h-l)/ps,(u-r)/ps)
   P=(l+D[0]*pi,l+D[0]*(pi+1),r+D[1]*ti,r+D[1]*(ti+1))
   leaves={n:(a,b) for a,b,n in leafs};assert len(leaves)==len(leafs)>0
   used=set()
   def traverse(T,node=1,depth=0):
    assert depth<=10
    if node in leaves:
     a,b=leaves[node];assert 0<=a<len(self.M[i])and 0<=b<len(self.M[j])
     self.check_image(i,j,s,T,P,a,b);used.add(node);self.leaves+=1;self.max_depth=max(self.max_depth,depth)
    else:
     for m,V in enumerate(split(T)):traverse(V,node*4+m,depth+1)
   traverse(T)
   assert used==set(leaves)
  assert ps0 is not None and seen==set(product(range(ps0),repeat=2))
 def prove(self,receipt):
  def records():
   with open(receipt) as f:
    n=int(next(f));assert n==sum(self.B)>0
    for _ in range(n):
     k,ps=map(int,next(f).split());parts=[]
     for _ in range(ps):
      pi,ti,p,c=map(int,next(f).split())
      leaves=[tuple(map(int,next(f).split())) for _ in range(c)]
      parts.append((pi,ti,p,leaves))
     yield k,parts
    assert not f.read().strip()
  seen=set()
  for k,P in records():
   assert 0<=k<len(self.B) and self.B[k] and k not in seen
   self.row(k,P);seen.add(k)
  assert len(seen)==sum(self.B)
  print(json.dumps({'complete_mask_verified':True,'triangles':len(seen),'leaf_images':self.leaves,
    'intersected_child_triangles':self.hull_hits,'max_triangle_subdivision_depth':self.max_depth},sort_keys=True))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('mask');p.add_argument('proof');p.add_argument('--affine-toy',action='store_true')
 a=p.parse_args();c=C(a.graph,a.mask,a.affine_toy);c.prove(a.proof)
