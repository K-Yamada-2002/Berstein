#!/usr/bin/env python3
"""Exact replay of a whole fixed rectangular band mask with inverse strip
interval union proof. Float donor endpoints are ignored. No claim until
all accepted cells replay, graph legality/hulls and physical root are
separately checked.
"""
import argparse,json
from tempfile import TemporaryDirectory
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from hull_check import C,mul,tr
from polygon_exact import add,scale,ev
def intersect_interval(a,b,h,x):
    t=h[0]*x+h[2]
    if h[1]==0:return (a,b)if t>=0 else None
    y=-t/h[1]
    if h[1]>0:a=max(a,y)
    else:b=min(b,y)
    return (a,b)if a<b else None
def runs(B):
    lo=None
    for i,v in enumerate(B+b'\0'):
       if v and lo is None:lo=i
       if not v and lo is not None:yield lo,i;lo=None
def merge(V):
    R=[]
    for a,b in sorted(V):
       if R and a<=R[-1][1]:R[-1]=(R[-1][0],max(R[-1][1],b))
       else:R.append((a,b))
    return R
def main():
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('mask');p.add_argument('proof');p.add_argument('--local',action='store_true');p.add_argument('--affine-toy',action='store_true')
 a=p.parse_args()
 with open(a.mask,'rb')as f:
    A,K,Q,Z,q,u,z=f.readline().decode().split();A,K,Q,Z=map(int,(A,K,Q,Z));B=f.read()
 assert K==1 and len(B)==2*A*A*Q*Z and set(B)<={0,1} and sum(B)>0
 nr=2*A*A*Q
 def band(g,q):return B[(g*Q+q)*Z:(g*Q+q+1)*Z]
 def dec(g):g,s=divmod(g,2);i,j=divmod(g,A);return i,j,s
 def gid(i,j,s):return (i*A+j)*2+s
 with TemporaryDirectory()as td:
    tmp=Path(td)/'dummy'
    tmp.write_bytes(f'{A} {Q} {Z} {q} {z}\n'.encode()+bytes(4*A*A*Q*Z))
    c=C(a.graph,tmp,a.affine_toy)
    maps={}
    def donor(g,a,b):
       key=(g,a,b)
       if key in maps:return maps[key]
       i,j,s=dec(g);u,w,L=c.M[i][a];v,z,R=c.M[j][b];assert not(w==z=='-')
       e=1 if w in ('~','-')else (-1)**len(w)
       eps=(-1)**s*e*(1 if z in ('~','-')else (-1)**len(z))
       V=[]
       for r,t in product(c.S[i][-2:],c.S[j][-2:]):
          def at(x,y):
             A1,B1,C1,D1=mul(mul(tr(L),c.H(r,t,x,y,s)),R)
             D=e*(B1+eps*C1)
             return D,(e*eps*C1-c.q0*D)/c.dx,(e*(D1+eps*A1)+c.z0*D)/c.dy
          O,X,Y=at(0,0),at(1,0),at(0,1)
          V.append(tuple((X[k]-O[k],Y[k]-O[k],O[k])for k in range(3)))
       result=gid(u,v,int(eps<0)),V
       # cache only current group to avoid huge memory
       maps[key]=result
       return result
    seen=set();intervals=active_rows=0;covered=0
    with open(a.proof)as f:
       head=next(f).split();n,segN=map(int,head[:2]);margin=F(head[2])if len(head)>2 else None;assert len(head)in(2,3) and (margin is None or 0<margin<1) and (n==nr or a.local and n>0) and segN>=1
       oldg=None
       for _ in range(n):
          g,q,nd=map(int,next(f).split());assert 0<=g<2*A*A and 0<=q<Q and (g,q)not in seen
          seen.add((g,q));W=list(runs(band(g,q)))
          if g!=oldg:maps.clear();oldg=g
          if not W:assert nd==0;continue
          active_rows+=1;i,j,s=dec(g);I=[]
          for lo,hi in W:
             c.monotone(i,j,s,[(q,lo),(q+1,lo),(q+1,hi),(q,hi)])
          for _ in range(nd):
             aa,bb,x0,x1,y0,y1,t,*rest=next(f).split();aa,bb,x0,x1,y0,y1,t=map(int,(aa,bb,x0,x1,y0,y1,t))
             assert len(rest)==2 and 0<=aa<len(c.M[i])and 0<=bb<len(c.M[j])
             assert 0<=x0<x1<=Q and 0<=y0<y1<=Z and (t==-1 or 0<=t<segN)
             gg,V=donor(g,aa,bb)
             assert all(all(band(gg,x)[y] for y in range(y0,y1))for x in range(x0,x1))
             R=(F(W[0][0]),F(W[-1][1])) if t==-1 else (max(F(W[0][0]),F(Z*t,segN)),min(F(W[-1][1]),F(Z*(t+1),segN)))
             assert R[0]<R[1]
             # D positive over original segment: stronger than necessary,
             # but does not rely on trial floating endpoints.
             for D,X,Y in V:
                if margin is None:
                   assert all(ev(D,(x,z))>0 for x,z in product((q,q+1),R))
                else:
                   bound=max(abs(ev(D,(x,z)))for x,z in product((0,Q),(0,Z)));assert bound>0
                   h=add(D,(F(0),F(0),-margin*bound))
                   for x in (q,q+1):
                      R=intersect_interval(*R,h,x)
                      assert R is not None
             for D,X,Y in V:
                for h in (add(X,scale(D,-x0)),add(scale(D,x1),scale(X,-1)),add(Y,scale(D,-y0)),add(scale(D,y1),scale(Y,-1))):
                   for x in (q,q+1):
                      R=intersect_interval(*R,h,x)
                      if R is None:break
                   if R is None:break
                if R is None:break
             assert R is not None
             I.append(R);intervals+=1
          V=merge(I)
          assert all(any(a<=lo<hi<=b for a,b in V)for lo,hi in W),('uncovered parent band',g,q)
          covered+=sum(hi-lo for lo,hi in W)
          if active_rows%4096==0:print(json.dumps({'active_rows':active_rows,'covered':covered,'intervals':intervals}),flush=True)
       assert not f.read().strip()
    assert a.local or len(seen)==nr and covered==sum(B)
    print(json.dumps({'whole_rectangular_mask_verified':not a.local,'local_only':a.local,'active_rows':active_rows,'cells':covered,'inverse_intervals':intervals}))
if __name__=='__main__':main()
