#!/usr/bin/env python3
"""Strict local adaptive-vs-uniform comparison on a frozen donor mask (not closure)."""
from macro_exact import *
from adapt_exact import intersection
from bisect import bisect_right,bisect_left
def verify(graph,mask,proof,bans):
 S,graphinfo=readgraph(graph,bans);A,Q,Z,q0,M=bins(mask);assert A==len(S)
 def decode(k):g,q=divmod(k,Q);return g//2//A,g//2%A,g%2,q
 def gid(i,j,s):return (i*A+j)*2+s
 cuts=[q0+(1-2*q0)*F(k,Q)for k in range(Q+1)]
 qcut=lambda k:q0+(1-2*q0)*F(k,Q)
 @lru_cache(maxsize=None)
 def common(g,l,h):
  assert 0<=l<h<=Q
  return tuple(runs(bytes(all(M[g*Q+k][z]for k in range(l,h))for z in range(Z))))
 with open(proof)as f:
  N,SS,TT=map(int,next(f).split());assert N==len(M)
  @lru_cache(maxsize=None)
  def E(i,j,l,h):
   name,B,R,edges=S[i];dst,w,T=edges[j];C=S[dst][1]
   x,y=sorted(val(T,x)for x in C);a,b=B
   rl=R[0]+(R[1]-R[0])*F(l,SS);rh=R[0]+(R[1]-R[0])*F(h,SS)
   p=tuple(tuple((z-a)/(b-a)*(1+r*b)/(1+r*z)for z in(x,y))for r in(rl,rh))
   L=lambda r:(1+r*a)/(1+r*x);H=lambda r:(1+r*b)/(1+r*y);v=(y-x)/(b-a)
   x0,y0,z0,w0=1+rl*a,1+rl*b,1+rh*a,1+rh*b
   X,Y,Z1,W=1+rl*x,1+rl*y,1+rh*x,1+rh*y
   V=(v*x0*y0/(X*Y),v*(x0*w0+z0*y0)/(X*W+Z1*Y),v*z0*w0/(Z1*W))
   return dst,w,p,max(v*L(rh)*H(rl),min(V)),min(v*L(rl)*H(rh),max(V))
  def data(k,box,a,b):
   i,j,s,q=decode(k);al,ah,bl,bh,ql,qh=box
   ii,wa,L,vLmin,vLmax=E(i,a,al,ah);jj,wb,R,vRmin,vRmax=E(j,b,bl,bh)
   x=qcut(F(q*TT+ql,TT));y=qcut(F(q*TT+qh,TT))
   lodd=wa not in('~','-') and len(wa)%2;rodd=wb not in('~','-')and len(wb)%2
   cg=gid(ii,jj,s^lodd^rodd)
   minq=x*vRmin/((1-x)*vLmax+x*vRmin);maxq=y*vRmax/((1-y)*vLmin+y*vRmax)
   if s:R=tuple((1-b,1-a)for a,b in R)
   return cg,lodd,L,R,x,y,minq,maxq,vRmin/vLmax,vRmax/vLmin
  def interval(D,zl,zh):
   cg,lodd,L,R,x,y,minq,maxq,*_=D
   t,u=(F(Z-zh,Z),F(Z-zl,Z))if lodd else (F(zl,Z),F(zh,Z))
   # This independent verifier explicitly evaluates eight corners, no float formula.
   def p(w): return [(1-r)*((1-w)*a+w*b)+r*((1-w)*c+w*d)for(a,b),(c,d),r in itertools.product(L,R,(x,y))]
   return max(p(t)),min(p(u))
  def adaptive_node(k,expected):
   B=list(map(int,next(f).split()));*box,split,n=B
   assert box==expected and split==-1 and n>=0
   V=[]
   for _ in range(n):
    v=list(map(int,next(f).split()));a,b,cl,ch,*zs=v
    D=data(k,box,a,b);cg,lodd,L,R,x,y,minq,maxq,rmin,rmax=D
    assert 0<=cl<ch<=Q and cuts[cl]<=minq<=maxq<=cuts[ch] and len(zs)==2*(ch-cl)
    inv=lambda t,r:t/(r*(1-t)+t)
    lo,hi=F(0),F(1)
    for c,(zl,zh)in zip(range(cl,ch),zip(zs[::2],zs[1::2])):
     assert 0<=zl<zh<=Z and all(M[cg*Q+c][zl:zh])
     qu=max(x,inv(cuts[c],rmax));qv=min(y,inv(cuts[c+1],rmin));assert qu<=qv
     a1,b1=interval((cg,lodd,L,R,qu,qv,minq,maxq),zl,zh)
     lo=max(lo,a1);hi=min(hi,b1)
    V.append((lo,hi))
   V=merge(V);boxes=1;nd=n
   if split>=0:
    a,b=box[2*split:2*split+2];c=(a+b)//2;assert a<c<b
    L=box.copy();R=box.copy();L[2*split+1]=c;R[2*split]=c
    x,nx,bx=adaptive_node(k,L);y,ny,by=adaptive_node(k,R)
    V=merge(V+intersection(x,y));boxes+=bx+by;nd+=nx+ny
   return V,nd,boxes
  B=[0,SS,0,SS,0,TT];results=[]
  while (line:=f.readline()):
   k,z=map(int,line.split());i,j,s,q=decode(k);a0,b0=F(z,Z),F(z+1,Z)
   U,donors,boxes=adaptive_node(k,B);assert any(a<=a0<=b0<=b for a,b in U),('adaptive failure',k,z)
   # Exhaust every legal pair, no floating prefilter, use the same uniform width-product bounds.
   V=[];pairs=0;range_ok=0;used=0
   for a,(_,wa,_)in enumerate(S[i][3]):
    for b,(_,wb,_)in enumerate(S[j][3]):
     if wa==wb=='-':continue
     pairs+=1;D=data(k,B,a,b);cg,_,_,_,_,_,x,y,*_=D
     if not cuts[0]<=x<=y<=cuts[-1]:continue
     cl=max(0,bisect_right(cuts,x)-1);ch=min(Q,bisect_left(cuts,y))
     if cl==ch: # exactly a boundary; either closed adjacent cell may be used
      spans=[(max(0,cl-1),cl),(cl,min(Q,cl+1))]
     else:spans=[(cl,ch)]
     range_ok+=1
     for l,h in spans:
      if l==h:continue
      for zl,zh in common(cg,l,h):
       used+=1;u,v=interval(D,zl,zh)
       if u<=v and u<=b0 and v>=a0:V.append((max(u,a0),min(v,b0)))
   U0=merge(V);X=a0;gap=None
   for a,b in U0:
    if a>X:gap=(X,a);break
    X=max(X,b)
   if gap is None and X<b0:gap=(X,b0)
   assert gap and gap[0]<gap[1],('uniform actually covers',k,z)
   w=(gap[0]+gap[1])/2
   results.append(dict(row=k,z=z,pairs=pairs,ratio_spans=range_ok,child_runs=used,adaptive_donors=donors,adaptive_boxes=boxes,uniform_gap=list(map(str,gap)),uncovered_rational=str(w),gap_width_float=float(gap[1]-gap[0])))
   print(json.dumps(results[-1]),flush=True)
 print(json.dumps(dict(type='ratio_sliced_local_only',graph=hsh(graph),mask=hsh(mask),proof=hsh(proof),states=A,q=Q,z=Z,examples=len(results),**graphinfo),indent=2))
if __name__=='__main__':
 g,m,p,*b=sys.argv[1:];verify(g,m,p,b or ['1312','2131','1313','3131','1113111'])
