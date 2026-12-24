"""Independent exact checker for adaptive grid closures (experimental).
Requires same rational chart/transition validation as hull_check and replaces
only the fixed child mask by a prefix-free triangular quadtree.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from tempfile import TemporaryDirectory
import argparse,json
from hull_check import C, tri, split, hull, cross, mul, tr, intersects_interior

class Adaptive(C):
 def __init__(self,graph,mask,toy=False):
  with open(mask) as f:
   A,Q,Z,q,z,shift,n=next(f).split()
   A,Q,Z,shift,n=map(int,(A,Q,Z,shift,n));assert 2<=shift<=20 and n>0
   count=4*A*A*Q*Z
   keys=[int(next(f)) for _ in range(n)];assert not f.read().strip()
  self.shift=shift;self.mask=(1<<shift)-1
  self.K=set(keys);assert len(self.K)==n
  self.ancestors=set()
  for k in keys:
   b,t=self.decode(k)
   assert 0<=b<count and t>0
   while t>1:
    t//=4;assert t>0
    a=self.key(b,t);assert a not in self.K
    self.ancestors.add(a)
   assert t==1
  # Existing fixed-mask reader is solely for validated graph/grid metadata.
  with TemporaryDirectory() as tmp:
   p=Path(tmp)/'zero-mask'
   with open(p,'wb') as f:
    f.write(f'{A} {Q} {Z} {q} {z}\n'.encode())
    f.write(bytes(count))
   super().__init__(graph,p,toy)
  del self.B

 def decode(self,k):return k>>self.shift,k&self.mask
 def key(self,b,t):assert 0<t<=self.mask;return (b<<self.shift)|t
 def domain(self,k):
  b,node=self.decode(k)
  *_,q,z,t=self.dec(b);T=tri(q,z,t);path=[]
  while node>1:path.append(node%4);node//=4
  assert node==1
  for a in reversed(path):T=split(T)[a]
  return T

 def check_image(self,i,j,s,T,P,a,b):
  u,w,L=self.M[i][a];v,z,R=self.M[j][b]
  assert not(w=='-' and z=='-')
  e=1 if w in ('-','~') else (-1)**len(w)
  eps=(-1)**s*e*(1 if z in ('-','~') else (-1)**len(z))
  V=[]
  for r,t,p in product(P[:2],P[2:],T):
   A,B,C,D=mul(mul(tr(L),self.H(r,t,*p,s)),R)
   den=e*(B+eps*C);assert den>0
   X=(e*eps*C/den-self.q0)/self.dx
   Y=(e*(D+eps*A)/den+self.z0)/self.dy
   assert 0<=X<=self.Q and 0<=Y<=self.Z
   V.append((X,Y))
  H=hull(V);assert len(H)>=3 and cross(H[0],H[1],H[2])>0
  xl,xh=min(p[0] for p in H),max(p[0] for p in H)
  yl,yh=min(p[1] for p in H),max(p[1] for p in H)
  def visit(base,node,T):
   if not intersects_interior(H,T):return 0
   k=self.key(base,node)
   if k in self.K:return 1
   assert k in self.ancestors,('missing adaptive child',self.dec(base),node)
   return sum(visit(base,node*4+c,S) for c,S in enumerate(split(T)))
  deps=0
  for q in range(xl.__floor__(),xh.__ceil__()):
   for z in range(yl.__floor__(),yh.__ceil__()):
    for t in (0,1):
     deps+=visit(self.id(u,v,int(eps<0),q,z,t),1,tri(q,z,t))
  assert deps>0;self.hull_hits+=deps

 def row(self,k,parts):
  b,_=self.decode(k);i,j,s,*_=self.dec(b)
  T=self.domain(k);self.monotone(i,j,s,T)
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
     a,b=leaves[node];assert 0<=a<len(self.M[i]) and 0<=b<len(self.M[j])
     self.check_image(i,j,s,T,P,a,b);used.add(node);self.leaves+=1
     self.max_depth=max(self.max_depth,depth)
    else:
     for m,V in enumerate(split(T)):traverse(V,node*4+m,depth+1)
   traverse(T);assert used==set(leaves)
  assert ps0 is not None and seen==set(product(range(ps0),repeat=2))

 def prove(self,receipt):
  seen=set()
  with open(receipt) as f:
   assert int(next(f))==len(self.K)
   for _ in range(len(self.K)):
    k,n=map(int,next(f).split());assert k in self.K and k not in seen
    parts=[]
    for _ in range(n):
     pi,ti,p,c=map(int,next(f).split())
     parts.append((pi,ti,p,[tuple(map(int,next(f).split())) for _ in range(c)]))
    self.row(k,parts);seen.add(k)
   assert not f.read().strip()
  assert seen==self.K
  print(json.dumps({'complete_adaptive_mask_verified':True,'triangles':len(seen),
   'leaf_images':self.leaves,'intersected_child_triangles':self.hull_hits,
   'refined_ancestors':len(self.ancestors),'max_triangle_subdivision_depth':self.max_depth},sort_keys=True))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('mask');p.add_argument('proof');p.add_argument('--affine-toy',action='store_true')
 a=p.parse_args();Adaptive(a.graph,a.mask,a.affine_toy).prove(a.proof)
