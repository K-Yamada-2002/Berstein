#!/usr/bin/env python3
"""Verify every row of a single shape-conditioned adaptive mask exactly.
Ordinary rows carry finite dyadic triangle trees; inverse rows carry finite
polygons whose union is checked. The entire mask must be covered exactly
once, including a mixture of the two kinds. Graph admissibility and physical
root realization, background cap and transfer argument remain separate.
"""
import argparse,json
from pathlib import Path
from shape_hull_check import ShapeAdaptive
from inverse_fragment_check import row,rows

def regular_rows(path):
 with open(path)as f:
    n=int(next(f));assert n>=0
    for _ in range(n):
       k,ps=map(int,next(f).split());assert ps>0;parts=[]
       for _ in range(ps):
          pi,ti,p,c=map(int,next(f).split());assert c>0
          leaves=[tuple(map(int,next(f).split()))for _ in range(c)];parts.append((pi,ti,p,leaves))
       yield k,parts
    assert not f.read().strip()
def main():
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('mask');p.add_argument('ordinary');p.add_argument('inverse');p.add_argument('--affine-toy',action='store_true');p.add_argument('--root',type=int)
 a=p.parse_args();c=ShapeAdaptive(a.graph,a.mask,a.affine_toy);seen=set();normal=inver=polygons=constraints=0
 for k,P in regular_rows(a.ordinary):
    assert k in c.K and k not in seen;seen.add(k);c.row(k,P);normal+=1
 for k,P in rows(a.inverse):
    assert k in c.K and k not in seen;seen.add(k);R=row(c,k,P,True);inver+=1;polygons+=R['polygons'];constraints+=R['constraints']
 assert seen==c.K
 if a.root is not None:
    assert a.root in seen
 print(json.dumps({'complete_mask_verified':True,'rows':len(seen),'ordinary_rows':normal,'inverse_rows':inver,'inverse_polygons':polygons,'inverse_constraints':constraints,'regular_leaves':c.leaves,'child_shape_pieces':c.child_shape_pieces,'child_intersections':c.hull_hits,'affine_toy':a.affine_toy}))
if __name__=='__main__':main()
