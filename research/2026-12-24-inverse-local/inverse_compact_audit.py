#!/usr/bin/env python3
"""Self-contained strict comparison for the extracted 21 active child leaves.
The earlier complete candidate is separately bound by inverse_frozen_audit.py.
This compact version intentionally shrinks the child mask to the union of
actual dependencies, with no change in graph, parent, shape box or grid.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
import argparse,json
from hull_check import split
from shape_hull_check import ShapeAdaptive
from inverse_fragment_check import rows,row
from inverse_frozen_audit import Frozen
class Sparse:
 def __init__(self,c,dep):
    self.dep=set(dep);self.splits=set()
    for k in dep:
       b,n=c.decode(k)
       while n>1:n//=4;self.splits.add(c.key(b,n))
    assert not self.splits&self.dep
 def active(self,k):return k in self.dep
 check=Frozen.check

def main():
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('proof')
 p.add_argument('--bad',nargs=5,type=int,default=[73133651975,0,0,2,1636])
 p.add_argument('--mutate',action='store_true')
 a=p.parse_args();target,pi,ti,ps,node=a.bad
 P=dict(rows(a.proof))[target]
 dep={k for part in P for v in part[3]for k in v[3]}
 assert len(dep)==21
 with TemporaryDirectory() as td:
    dummy=Path(td)/'dummy';dummy.write_text(f'25 48 384 .025 .995 2 10 {len(dep)}\n'+'\n'.join(map(str,sorted(dep)))+'\n')
    c=ShapeAdaptive(a.graph,dummy)
    if a.mutate:
       # The union requires the first and later available donor pieces.
       # Delete the last region and check the exact union completeness.
       P[0][3].pop()
    result=row(c,target,P);assert not a.mutate
    b,_=c.decode(target);base,l,r=c.shape_decode(b)
    i,j,s,q,z,t=c.dec(base);T=c.domain(target)
    path=[];n=node
    while n>1:path.append(n%4);n//=4
    assert n==1
    for n in reversed(path):T=split(T)[n]
    l,h=c.bins[i][l:l+2];r,u=c.bins[j][r:r+2]
    D=((h-l)/ps,(u-r)/ps)
    P=(l+D[0]*pi,l+D[0]*(pi+1),r+D[1]*ti,r+D[1]*(ti+1))
    counts=Counter();mask=Sparse(c,dep)
    for a_,b_ in product(range(len(c.M[i])),range(len(c.M[j]))):
       if c.M[i][a_][1]==c.M[j][b_][1]=='-':continue
       counts[mask.check(c,i,j,s,T,P,a_,b_)]+=1
    assert counts['pass']==0
    result.update({'exact_old_leaf_fail':True,'old_leaf_counts':dict(counts),'moves':len(c.M[i])*len(c.M[j])-1,
       'move_menu_sizes':[len(c.M[i]),len(c.M[j])],'decoded_parent':[i,j,s,q,z,t],
       'old_shape_subrectangle':[pi,ti,ps],'old_leaf_node':node,'old_depth':len(path),
       'scope':'actual extracted local mask only; not closed'})
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
