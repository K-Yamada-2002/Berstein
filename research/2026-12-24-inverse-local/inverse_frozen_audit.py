#!/usr/bin/env python3
"""Exact audit of a natural inverse union rescue against the actual HSHP1 candidate.
Independent of the C++ floating candidate generator. It checks that every
selected dependency was an active leaf in the file, and exhausts all legal
nontrivial move pairs on a nominated dyadic leaf to certify a strict local
separation from the old finite-depth convex hull test.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from tempfile import TemporaryDirectory
from collections import Counter
import struct,json,argparse,hashlib
from hull_check import tri,split,intersects_interior
from shape_hull_check import ShapeAdaptive
from shape_conditioned_audit import preimage_bins,child_hull
from inverse_fragment_check import rows,row

class Frozen:
 def __init__(self,path):
    with open(path,'rb') as f:
       def take(fmt):
          n=struct.calcsize('<'+fmt);x=f.read(n);assert len(x)==n
          v=struct.unpack('<'+fmt,x);return v[0]if len(v)==1 else v
       assert f.read(5)==b'HSHP1'
       self.K,self.gh,self.A,self.Q,self.Z,q,z=take('iQiiidd');self.q,self.z=str(q),str(z)
       n=take('Q');assert n==4*self.A*self.A*self.Q*self.Z
       self.B=f.read(n);assert len(self.B)==n
       self.splits={take('q')for _ in range(take('Q'))}
       self.dead={take('q')for _ in range(take('Q'))}
 def active(self,k):
    b,n=divmod(k,1024)
    if not (0<=b<len(self.B)*self.K*self.K and self.B[b//(self.K*self.K)]):return False
    if k in self.splits or k in self.dead:return False
    while n>1:
       n//=4
       if b*1024+n not in self.splits:return False
    return n==1
 def check(self,c,i,j,s,T,P,a,b):
    self.witness=None
    u,w,L=c.M[i][a];v,z,R=c.M[j][b]
    assert not(w==z=='-')
    Lparts=preimage_bins(c.raw[i][a],P[:2],c.bins[u]);Rparts=preimage_bins(c.raw[j][b],P[2:],c.bins[v])
    assert Lparts and Rparts
    for(l,lp),(r,rp) in product(Lparts,Rparts):
       try:base,H=child_hull(c,T,a,b,(*lp,*rp),i,j,s)
       except AssertionError as e:
          return 'outside_or_nonpositive'
       xl,xh=min(p[0]for p in H),max(p[0]for p in H);yl,yh=min(p[1]for p in H),max(p[1]for p in H)
       if xl<0 or xh>c.Q or yl<0 or yh>c.Z:return 'outside_or_nonpositive'
       def visit(key,T):
          if not intersects_interior(H,T):return True
          if self.active(key):return True
          if key not in self.splits:self.witness=key;return False
          b,n=divmod(key,1024)
          return all(visit(b*1024+4*n+k,U)for k,U in enumerate(split(T)))
       for q in range(xl.__floor__(),xh.__ceil__()):
          for z in range(yl.__floor__(),yh.__ceil__()):
             for t in (0,1):
                key=c.key(c.shape_id(c.id(*base,q,z,t),l,r),1)
                if not visit(key,tri(q,z,t)):return "missing_child"
    return 'pass'
def compare(f,graph,proof,bad):
    target,pi,ti,ps,node=bad
    data=dict(rows(proof));P=data[target]
    dep={k for part in P for v in part[3]for k in v[3]}
    assert all(f.active(k)for k in dep),('inactive child deps',len([k for k in dep if not f.active(k)]))
    with TemporaryDirectory() as td:
       dummy=Path(td)/'dummy';dummy.write_text(f'{f.A} {f.Q} {f.Z} {f.q} {f.z} {f.K} 10 1\n{next(iter(dep))}\n')
       c=ShapeAdaptive(graph,dummy)
       result=row(c,target,P);result['actual_frozen_children']=True
       b,_=c.decode(target);base,l,r=c.shape_decode(b)
       i,j,s,*_=c.dec(base);T=c.domain(target)
       path=[];n=node
       while n>1:path.append(n%4);n//=4
       assert n==1
       for n in reversed(path):T=split(T)[n]
       l,h=c.bins[i][l:l+2];r,u=c.bins[j][r:r+2]
       D=((h-l)/ps,(u-r)/ps)
       P=(l+D[0]*pi,l+D[0]*(pi+1),r+D[1]*ti,r+D[1]*(ti+1))
       counts=Counter();missing=[]
       # No ratio filter, move-order restriction, or image dependency cap.
       for a_,b_ in product(range(len(c.M[i])),range(len(c.M[j]))):
          if c.M[i][a_][1]==c.M[j][b_][1]=='-':continue
          k=f.check(c,i,j,s,T,P,a_,b_)
          counts[k]+=1
          if k=="missing_child":
             assert f.witness is not None and not f.active(f.witness);missing.append([a_,b_,f.witness])
       result.update({'exact_old_leaf_fail':counts['pass']==0,'old_leaf_counts':dict(counts),'old_shape_subrectangle':[pi,ti,ps],
          'old_leaf_node':node,'old_depth':len(path),'graph_sha256':hashlib.sha256(Path(graph).read_bytes()).hexdigest(),'missing_child_witnesses':missing,'scope':'local fixed mask only; not closed'})
       assert counts['pass']==0
       return result
def run(a):
    result=compare(Frozen(a.state),a.graph,a.proof,a.bad)
    result['state_sha256']=hashlib.sha256(Path(a.state).read_bytes()).hexdigest()
    print(json.dumps(result,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('state');p.add_argument('proof')
    p.add_argument('--bad',nargs=5,type=int,required=True)
    a=p.parse_args();run(a)
