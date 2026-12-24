"""Build sparse child-bin mask from exact outputs and independently replay rows;
mutation rejects a genuinely required shape-conditioned leaf.
"""
from shape_conditioned_audit import *
from shape_hull_check import ShapeAdaptive
from tempfile import TemporaryDirectory
from pathlib import Path
from collections import defaultdict
import json

x=C('subset18only.graph','tri18-r0-1.mask')
i=j=0;s=1;K=4;depth=2
left=len(x.M[i])-1;right=next(k for k,(d,w,m) in enumerate(x.M[j]) if w=='2')
P0=x.S[0][3:5];bins=[P0[0]+(P0[1]-P0[0])*k/K for k in range(K+1)]
Lparts=preimage_bins(mat(''),P0,bins);Rparts=preimage_bins(mat('2'),P0,bins)
def key(b,l,r,n):return (((b*K+l)*K+r)<<10)|n
keys=set()
for t in (0,1):
 T=tri(7,54,t)
 for (u,P),(v,Q) in product(Lparts,Rparts):
  base,H=child_hull(x,T,left,right,(*P,*Q),i,j,s)
  keys.update(key(b,u,v,n) for b,n in touched(x,base,H,depth))
parts=[(0,0,1,[(left,right,1)])]
with TemporaryDirectory() as d:
 p=Path(d)/'shape.closed'
 def fresh(keys):
  p.write_text(f'{x.N} {x.Q} {x.Z} {x.q0} {x.z0} {K} 10 {len(keys)}\n'+'\n'.join(map(str,sorted(keys)))+'\n')
  return ShapeAdaptive('subset18only.graph',p)
 a=fresh(keys)
 for t,l,r in product(range(2),range(K),range(K)):
  a.row(key(x.id(i,j,s,7,54,t),l,r,1),parts)
 assert len(keys)==251
 # Each leaf was necessary for some row. Test fixed deletion against all rows.
 bad=min(keys);b=fresh(keys-{bad});rejected=False
 for t,l,r in product(range(2),range(K),range(K)):
  try:b.row(key(x.id(i,j,s,7,54,t),l,r,1),parts)
  except AssertionError as e:
   assert 'missing conditioned child' in str(e),e;rejected=True
 assert rejected
 print(json.dumps({'shape_conditioned_checker_local_acceptance':True,'parent_shape_triangle_rows':2*K*K,
  'conditioned_child_leaves':len(keys),'checked_shape_pieces':a.child_shape_pieces,
  'exact_intersections':a.hull_hits,'mutation_rejected':True,'closed_table':False},sort_keys=True))
