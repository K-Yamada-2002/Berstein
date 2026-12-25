#!/usr/bin/env python3
"""Independent exact replay of adaptive physical-width macro-return boxes."""
from macro_exact import *
def intersection(A,B):
 C=[];i=j=0
 while i<len(A)and j<len(B):
  a,b=A[i];c,d=B[j]
  if max(a,c)<=min(b,d):C.append((max(a,c),min(b,d)))
  if b<=d:i+=1
  if d<=b:j+=1
 return merge(C)
def verify(graph,mask,proof,bans):
 S,graphinfo=readgraph(graph,bans)
 with open(mask)as f:
  A,Q,Z,q0=next(f).split();A,Q,Z,q0=int(A),int(Q),int(Z),F(q0);M=[]
  for line in f:
   n,*v=map(int,line.split());assert len(v)==2*n
   W=list(zip(v[::2],v[1::2]));assert all(0<=a<b<=Z for a,b in W)and all(b<c for(a,b),(c,d)in zip(W,W[1:]))
   M.append(W)
 assert A==len(S)
 def decode(k):g,q=divmod(k,Q);return g//2//A,g//2%A,g%2,q
 def gid(i,j,s):return (i*A+j)*2+s
 def mirror(k):
  i,j,s,q=decode(k);return gid(j,i,s)*Q+Q-1-q
 N=len(M);assert N==2*A*A*Q
 qcut=lambda k:q0+(1-2*q0)*F(k,Q)
 count=0;boxes=0;rows=0
 with open(proof)as f:
  nn,SS,TT=map(int,next(f).split());assert nn==N and SS>=1 and TT>=1
  @lru_cache(maxsize=None)
  def E(i,j,l,h):
   name,B,R,edges=S[i];dst,w,T=edges[j];C=S[dst][1]
   x,y=sorted(val(T,x)for x in C);a,b=B
   rl=R[0]+(R[1]-R[0])*F(l,SS);rh=R[0]+(R[1]-R[0])*F(h,SS)
   p=tuple(tuple((z-a)/(b-a)*(1+r*b)/(1+r*z)for z in(x,y))for r in(rl,rh))
   L=lambda r:(1+r*a)/(1+r*x);H=lambda r:(1+r*b)/(1+r*y);v=(y-x)/(b-a)
   x0,y0,z0,w0=1+rl*a,1+rl*b,1+rh*a,1+rh*b
   X,Y,Z,W=1+rl*x,1+rl*y,1+rh*x,1+rh*y
   V=(v*x0*y0/(X*Y),v*(x0*w0+z0*y0)/(X*W+Z*Y),v*z0*w0/(Z*W))
   return dst,w,p,max(v*L(rh)*H(rl),min(V)),min(v*L(rl)*H(rh),max(V))
  def donor(k,box,v):
   nonlocal count
   i,j,s,q=decode(k);al,ah,bl,bh,ql,qh=box;a,b,cl,ch,*z=v
   assert 0<=cl<ch<=Q and len(z)==2*(ch-cl)
   ii,wa,L,vLmin,vLmax=E(i,a,al,ah);jj,wb,R,vRmin,vRmax=E(j,b,bl,bh)
   assert wa!='-'or wb!='-'
   x=qcut(F(q*TT+ql,TT));y=qcut(F(q*TT+qh,TT))
   rmin,rmax=vRmin/vLmax,vRmax/vLmin
   minq=x*rmin/(1-x+x*rmin);maxq=y*rmax/(1-y+y*rmax)
   assert qcut(cl)<=minq<=maxq<=qcut(ch),('ratio',k,v,minq,maxq)
   lodd=wa not in('~','-') and len(wa)%2;rodd=wb not in('~','-')and len(wb)%2
   cg=gid(ii,jj,s^lodd^rodd)
   if s:R=tuple((1-b,1-a)for a,b in R)
   inv=lambda t,r:t/(r*(1-t)+t)
   lo,hi=F(0),F(1)
   for c,(zl,zh)in zip(range(cl,ch),zip(z[::2],z[1::2])):
    assert 0<=zl<zh<=Z and any(a<=zl<zh<=b for a,b in M[cg*Q+c]),('child mask',k,v,c)
    qu=max(x,inv(qcut(c),rmax));qv=min(y,inv(qcut(c+1),rmin));assert qu<=qv
    t,u=(F(Z-zh,Z),F(Z-zl,Z))if lodd else (F(zl,Z),F(zh,Z))
    def p(w):return [(1-r)*((1-w)*a+w*b)+r*((1-w)*c+w*d)for(a,b),(c,d),r in itertools.product(L,R,(qu,qv))]
    lo=max(lo,max(p(t)));hi=min(hi,min(p(u)))
   count+=1
   return lo,hi
  def node(k,expected):
   nonlocal boxes
   B=list(map(int,next(f).split()));*box,split,n=B
   assert box==expected and split in(-1,0,1,2) and n>=0
   V=merge([donor(k,box,list(map(int,next(f).split())))for _ in range(n)])
   boxes+=1
   if split>=0:
    a,b=box[2*split:2*split+2];c=(a+b)//2;assert a<c<b
    L=box.copy();R=box.copy();L[2*split+1]=c;R[2*split]=c
    V=merge(V+intersection(node(k,L),node(k,R)))
   return V
  for k in range(N):
   j=mirror(k);i0,j0,s,q=decode(k)
   assert M[j]==([(Z-b,Z-a)for a,b in reversed(M[k])]if s else M[k]),('mirror',k)
   if k>j:continue
   kk,nt=map(int,next(f).split());assert kk==k and nt>=0
   V=merge([z for _ in range(nt) for z in node(k,[0,SS,0,SS,0,TT])])
   for l,h in M[k]:assert any(a<=F(l,Z)and F(h,Z)<=b for a,b in V),('coverage',k,l,h)
   rows+=bool(M[k])
  assert not f.read()
 print(json.dumps(dict(graph=hsh(graph),mask=hsh(mask),proof=hsh(proof),states=A,q=Q,z=Z,retained=sum(b-a for row in M for a,b in row),canonical_nonempty_rows=rows,canonical_donors=count,boxes=boxes,**graphinfo),indent=2))
if __name__=='__main__':
 g,m,p,*b=sys.argv[1:];verify(g,m,p,b or ['1312','2131','1313','3131','1113111'])
