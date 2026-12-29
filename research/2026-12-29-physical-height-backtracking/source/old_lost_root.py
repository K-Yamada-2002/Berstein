# Independent exact no-return index for a fixed projective equation.
# Branch hulls are computed by direct rational CF evaluation, not sampled.
from fractions import Fraction as F
from functools import lru_cache
from bisect import bisect_left,bisect_right
from math import lcm
import json,sys
from audit_support import mat
cfg=json.load(open(sys.argv[1]));masks=list(map(int,open(sys.argv[2])))
N=len(cfg['charts']);O=len(cfg['labels']);W=len(cfg['cuts'])-1;D=cfg['grid'];S=cfg['unit']
C=cfg['charts'];E=cfg['edges'];part=cfg['partial'];second=cfg['second'];L=cfg['labels'];B=cfg['bans'];R=cfg['radii'];cuts=cfg['cuts'];K=4
with open(sys.argv[5]) as h:
 n,U=map(int,h.readline().split());HULL=[tuple(F(int(v),U) for v in x.split()) for x in h]
@lru_cache(None)
def words(i,l):
 p=i if i<O else next(j for j in range(O) if i in (part[j],second[j]))
 current=[('',L[p])]
 for a in range(l):
  current=[(w+str(d),v+str(d)) for w,v in current for d in range(1,4) if (a or E[i][d-1]>=0) and not any(b in v+str(d) for b in B)]
 return [w for w,v in current]
def image(src,t,w,qnum,qden,old=1,new=1):
 a,b,c,d=C[t];x,y=d*qnum*new-b*qden,a*qden-c*qnum*new
 for m in w[::-1]:x,y=y,x+int(m)*y
 e,f,g,h=C[src]
 return old*(e*x+f*y),g*x+h*y
@lru_cache(None)
def branches(i,l):
 out=[]
 for w in words(i,l):
  j=i
  for d in w:j=E[j][int(d)-1];assert j>=0
  for t in (j,part[j],second[j]):
   if t<0:continue
   h1,d1=image(i,t,w,-1,2);h2,d2=image(i,t,w,1,2)
   assert d1*d2>0
   lo,hi=sorted((F(h1,d1),F(h2,d2)))
   assert F(-1)<=lo<hi<=F(1)
   out.append((lo,hi,w,t))
 out.sort()
 upper=[];lower=[];m=F(-1)
 for x,y,*_ in out:
  m=max(m,y);upper.append(m);lower.append(x)
 return out,lower,upper
@lru_cache(None)
def runs(row):
 bits=masks[row];out=[];a=0
 while a<D:
  if not bits>>a&1:a+=1;continue
  b=a+1
  while b<D and bits>>b&1:b+=1
  out.append((a,b));a=b
 return out
def rowid(i,j,f,k,gb):return ((((i*N+j)*2+f)*W+k)*K+gb)
def accept(i,j,f,p,q,g,z):
 t=p+q
 if p<=0 or q<=0 or t<=0:return None
 x,y=HULL[i];u,v=HULL[j]
 if f:u,v=-v,-u
 if not x*p+u*q+x*u*g+t*F(1,10**8)<=z<=y*p+v*q+y*v*g-t*F(1,10**8):return None
 if S*abs(g)>R[j]*p+R[i]*q:return None
 for a,b,pp,qq,gg,zz in [(i,j,p,q,g,z),(j,i,q,p,(-1)**f*g,(-1)**f*z)]:
  if qq>pp:continue
  u=qq*S;k=bisect_left([t*v for v in cuts],u);rad=R[b]*pp+R[a]*qq
  for k0 in (k-1,k):
   if not 0<=k0<W or not t*cuts[k0]<=u<=t*cuts[k0+1]:continue
   for gb in range(K):
    if not (2*gb-K)*rad<=S*K*gg<=(2*gb+2-K)*rad:continue
    rid=rowid(a,b,f,k0,gb)
    for l,h in runs(rid):
     lo,hi=2*l-D,2*h-D
     if t*lo*(2*D)+gg*lo*lo<=zz*(2*D)**2<=t*hi*(2*D)+gg*hi*hi:
      return (rid,l,h)
 return None
def overlap(l0,l1,bb):
 out,low,up=bb
 i=bisect_left(up,l0);j=bisect_right(low,l1)
 return [x for x in out[i:j] if x[1]>=l0]
def search(P,Q,G,Z,i,j,sg,depth):
 den=lcm(P.denominator,Q.denominator,G.denominator,Z.denominator)
 p,q,g,z=[int(x*den) for x in (P,Q,G,Z)]
 assert P>abs(G) and Q>abs(G) and P*Q+G*Z>0
 def yi(t):return (Z-P*t)/(Q+G*t)*(-1)**sg
 def xi(t):t*=(-1)**sg;return (Z-Q*t)/(P+G*t)
 def val(A,B,sign):
  a,b=A;c,d=B
  return sign*(g*a*c+p*a*d+q*b*c-z*b*d)
 total=0;checked=0;pruned=0
 for d in range(depth+1):
  nd=0;nc=0
  for l in range(d+1):
   ll=branches(i,l);rr=branches(j,d-l);nd+=len(ll[0])*len(rr[0])-(d==0)
   if len(ll[0])<=len(rr[0]):
    pairs=((a,b) for a in ll[0] for b in overlap(*sorted((yi(a[0]),yi(a[1]))),rr))
   else:
    pairs=((a,b) for b in rr[0] for a in overlap(*sorted((xi(b[0]),xi(b[1]))),ll))
   for (_,_,w,u),(_,_,v,t) in pairs:
    if not d and u==i and t==j:continue
    f=sg^(d%2)
    l0,l1=[image(i,u,w,k,1) for k in (0,1)]
    r0,r1=[image(j,t,v,k,1,(-1)**sg,(-1)**f) for k in (0,1)]
    a,b,c,e=val(l0,r0,(-1)**l),val(l1,r0,(-1)**l),val(l0,r1,(-1)**l),val(l1,r1,(-1)**l)
    nc+=1
    target=accept(u,t,f,b-a,c-a,e-b-c+a,-a)
    if target is not None:return dict(depth=d,move=[w,v,u,t],target=target,previous_total=total,previous_checked=checked,depth_checked=nc)
  total+=nd;checked+=nc;pruned+=nd-nc
  print('depth',d,'all',nd,'geometry_candidates',nc,file=sys.stderr,flush=True)
 return dict(depth=depth,moves=total,checked=checked,pruned=pruned,return_found=False)
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def adj(A):a,b,c,d=A;return d,-b,-c,a
def tr(A):a,b,c,d=A;return a,c,b,d
def orient(A,a,b):
 x,y,z,w=A;return a*b*x,a*y,b*z,w
if __name__=='__main__':
 p=next(x for x in json.load(open(sys.argv[3])) if x['row']==429 and x['atom']==56);row=p['row'];w,v=p['stem'];T=F(p['height']);sg=row//K//W%2;j=row//K//W//2%N;i=row//K//W//2//N
 A=mul(mat(w),adj(C[i]));Bmat=orient(mul(mat(v),adj(C[j])),1,(-1)**sg)
 g,p0,q,z=[(-1)**len(w)*u for u in mul(mul(tr(A),(0,1,1,3-T)),Bmat)];z=-z
 result=search(F(p0),F(q),F(g),F(z),i,j,sg,int(sys.argv[4]))
 print(json.dumps(dict(row=row,atom=p['atom'],height=str(T),stem=[w,v],**result),indent=2))
