"""Exact local demonstration of child-state shape conditioning.
Not a closed-cover search/checker; no interval claim.
"""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from hull_check import C,mat,mul,tr,hull,cross,tri,split,intersects_interior
from argparse import ArgumentParser
import json

def past(M,r):
 a,b,c,d=M
 assert b*r+d>0
 return (a*r+c)/(b*r+d)
def inverse(M,s):
 a,b,c,d=M
 assert b*s!=a
 return (c-d*s)/(b*s-a)

def preimage_bins(M,interval,bins):
 """Positive-length child-bin preimages cover the parent closed interval."""
 a,b=interval;assert a<=b
 p,q=sorted((past(M,a),past(M,b)))
 assert bins[0]<=p<=q<=bins[-1]
 out=[]
 if p==q:
  for i,(x,y) in enumerate(zip(bins,bins[1:])):
   if x<=p<=y:return [(i,interval)]
  raise AssertionError('uncovered point')
 for i,(x,y) in enumerate(zip(bins,bins[1:])):
  lo,hi=max(p,x),min(q,y)
  if lo>=hi:continue
  s,t=sorted((inverse(M,lo),inverse(M,hi)))
  assert a<=s<t<=b
  assert sorted((past(M,s),past(M,t)))==[lo,hi]
  out.append((i,(s,t)))
 seg=sorted(v for i,v in out);assert seg[0][0]==a and seg[-1][-1]==b
 assert all(left[1]==right[0] for left,right in zip(seg,seg[1:]))
 return out

def child_hull(x,T,left,right,P,i,j,s):
 u,w,L=x.M[i][left];v,z,R=x.M[j][right]
 e=1 if w in ('-','~') else (-1)**len(w)
 eps=(-1)**s*e*(1 if z in ('-','~') else (-1)**len(z))
 def normalize(i,r):
  _,a,b,*_=x.S[i];return r*(b-a)/(2+r*(b+a))
 V=[]
 for r,t,p in product(P[:2],P[2:],T):
  A,B,C,D=mul(mul(tr(L),x.H(normalize(i,r),normalize(j,t),*p,s)),R)
  d=e*(B+eps*C);assert d>0
  X=(e*eps*C/d-x.q0)/x.dx
  Y=(e*(D+eps*A)/d+x.z0)/x.dy
  assert 0<=X<=x.Q and 0<=Y<=x.Z
  V.append((X,Y))
 H=hull(V);assert len(H)>=3 and cross(*H[:3])>0
 return (u,v,int(eps<0)),H

def touched(x,base,H,depth):
 xl,xh=min(p[0] for p in H),max(p[0] for p in H)
 yl,yh=min(p[1] for p in H),max(p[1] for p in H)
 leaves=set()
 def visit(k,U,n,d):
  if not intersects_interior(H,U):return
  if d==0:leaves.add((k,n));return
  for c,V in enumerate(split(U)):visit(k,V,4*n+c,d-1)
 for q in range(xl.__floor__(),xh.__ceil__()):
  for z in range(yl.__floor__(),yh.__ceil__()):
   for t in (0,1):
    k=x.id(*base,q,z,t)
    if intersects_interior(H,tri(q,z,t)):
     assert x.B[k];visit(k,tri(q,z,t),1,depth)
 assert leaves
 return leaves
def main():
 p=ArgumentParser();p.add_argument('--K',type=int,default=4);p.add_argument('--depth',type=int,default=3);a=p.parse_args()
 assert 1<=a.K<=16 and 0<=a.depth<=5
 x=C('subset18only.graph','tri18-r0-1.mask')
 i=j=0;s=1
 left=len(x.M[i])-1;right=next(k for k,(d,w,m) in enumerate(x.M[j]) if w=='2')
 P0=x.S[0][3:5]
 bins=[P0[0]+(P0[1]-P0[0])*k/a.K for k in range(a.K+1)]
 L=mat('');R=mat('2')
 # Parent complete rectangle (split at every actual child-shape-bin preimage).
 Lparts=preimage_bins(L,P0,bins);Rparts=preimage_bins(R,P0,bins)
 M=defaultdict(set);uniform=set();counter=0
 for t in (0,1):
  T=tri(7,54,t)
  base,H=child_hull(x,T,left,right,(*P0,*P0),i,j,s)
  uniform|=touched(x,base,H,a.depth)
  for (u,P),(v,Q) in product(Lparts,Rparts):
   base,H=child_hull(x,T,left,right,(*P,*Q),i,j,s)
   M[u,v]|=touched(x,base,H,a.depth);counter+=1
 assert all(V<=uniform for V in M.values())
 # Every parent piece's exact image is covered, but forcing one universal
 # mask in all visited bins needs strictly more leaves (or rejects this sparse mask).
 total=sum(map(len,M.values()));naive=len(M)*len(uniform)
 assert total<naive
 print(json.dumps({'shape_conditioned_actual_short13':True,
  'closed_table':False,'K':a.K,'triangle_depth':a.depth,
  'shape_preimage_pairs':len(M),'parent_pieces':counter,
  'uniform_leaf_count_per_shape_pair':len(uniform),
  'conditioned_total_leaves':total,'uniform_total_leaves':naive,
  'conditioned_counts':{str(k):len(v) for k,v in sorted(M.items())},
  'strictly_smaller':True},sort_keys=True))

if __name__=='__main__':main()
