"""Sample isolated shape-conditioned proof rows from an HSHP1 checkpoint.
Exact local replay is NOT a whole-mask acceptance or proof of (H).
"""
import argparse,struct,json
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
import hashlib
import random
from shape_hull_check import ShapeAdaptive

def readstate(path):
 with open(path,'rb') as f:
  def take(fmt):
   n=struct.calcsize('<'+fmt);x=f.read(n);assert len(x)==n
   v=struct.unpack('<'+fmt,x);return v[0]if len(v)==1 else v
  assert f.read(5)==b'HSHP1'
  K,hash,A,Q,Z,q,z=take('iQiiidd')
  n=take('Q');assert n==4*A*A*Q*Z;f.seek(n,1)
  for _ in range(2):n=take('Q');f.seek(8*n,1)
  count=take('Q')
  for _ in range(count):
   k=take('q');d=take('Q');deps=take('q'*d)if d>1 else (take('q'),);n=take('Q')
   assert d>0;parts=[]
   for _ in range(n):
    pi,ti,ps,ls=take('iiiQ')
    parts.append((pi,ti,ps,[take('iii')for _ in range(ls)]))
   yield (A,Q,Z,q,z,K,hash,count),k,deps,parts
  assert not f.read(1)

def setmask(x,keys):
 x.K=set(keys);x.ancestors=set()
 assert len(x.K)==len(keys)
 for k in keys:
  b,t=x.decode(k)
  assert t>=1
  while t>1:
   t//=4;a=x.key(b,t);assert a not in x.K;x.ancestors.add(a)
  assert t==1

def main():
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('state');p.add_argument('--sample',type=int,default=64);p.add_argument('--out',default='shape-local-sample.json');a=p.parse_args()
 R=random.Random(20261224);reservoir=[];n=0;meta=None
 for (meta,k,dep,part) in readstate(a.state):
  # Focus on adaptive children rather than already known fixed coarse rows.
  if k&1023==1:continue
  if len(dep)>100 or sum(len(v[-1])for v in part)>16:continue
  n+=1
  if len(reservoir)<a.sample:reservoir.append((k,dep,part))
  else:
   idx=R.randrange(n)
   if idx<a.sample:reservoir[idx]=(k,dep,part)
 assert n and meta and reservoir
 A,Q,Z,q,z,K,h,count=meta;ok=nontrivial=0;errors=Counter();sample=None;row_results=[]
 with TemporaryDirectory() as d:
  mask=Path(d)/'sample.closed';mask.write_text(f'{A} {Q} {Z} {q} {z} {K} 10 1\n{reservoir[0][1][0]}\n')
  x=ShapeAdaptive(a.graph,mask)
  for k,deps,parts in reservoir:
   setmask(x,deps)
   before=x.child_shape_pieces;oldleaves=x.leaves;oldhits=x.hull_hits
   try:x.row(k,parts)
   except AssertionError as e:
    msg=str(e);errors[msg.split(',')[0] if msg else 'bare assert']+=1
    row_results.append({'parent':k,'deps':deps,'parts':parts,'accepted':False,'error':msg})
    continue
   ok+=1
   split=x.child_shape_pieces-before>x.leaves-oldleaves
   nontrivial+=split
   row_results.append({'parent':k,'deps':deps,'parts':parts,'accepted':True,'split':split,
    'exact_shape_pieces':x.child_shape_pieces-before,'exact_leaf_images':x.leaves-oldleaves,'exact_intersections':x.hull_hits-oldhits})
   if sample is None or (split and not sample['split']):
    sample={'parent':k,'deps':deps,'parts':parts,'split':split,'exact_shape_pieces':x.child_shape_pieces-before,
       'exact_leaf_images':x.leaves-oldleaves,'exact_intersections':x.hull_hits-oldhits}
 out={'checkpoint_rows':count,'eligible_adaptive_rows':n,'sample':len(reservoir),'exact_accepted':ok,
  'exact_accepted_with_shape_preimage_split':nontrivial,'errors':dict(errors),'closed_table':False,
  'example':sample,'sample_rows':row_results,'grid':[A,Q,Z,q,z,K,10],'graph_hash_fnv1a64':h,
  'checkpoint_sha256':hashlib.sha256(Path(a.state).read_bytes()).hexdigest()}
 Path(a.out).write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps({k:v for k,v in out.items()if k not in ('example','sample_rows')},sort_keys=True))
if __name__=='__main__':main()
