"""Experimental exact certificate checker for shape-conditioned adaptive masks.

Each state carries its raw past-shape interval and K equal closed bins. Each
admitted leaf is a triangle in (q,z) for a specific state pair, sign and
shape-bin pair. Legal child maps act on raw shape by (a*r+c)/(b*r+d).
Split chosen parent shape regions at the exact preimages of every child bin;
test the convex image hull in the corresponding child-bin mask.
All proofs require separate legality/invariance validation of the input graph.
"""
from fractions import Fraction as F
from itertools import product
from tempfile import TemporaryDirectory
from pathlib import Path
import json,argparse
from hull_check import C,tri,split,intersects_interior,mat
from hull_adapt_check import Adaptive
from shape_conditioned_audit import preimage_bins,child_hull

class ShapeAdaptive(Adaptive):
 def __init__(self,graph,mask,toy=False):
  with open(mask) as f:
   A,Q,Z,q,z,K,shift,n=next(f).split()
   A,Q,Z,K,shift,n=map(int,(A,Q,Z,K,shift,n))
   assert 1<=K<=100 and 2<=shift<=20 and n>0
   count=4*A*A*Q*Z
   keys=[int(next(f)) for _ in range(n)];assert not f.read().strip()
  self.kshape=K;self.shift=shift;self.mask=(1<<shift)-1
  self.K=set(keys);assert len(self.K)==n
  self.ancestors=set()
  for k in keys:
   b,t=self.decode(k)
   assert 0<=b<count*K*K and t>0
   while t>1:
    t//=4;assert t>0
    a=self.key(b,t);assert a not in self.K
    self.ancestors.add(a)
   assert t==1
  with TemporaryDirectory() as td:
   p=Path(td)/'zero-mask'
   with open(p,'wb') as f:
    f.write(f'{A} {Q} {Z} {q} {z}\n'.encode());f.write(bytes(count))
   C.__init__(self,graph,p,toy)
  del self.B
  self.bins=[]
  for state in self.S:
   r,s=state[3:5]
   self.bins.append([r+(s-r)*k/K for k in range(K+1)])
  self.raw=[]
  if toy:
   assert self.N==1
   txt=Path(graph).read_text().splitlines()
   self.raw.append([tuple(map(int,row.split()[2:])) for row in txt[2:]]+[(1,0,0,1)])
   # The fixed toy maps also preserve this artificial raw shape enclosure.
   r,s=self.S[0][3:5]
   from shape_conditioned_audit import past
   for M in self.raw[0]:
    assert r<=past(M,r)<=s and r<=past(M,s)<=s
  else:
   for E in self.M:
    self.raw.append([mat('' if w in ('~','-') else w) for _,w,_ in E])
  self.child_shape_pieces=0

 def shape_decode(self,b):
  b,r=divmod(b,self.kshape);b,l=divmod(b,self.kshape)
  return b,l,r
 def shape_id(self,b,l,r):return (b*self.kshape+l)*self.kshape+r
 def domain(self,k):
  b,n=self.decode(k);b,_,_=self.shape_decode(b)
  return super().domain(self.key(b,n))
 def normalize(self,i,r):
  _,a,b,*_=self.S[i]
  return r*(b-a)/(2+r*(b+a))
 def monotone_shape(self,i,j,s,T,P):
  for r,t,p in product(P[:2],P[2:],T):
   A,B,C,D=self.H(self.normalize(i,r),self.normalize(j,t),*p,s)
   assert abs(A)<min(B,abs(C)),('nonmonotone on shape bin',i,j,s,P)
 def check_image_shape(self,i,j,s,T,P,a,b):
  u,w,L=self.M[i][a];v,z,R=self.M[j][b]
  assert not(w=='-' and z=='-')
  Lparts=preimage_bins(self.raw[i][a],P[:2],self.bins[u])
  Rparts=preimage_bins(self.raw[j][b],P[2:],self.bins[v])
  for (l,lp),(r,rp) in product(Lparts,Rparts):
   base,H=child_hull(self,T,a,b,(*lp,*rp),i,j,s)
   assert base[:2]==(u,v)
   xl,xh=min(p[0] for p in H),max(p[0] for p in H)
   yl,yh=min(p[1] for p in H),max(p[1] for p in H)
   def visit(base,node,T):
    if not intersects_interior(H,T):return 0
    k=self.key(base,node)
    if k in self.K:return 1
    assert k in self.ancestors,('missing conditioned child',self.shape_decode(base), node)
    return sum(visit(base,node*4+c,U) for c,U in enumerate(split(T)))
   hits=0
   for q in range(xl.__floor__(),xh.__ceil__()):
    for z in range(yl.__floor__(),yh.__ceil__()):
     for t in (0,1):
      orig=self.id(*base,q,z,t)
      hits+=visit(self.shape_id(orig,l,r),1,tri(q,z,t))
   assert hits>0
   self.child_shape_pieces+=1;self.hull_hits+=hits

 def row(self,k,parts):
  b,_=self.decode(k);base,l,r=self.shape_decode(b)
  i,j,s,*_=self.dec(base);T=self.domain(k)
  B=(*self.bins[i][l:l+2],*self.bins[j][r:r+2])
  self.monotone_shape(i,j,s,T,B)
  ps0=None;seen=set()
  for pi,ti,ps,leafs in parts:
   assert ps>=1 and 0<=pi<ps and 0<=ti<ps
   if ps0 is None:ps0=ps
   assert ps==ps0 and (pi,ti) not in seen;seen.add((pi,ti))
   l,h,r,u=B;D=((h-l)/ps,(u-r)/ps)
   P=(l+D[0]*pi,l+D[0]*(pi+1),r+D[1]*ti,r+D[1]*(ti+1))
   leaves={n:(a,b) for a,b,n in leafs};assert len(leaves)==len(leafs)>0
   used=set()
   def traverse(T,node=1,depth=0):
    assert depth<=10
    if node in leaves:
     a,b=leaves[node];assert 0<=a<len(self.M[i]) and 0<=b<len(self.M[j])
     self.check_image_shape(i,j,s,T,P,a,b)
     used.add(node);self.leaves+=1;self.max_depth=max(self.max_depth,depth)
    else:
     for m,V in enumerate(split(T)):traverse(V,node*4+m,depth+1)
   traverse(T);assert used==set(leaves)
  assert ps0 is not None and seen==set(product(range(ps0),repeat=2))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('mask');p.add_argument('proof');p.add_argument('--affine-toy',action='store_true')
 a=p.parse_args();x=ShapeAdaptive(a.graph,a.mask,a.affine_toy);x.prove(a.proof);print(json.dumps({'child_shape_pieces':x.child_shape_pieces}))
