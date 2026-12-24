#!/usr/bin/env python3
"""Exact verifier of a canonical arm-exchange-symmetric shape-mask.
The mathematical symmetry follows from multiplying H^T by eps:
(q,z,eps,r,s) -> (1-q,eps*z,eps,s,r). Each mirrored row uses the
swapped donor moves; same graph both arms and the two shape bins swap.
The verifier expands admitted masks, checks inverse involution and
all canonical rows' images against that expanded mask. No proof claim
if some admitted canonical row is omitted; separate graph and input
physical root obligations remain.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction as F
from itertools import product
import argparse,json
from shape_hull_check import ShapeAdaptive
from hull_check import tri,split,intersects_interior
from shape_conditioned_audit import preimage_bins,child_hull
from inverse_fragment_check import row,rows
from hybrid_exact import regular_rows

class Symmetry:
 def __init__(self,N,Q,Z,K,sh):
    self.N,self.Q,self.Z,self.K,self.sh=N,Q,Z,K,sh
    assert Q%2==0
    self.allmask=(1<<sh)-1
    self.nodes={}
    # Local exact triangle vertex permutation and induced midpoint tree map.
    for s,t,rising in product(range(2),range(2),(False,True)):
       if s and not rising:continue
       T=self.local(0,0,t,rising)
       U=self.local(0,0,1-t if s else t,True if s else not rising)
       def sw(T):return [(1-x,1-y if s else y)for x,y in T]
       def rec(T,U,n,m):
          assert set(sw(T))==set(U)
          self.nodes[s,rising,t,n]=m
          if 4*n+3>self.allmask:return
          V,W=split(T),split(U)
          for i,V0 in enumerate(V):
             j,=[j for j,W0 in enumerate(W)if set(sw(V0))==set(W0)]
             rec(V0,W[j],4*n+i,4*m+j)
       rec(T,U,1,1)
 @staticmethod
 def local(x,y,t,rising):
    x,y=F(x),F(y)
    if rising:return tri(x,y,t)
    if not t:return [(x,y),(x+1,y),(x,y+1)]
    return [(x+1,y),(x+1,y+1),(x,y+1)]
 def rising(self,i,j,s,q):
    return bool(s or i<j or i==j and q<self.Q//2)
 def decode(self,k):
    b,n=divmod(k,1<<self.sh);b,r=divmod(b,self.K);b,l=divmod(b,self.K)
    b,t=divmod(b,2);b,z=divmod(b,self.Z);b,q=divmod(b,self.Q);b,s=divmod(b,2);i,j=divmod(b,self.N)
    assert 0<=i<self.N and n>=1
    return i,j,s,q,z,t,l,r,n
 def encode(self,i,j,s,q,z,t,l,r,n):
    return (((((((i*self.N+j)*2+s)*self.Q+q)*self.Z+z)*2+t)*self.K+l)*self.K+r)*(1<<self.sh)+n
 def mirror(self,k):
    i,j,s,q,z,t,l,r,n=self.decode(k)
    m=self.nodes[s,self.rising(i,j,s,q),t,n]
    return self.encode(j,i,s,self.Q-1-q,self.Z-1-z if s else z,1-t if s else t,r,l,m)
 def domain(self,k):
    i,j,s,q,z,t,l,r,n=self.decode(k);T=self.local(q,z,t,self.rising(i,j,s,q))
    path=[]
    while n>1:path.append(n%4);n//=4
    for child in reversed(path):T=split(T)[child]
    return T
 def mirror_check(self,k):
    i,j,s,*_=self.decode(k);m=self.mirror(k);assert self.mirror(m)==k and m!=k
    V=[(self.Q-x,self.Z-y if s else y)for x,y in self.domain(k)]
    assert set(V)==set(self.domain(m))
    return m
class SymShape(ShapeAdaptive):
 def __init__(self,graph,mask,toy=False):
    with open(mask)as f:
       A,Q,Z,q,z,K,sh,n=next(f).split();A,Q,Z,K,sh,n=map(int,(A,Q,Z,K,sh,n));keys=[int(next(f))for _ in range(n)];assert not f.read().strip()
    self.sym=Symmetry(A,Q,Z,K,sh);self.canonical=set(keys);assert len(self.canonical)==n
    full=set()
    for k in self.canonical:
       m=self.sym.mirror_check(k);assert k<m and k not in full and m not in full
       full|={m,k}
    with TemporaryDirectory()as td:
       p=Path(td)/'expanded';p.write_text(f'{A} {Q} {Z} {q} {z} {K} {sh} {len(full)}\n'+'\n'.join(map(str,sorted(full)))+'\n')
       super().__init__(graph,p,toy)
 def domain(self,k):return self.sym.domain(k)
 def check_image_shape(self,i,j,s,T,P,a,b):
    u,w,L=self.M[i][a];v,z,R=self.M[j][b];assert not(w=='-' and z=='-')
    Lparts=preimage_bins(self.raw[i][a],P[:2],self.bins[u]);Rparts=preimage_bins(self.raw[j][b],P[2:],self.bins[v])
    for (l,lp),(r,rp)in product(Lparts,Rparts):
       dest,H=child_hull(self,T,a,b,(*lp,*rp),i,j,s);assert dest[:2]==(u,v)
       xl,xh=min(p[0]for p in H),max(p[0]for p in H);yl,yh=min(p[1]for p in H),max(p[1]for p in H)
       def visit(key,T):
          if not intersects_interior(H,T):return 0
          if key in self.K:return 1
          assert key in self.ancestors,('missing symmetric child',self.sym.decode(key))
          base,n=self.decode(key)
          return sum(visit(self.key(base,n*4+c),U)for c,U in enumerate(split(T)))
       hit=0
       for q in range(xl.__floor__(),xh.__ceil__()):
          for z in range(yl.__floor__(),yh.__ceil__()):
             for t in (0,1):
                key=self.key(self.shape_id(self.id(*dest,q,z,t),l,r),1)
                hit+=visit(key,self.domain(key))
       assert hit>0
       self.child_shape_pieces+=1;self.hull_hits+=hit
def main():
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('mask');p.add_argument('ordinary');p.add_argument('inverse');p.add_argument('--affine-toy',action='store_true');p.add_argument('--mirror-ordinary',action='store_true')
 a=p.parse_args();c=SymShape(a.graph,a.mask,a.affine_toy);seen=set();normal=inver=poly=constraints=mirrored=0
 def mirror_node(k,node):
    s=c.sym.decode(k)[2];T=c.domain(k);U=c.domain(c.sym.mirror(k));path=[]
    while node>1:path.append(node%4);node//=4
    out=1
    for i in reversed(path):
       T=split(T)[i];V=split(U)
       T0={(c.Q-x,c.Z-y if s else y)for x,y in T}
       j,=[j for j,R in enumerate(V)if set(R)==T0]
       U=V[j];out=4*out+j
    return out
 for k,P in regular_rows(a.ordinary):
    assert k in c.canonical and k not in seen;seen.add(k);c.row(k,P);normal+=1
    if a.mirror_ordinary:
       c.row(c.sym.mirror(k),[(ti,pi,ps,[(b,a_,mirror_node(k,node))for a_,b,node in V])for pi,ti,ps,V in P]);mirrored+=1
 for k,P in rows(a.inverse):
    assert k in c.canonical and k not in seen;seen.add(k);R=row(c,k,P,True);inver+=1;poly+=R['polygons'];constraints+=R['constraints']
 assert seen==c.canonical
 print(json.dumps({'complete_canonical_mask_verified':True,'canonical_rows':len(seen),'expanded_rows':len(c.K),'ordinary_rows':normal,'explicit_mirrored_ordinary_rows':mirrored,'inverse_rows':inver,'inverse_polygons':poly,'inverse_constraints':constraints,'child_shape_pieces':c.child_shape_pieces,'child_intersections':c.hull_hits,'affine_toy':a.affine_toy}))
if __name__=='__main__':main()
