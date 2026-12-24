#!/usr/bin/env python3
"""Exact inverse-region union replay with actual shape-conditioned CF masks.
For each donor region encode the admissible map, and exterior half-planes
of specific child triangles, at each specified child-bin preimage. The
exact rational parent polygon is recomputed (no trust in float vertices).
Its entire image hull in each child shape-bin must lie in same supplied
child mask. Union coverage is checked by polygon subtraction. This is a
general complete-row checker; a receipt of isolated rows is local only.
"""
from fractions import Fraction as F
from itertools import product
from tempfile import TemporaryDirectory
from pathlib import Path
import argparse,json
from shape_hull_check import ShapeAdaptive
from hull_check import mul,tr
from shape_conditioned_audit import preimage_bins
from polygon_exact import clip,halfplanes,cover,area,ev,scale,add
from checkpoint_local_replay import setmask

def exact_maps(c,i,j,s,a,b,P):
    u,w,L=c.M[i][a];v,z,R=c.M[j][b]
    assert not(w=='-' and z=='-')
    e=1 if w in ('-','~') else (-1)**len(w)
    eps=(-1)**s*e*(1 if z in ('-','~') else (-1)**len(z))
    M={}
    for (l,lp),(r,rp) in product(preimage_bins(c.raw[i][a],P[:2],c.bins[u]),preimage_bins(c.raw[j][b],P[2:],c.bins[v])):
      A=[]
      for q,t in product(lp,rp):
        def at(x,y):
          d,B,C,D=mul(mul(tr(L),c.H(c.normalize(i,q),c.normalize(j,t),x,y,s)),R)
          den=e*(B+eps*C)
          return den,(e*eps*C-c.q0*den)/c.dx,(e*(D+eps*d)+c.z0*den)/c.dy
        O,U,V=at(0,0),at(1,0),at(0,1)
        A.append(tuple((U[k]-O[k],V[k]-O[k],O[k])for k in range(3)))
      assert (l,r) not in M
      M[l,r]=A
    assert M
    return (u,v,int(eps<0)),M

def rows(path):
    with open(path) as f:
      while line:=f.readline():
        k,n=map(int,line.split());parts=[]
        for _ in range(n):
          pi,ti,ps,nd=map(int,next(f).split());ds=[]
          for _ in range(nd):
            a,b,nc,ndep=map(int,next(f).split())
            cons=[tuple(map(int,next(f).split())) for _ in range(nc)]
            dep=list(map(int,next(f).split()));assert len(dep)==ndep>0 and len(dep)==len(set(dep))
            ds.append((a,b,cons,dep))
          assert ds
          parts.append((pi,ti,ps,ds))
        yield k,parts

def row(c,k,parts,closed=False):
    b,_=c.decode(k);base,l,r=c.shape_decode(b)
    i,j,s,*_=c.dec(base);T=list(c.domain(k))
    B=(*c.bins[i][l:l+2],*c.bins[j][r:r+2])
    c.monotone_shape(i,j,s,T,B)
    ps0=None;seen=set();npoly=ncons=0;deps=set()
    for pi,ti,ps,ds in parts:
       assert ps>=1 and 0<=pi<ps and 0<=ti<ps
       if ps0 is None:ps0=ps
       assert ps==ps0 and (pi,ti) not in seen;seen.add((pi,ti))
       l,h,r,u=B;D=((h-l)/ps,(u-r)/ps)
       P=(l+D[0]*pi,l+D[0]*(pi+1),r+D[1]*ti,r+D[1]*(ti+1))
       regions=[]
       for a,b,cons,dep in ds:
          assert 0<=a<len(c.M[i]) and 0<=b<len(c.M[j])
          dest,M=exact_maps(c,i,j,s,a,b,P)
          R=T
          # Positive denominator required everywhere on parent (stronger
          # than just polygon); chart clipping on all child-shape pieces.
          for m in M.values():
             for D,X,Y in m:
                assert all(ev(D,p)>0 for p in T)
                for h in (X,add(scale(D,c.Q),scale(X,-1)),Y,add(scale(D,c.Z),scale(Y,-1))):
                   R=clip(R,h);assert R
          for sl,sr,key,edge in cons:
             bb,_=c.decode(key);bb,ll,rr=c.shape_decode(bb)
             assert c.dec(bb)[:3]==dest and (ll,rr)==(sl,sr) and (sl,sr) in M and 0<=edge<3
             x,y,z=halfplanes(list(c.domain(key)))[edge]
             for D,X,Y in M[(sl,sr)]:
                R=clip(R,scale(add(add(scale(X,x),scale(Y,y)),scale(D,z)),-1));assert R
          assert area(R)>0
          if closed:assert set(dep)<=c.K
          else:setmask(c,dep)
          # This recomputation of the full convex image hull and exact
          # active-child intersections validates every derived region,
          # including any excluded-triangle constraints omitted by search.
          c.check_image_shape(i,j,s,R,P,a,b)
          regions.append(((a,b),R));npoly+=1;ncons+=len(cons);deps.update(dep)
       assert cover(T,regions)[0]==[],('uncovered parent union',k,pi,ti,ps)
    assert ps0 is not None and seen==set(product(range(ps0),repeat=2))
    return {'parent':k,'polygons':npoly,'constraints':ncons,'deps':len(deps),'parts':len(parts)}

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('graph');p.add_argument('proof')
    p.add_argument('--grid',nargs=7,default=['25','48','384','.025','.995','2','10'])
    p.add_argument('--closed-mask')
    p.add_argument('--local-output')
    a=p.parse_args()
    results=[];accepted=0
    if a.closed_mask:
       c=ShapeAdaptive(a.graph,a.closed_mask);seen=set()
       for k,P in rows(a.proof):
          assert k in c.K and k not in seen;seen.add(k)
          results.append(row(c,k,P,True))
       assert seen==c.K
       print(json.dumps({'complete_mask_verified':True,'rows':len(seen),'polygons':sum(r['polygons'] for r in results),'constraints':sum(r['constraints']for r in results),'child_shape_pieces':c.child_shape_pieces}))
    else:
       gen=rows(a.proof);sample=next(gen)
       with TemporaryDirectory() as td:
          dummy=Path(td)/'dummy';dummy.write_text(' '.join(a.grid)+f" 1\n{sample[1][0][3][0][3][0]}\n")
          c=ShapeAdaptive(a.graph,dummy)
          from itertools import chain
          for k,P in chain((sample,),gen):
             try:
                before=c.child_shape_pieces
                ans=row(c,k,P);ans['shape_pieces']=c.child_shape_pieces-before;ans['accepted']=True;accepted+=1
             except AssertionError as e:
                ans={'parent':k,'accepted':False,'error':str(e)}
             results.append(ans);print(json.dumps(ans),flush=True)
       print(json.dumps({'local_rows':len(results),'accepted':accepted,'closed_table':False}))
       if a.local_output:Path(a.local_output).write_text(json.dumps(results,indent=2)+'\n')
