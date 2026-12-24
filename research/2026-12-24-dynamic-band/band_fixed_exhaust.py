#!/usr/bin/env python3
"""Exhaust all legal pairs for the earlier fixed-segment/full-q-span band
rule on one real row. The span is the minimum contiguous child q grid
span covering the whole clipped segment; a larger span cannot help.
No ratio filter, no move menu. This is a finite sufficient-rule comparison,
not global spectral or method impossibility. Can record all queried row
bands for a compact source-pinned projection.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction as F
from itertools import product
from collections import Counter
import argparse,json,hashlib
from hull_check import C,mul,tr
from polygon_exact import add,scale,ev
from band_exact import intersect_interval,runs,merge
def clip(R,h,q):
 for x in (q,q+1):
    R=intersect_interval(*R,h,x)
    if R is None:return None
 return R
def main():
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('mask');p.add_argument('--g',type=int,default=1);p.add_argument('--q',type=int,default=7);p.add_argument('--seg',type=int,default=4);p.add_argument('--out');p.add_argument('--projection',action='store_true');a=p.parse_args()
 if a.projection:
    data=json.loads(Path(a.mask).read_text());header=data['header'];A,K,Q,Z,q,u,z=header.split();A,K,Q,Z=map(int,(A,K,Q,Z))
    source_sha=data['result']['mask_sha256'];assert source_sha=='25a969209ae164d6ced816bf09ebc440c634770ff1680dbeb8be9932ff74c2f2'
    source_rows={}
    for g,q,v in data['rows']:
       assert (g,q)not in source_rows and 0<=g<2*A*A and 0<=q<Q
       raw=int(v,16);source_rows[g,q]=bytes((raw>>k)&1 for k in range(Z));assert raw>>Z==0
 else:
    with open(a.mask,'rb')as f:
       header=f.readline().decode().strip();A,K,Q,Z,q,u,z=header.split();A,K,Q,Z=map(int,(A,K,Q,Z));B=f.read()
    assert K==1 and len(B)==2*A*A*Q*Z
    source_sha=hashlib.sha256(Path(a.mask).read_bytes()).hexdigest()
    assert source_sha=='25a969209ae164d6ced816bf09ebc440c634770ff1680dbeb8be9932ff74c2f2'
 observed={}
 def band(g,q):
    if a.projection:
       assert (g,q)in source_rows,('unrecorded source row',g,q);V=source_rows[g,q]
    else:
       k=(g*Q+q)*Z;V=B[k:k+Z]
    observed[g,q]=format(sum(v<<k for k,v in enumerate(V)),'x')
    return V
 def gid(i,j,s):return (i*A+j)*2+s
 g,q=a.g,a.q;t,s=divmod(g,2);i,j=divmod(t,A);W=list(runs(band(g,q)))
 assert W
 with TemporaryDirectory()as td:
    tmp=Path(td)/'dummy';tmp.write_bytes(f'{A} {Q} {Z} {header.split()[4]} {header.split()[6]}\n'.encode()+bytes(4*A*A*Q*Z))
    c=C(a.graph,tmp);V=[];count=Counter();feasible=0
    for aa,bb in product(range(len(c.M[i])),range(len(c.M[j]))):
       u,w,L=c.M[i][aa];v,z,R=c.M[j][bb]
       if w==z=='-':continue
       count['moves']+=1;e=1 if w in ('~','-')else (-1)**len(w)
       eps=(-1)**s*e*(1 if z in ('~','-')else (-1)**len(z));gg=gid(u,v,int(eps<0))
       M=[]
       for r,t in product(c.S[i][-2:],c.S[j][-2:]):
          def at(x,y):
             a0,b0,c0,d0=mul(mul(tr(L),c.H(r,t,x,y,s)),R);D=e*(b0+eps*c0)
             return D,(e*eps*c0-c.q0*D)/c.dx,(e*(d0+eps*a0)+c.z0*D)/c.dy
          O,X,Y=at(0,0),at(1,0),at(0,1);M.append(tuple((X[k]-O[k],Y[k]-O[k],O[k])for k in range(3)))
       for seg in range(a.seg):
          lo=max(F(W[0][0]),F(Z*seg,a.seg));hi=min(F(W[-1][1]),F(Z*(seg+1),a.seg))
          if lo>=hi:continue
          P=(lo,hi);good=True
          # Deliberately allow the old sequential positivity check on
          # progressively q-clipped segment, exactly mirroring discovery.
          for D,X,Y in M:
             if not all(ev(D,(x,y))>0 for x,y in product((q,q+1),P)):good=False;break
             P=clip(P,X,q)
             if P is not None:P=clip(P,add(scale(D,Q),scale(X,-1)),q)
             if P is None:good=False;break
          if not good:continue
          U=[ev(X,(x,y))/ev(D,(x,y))for D,X,Y in M for x,y in product((q,q+1),P)]
          xl,xh=min(U),max(U)
          assert 0<=xl<=xh<=Q
          if xl==xh and xl.denominator==1:
             spans=[(int(xl)-1,int(xl)),(int(xl),int(xl)+1)]
          else:spans=[(xl.__floor__(),xh.__ceil__())]
          for x0,x1 in spans:
             if not 0<=x0<x1<=Q:continue
             count['viable_spans']+=1
             Cb=bytearray(band(gg,x0))
             for x in range(x0+1,x1):
                V0=band(gg,x)
                for z0 in range(Z):Cb[z0]&=V0[z0]
             for y0,y1 in runs(bytes(Cb)):
                J=P
                for D,X,Y in M:
                   J=clip(J,add(Y,scale(D,-y0)),q)
                   if J is not None:J=clip(J,add(scale(D,y1),scale(Y,-1)),q)
                   if J is None:break
                if J is not None:V.append(J);count['nonempty_intervals']+=1
    U=merge(V)
    missing=[y for lo,hi in W for y in range(lo,hi)if not any(l<=y<y+1<=u for l,u in U)]
    result={'graph_sha256':hashlib.sha256(Path(a.graph).read_bytes()).hexdigest(),'mask_sha256':source_sha,'g':g,'qbin':q,'segments':a.seg,'active_cells':sum(hi-lo for lo,hi in W),'counts':dict(count),'missing_cells':missing,'queried_rows':len(observed),'local_only':True}
    if a.projection:assert result==data['result'] and set(observed)==set(source_rows)
    print(json.dumps(result,indent=2))
    if a.out:Path(a.out).write_text(json.dumps({'result':result,'header':header,'rows':[(g,q,v)for(g,q),v in sorted(observed.items())]},indent=2)+'\n')
if __name__=='__main__':main()
