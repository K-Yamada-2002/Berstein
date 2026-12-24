"""Short13 actual correlated donor; refine child triangle boundaries exactly.

No closed table claim. Construct a subset of the frozen candidate mask by
keeping precisely touched quarter-triangles instead of entire coarse donors.
Then check the actual parent row on that sparse adaptive mask.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import product
from hull_check import C,tri,split,hull,mul,tr,cross,intersects_interior
from hull_adapt_check import Adaptive
from fractions import Fraction as F
import json
from argparse import ArgumentParser
p=ArgumentParser();p.add_argument('graph',nargs='?',default='subset18only.graph');p.add_argument('mask',nargs='?',default='tri18-r0-1.mask')
a=p.parse_args()
x=C(a.graph,a.mask)
i=j=0;s=1
left=len(x.M[i])-1;right=next(k for k,(d,w,m) in enumerate(x.M[j]) if w=='2')
u,w,L=x.M[i][left];v,w2,R=x.M[j][right]
P=(*x.S[i][-2:],*x.S[j][-2:]);e=1;eps=1
coarse=set();leafs=set();partial=set();all_missing=set()
for t in (0,1):
 T=tri(7,54,t);x.monotone(i,j,s,T)
 V=[]
 for r,vv,p in product(P[:2],P[2:],T):
  A,B,C,D=mul(mul(tr(L),x.H(r,vv,*p,s)),R)
  d=B+C;assert d>0
  X=(C/d-x.q0)/x.dx;Y=((D+A)/d+x.z0)/x.dy
  assert 0<=X<=x.Q and 0<=Y<=x.Z
  V.append((X,Y))
 H=hull(V);assert len(H)>=3 and cross(*H[:3])>0
 for q in range(x.Q):
  for z in range(x.Z):
   for tt in (0,1):
    base=x.id(u,v,0,q,z,tt);U=tri(q,z,tt)
    if not intersects_interior(H,U):continue
    assert x.B[base]
    coarse.add(base)
    for c,child in enumerate(split(U)):
     key=(base<<10)|(4+c)
     if intersects_interior(H,child):leafs.add(key)
     else:all_missing.add(key)
partial={k>>10 for k in all_missing-leafs}
assert 0<len(partial)<len(coarse)+1
# Same total occupied region is represented by sparse fine leaves, whereas
# requiring all four children of each coarse triangle removes necessary donors.
with TemporaryDirectory() as td:
 mask=Path(td)/'adapt.txt'
 mask.write_text(f'{x.N} {x.Q} {x.Z} {x.q0} {x.z0} 10 {len(leafs)}\n'+'\n'.join(map(str,sorted(leafs)))+'\n')
 y=Adaptive(a.graph,mask)
 for t in (0,1):
  y.row((x.id(i,j,s,7,54,t)<<10)|1,[(0,0,1,[(left,right,1)])])
 # Coarse checker with only whole admitted triangles must fail for at least one.
 B=bytearray(len(x.B))
 for base in coarse-partial:B[base]=1
 x.B=bytes(B);failed=False
 for t in (0,1):
  try:x.check_image(i,j,s,tri(7,54,t),P,left,right)
  except AssertionError as err:
   assert 'missing_child' in str(err);failed=True
 assert failed
 print(json.dumps({'short13_actual_local_donor':True,'closed_table':False,
  'source_parent_triangles':2,'coarse_donors':len(coarse),
  'adaptive_quarter_triangles':len(leafs),'quarter_triangles_if_coarse':4*len(coarse),
  'partial_coarse_donors':len(partial),'exact_intersections':y.hull_hits,
  'whole_only_coarsening_rejected':True},sort_keys=True))
