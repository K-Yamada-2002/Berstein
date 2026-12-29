from fractions import Fraction as F
from functools import lru_cache
from math import lcm
from bisect import bisect_left
import json,sys
from pathlib import Path
cfg=json.load(open(sys.argv[1]));M=[int(v) for v in open(sys.argv[2])];cert=json.load(open(sys.argv[3]));N=len(cfg['charts']);W=len(cfg['cuts'])-1;D=cfg['grid'];S=cfg['unit'];C=cfg['charts'];E=cfg['edges'];R=cfg['radii'];part=cfg['partial'];second=cfg['second'];B=cfg['bans'];L=cfg['labels'];O=L.index('*')
cuts=cfg['cuts']
@lru_cache(None)
def runs(row):
 bits=M[row];out=[];a=0
 while a<D:
    if not bits>>a&1:a+=1;continue
    b=a+1
    while b<D and bits>>b&1:b+=1
    out.append((a,b));a=b
 return out
def rowid(i,j,f,k):return (((i*N+j)*2+f)*W+k)
@lru_cache(None)
def words(i,l):
 # Direct literal language, independent of the primary graph-based generator.
 p=i if i<O else next(j for j in range(O) if i in (part[j],second[j]))
 current=[('',L[p])]
 for a in range(l):
    current=[(w+str(d),v+str(d)) for w,v in current for d in range(1,4) if (a or E[i][d-1]>=0) and not any(b in v+str(d) for b in B)]
 return [w for w,v in current]
@lru_cache(None)
def branches(i,l,old,new):
 out=[]
 for w in words(i,l):
  j=i
  for e in w:j=E[j][int(e)-1];assert j>=0
  for t in (j,part[j],second[j]):
    if t<0:continue
    a,b,c,d=C[t];e,f,g,h=C[i]
    def app(q):
      x,y=d*q*new-b,a-c*q*new
      for m in w[::-1]:x,y=y,x+int(m)*y
      return old*(e*x+f*y),g*x+h*y
    out.append((w,t,app(0),app(1)))
 return out
def accept(i,j,f,p,q,g,z):
 t=p+q
 if p<=0 or q<=0 or t<=0:return False
 if S*abs(g)>R[j]*p+R[i]*q:return False
 for a,b,pp,qq,gg,zz in [(i,j,p,q,g,z),(j,i,q,p,(-1)**f*g,(-1)**f*z)]:
  if qq>pp:continue
  u=qq*S
  k=bisect_left([t*v for v in cuts],u)
  for k0 in (k-1,k):
   if not 0<=k0<W or not t*cuts[k0]<=u<=t*cuts[k0+1]:continue
   for l,h in runs(rowid(a,b,f,k0)):
     lo,hi=2*l-D,2*h-D
     if t*lo*(2*D)+gg*lo*lo<=zz*(2*D)**2<=t*hi*(2*D)+gg*hi*hi:return True
 return False
total=0
for row,atom,gb,q,g,z,count in cert['witnesses']:
 k=row%W;sg=(row//W)%2;j=(row//W//2)%N;i=(row//W//2)//N
 Q,G,Z=F(q),F(g),F(z);P=1-Q;rad=(P*R[j]+Q*R[i])/S
 assert F(cuts[k],S)<=Q<=F(cuts[k+1],S) and -rad<=G<=rad
 a,b=F(atom,D)-F(1,2),F(atom+1,D)-F(1,2)
 assert a+G*a*a<=Z<=b+G*b*b
 den=lcm(P.denominator,Q.denominator,G.denominator,Z.denominator)
 p,q,g,z=[int(x*den) for x in (P,Q,G,Z)]
 def val(A,B,sign):
    a,b=A;c,d=B
    return sign*(g*a*c+p*a*d+q*b*c-z*b*d)
 n=0
 for l in range(7):
  for ll in range(l+1):
   f=sg^(l%2)
   for x,u,l0,l1 in branches(i,ll,1,1):
    for y,v,r0,r1 in branches(j,l-ll,(-1)**sg,(-1)**f):
      if not l and u==i and v==j:continue
      a,b,c,d=val(l0,r0,(-1)**ll),val(l1,r0,(-1)**ll),val(l0,r1,(-1)**ll),val(l1,r1,(-1)**ll)
      assert not accept(u,v,f,b-a,c-a,d-b-c+a,-a),(row,atom,x,y,u,v)
      n+=1
 assert n==count,(row,atom,n,count)
 total+=n
print(json.dumps(dict(witnesses=len(cert['witnesses']),parent_cells=len({tuple(w[:2]) for w in cert['witnesses']}),moves=total),sort_keys=True))
