"""Exact Fraction re-enumeration of selected frozen-W return exclusions.
All state-valid prefix pairs of total length<=depth plus final menu restriction
are included, no width-contraction heuristic. At uncertain ratios include every
intersected donor bin. Uses no discovery grid arithmetic."""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
from itertools import product
import struct,json,random,sys
chart,seed,exclusions=sys.argv[1:]
l=Path(chart).read_text().splitlines();N,W,D,T,Q=map(int,l[0].split());st=[list(map(int,s.split()))for s in l[1:N+1]];cut=list(map(lambda x:F(int(x),Q),l[N+1].split()))
extras=[list(map(int,s.split()))for s in l[N+2:]]
b=Path(seed).read_bytes();h=struct.unpack_from('<10I',b);assert h[1:5]==(N,W,D,1);S=h[5];p=40;Want=defaultdict(int)
M=lambda a,b:((1<<(b-a))-1)<<a
for _ in range(h[-1]):
 r,nt,nd=struct.unpack_from('<3I',b,p);p+=12
 for i in range(nt):a,z=struct.unpack_from('<2I',b,p);p+=8;Want[r]|=M(a,z)
 for i in range(nd):j,a,z=struct.unpack_from('<3I',b,p);p+=12;Want[j]|=M(a,z)
assert p==len(b);Want[h[7]]|=M(h[8],h[8]+1)
def runs(m):
 i=0
 while i<D:
  if not m>>i&1:i+=1;continue
  j=i+1
  while j<D and m>>j&1:j+=1
  yield F(i,D),F(j,D);i=j
groups=defaultdict(list)
for r,m in Want.items():
 g,k=divmod(r,W);i,j=divmod(g//2,N);groups[i,j,g%2].append((cut[k*T],cut[(k+1)*T],list(runs(m))))
relevant_states={v for a,b,p in groups for v in (a,b)}
@lru_cache(None)
def axis(i,s,dep):
 q=F(st[i][3]+(st[i][4]-st[i][3])*s//S,Q)
 mlo,mhi,Mlo,Mhi=[F(x,Q) for x in st[i][5:9]]
 def norm(x,m,M):return (x-m)*(1+q*M)/((M-m)*(1+q*x))
 ans=defaultdict(list)
 def rec(j,a,b,c,d,n):
  def at(x):return (a*x+b)/(c*x+d)
  def add(t):
   if t not in relevant_states:return
   z=st[t];lr=[F(x,Q)for x in (z[7:9] if n%2 else z[5:7])];rr=[F(x,Q)for x in (z[5:7] if n%2 else z[7:9])]
   x0,x1=sorted(map(at,lr));y0,y1=sorted(map(at,rr))
   L0=max(F(0),norm(x0,mhi,Mhi));L1=min(F(1),norm(x1,mlo,Mlo))
   R0=max(F(0),norm(y0,mhi,Mhi));R1=min(F(1),norm(y1,mlo,Mlo))
   assert 0<=L0<=L1<=1 and 0<=R0<=R1<=1
   ulo,uhi,Vlo,Vhi=[F(x,Q)for x in z[5:9]]
   C=lambda x:(c+q*a)*x+d+q*b
   wlo=(Vlo-uhi)*(1+q*mlo)*(1+q*Mlo)/((Mhi-mlo)*C(uhi)*C(Vhi))
   whi=(Vhi-ulo)*(1+q*mhi)*(1+q*Mhi)/((Mlo-mhi)*C(ulo)*C(Vlo))
   assert 0<wlo<=whi
   ans[t,n].append((L0,L1,R0,R1,wlo,whi))
  add(j)
  for E in extras:
   if E[j]>=0:add(E[j])
  if n==dep:return
  for dig,v in enumerate(st[j][:3],1):
   if v>=0:rec(v,b,a+dig*b,d,c+dig*d,n+1)
 rec(i,1,0,0,1,0);return ans
@lru_cache(None)
def union(r,p,q,kk,dep):
 g,k=divmod(r,W);i,j=divmod(g//2,N);sg=g%2;lam=cut[k*T+kk]
 L=axis(i,p,dep);R=axis(j,q,dep);out=[]
 for (a,b,par),records in groups.items():
  for sw in (0,1):
   xstate,ystate=(a,b) if sw==0 else (b,a)
   for nx in range(dep+1):
    for ny in range(dep-nx+1):
     if (sg^((nx+ny)&1))!=par:continue
     if nx+ny==0 and xstate==i and ystate==j:continue
     flip=(nx%2)^(par and sw)
     for X in L.get((xstate,nx),[]):
      wx=X[4:6]
      for Y0 in R.get((ystate,ny),[]):
       Y=(1-Y0[3],1-Y0[2],1-Y0[1],1-Y0[0],Y0[4],Y0[5]) if sg else Y0
       wy=Y[4:6]
       lo=lam*wy[0]/wx[1];hi=lam*wy[1]/wx[0]
       if (not sw and lo>1) or (sw and hi<1):continue
       if sw:lo,hi=1/hi,min(F(1),1/lo)
       else:hi=min(hi,F(1))
       for kl,kh,bands in records:
        if kh<lo or hi<kl:continue
        for aa,bb in bands:
         if flip:aa,bb=1-bb,1-aa
         u=((1-aa)*X[0]+aa*X[2]+lam*((1-aa)*Y[0]+aa*Y[2]))/(1+lam)
         v=((1-bb)*X[1]+bb*X[3]+lam*((1-bb)*Y[1]+bb*Y[3]))/(1+lam)
         out.append((u,v))
 merged=[]
 for a,b in sorted(out):
  if merged and a<=merged[-1][1]:merged[-1]=(merged[-1][0],max(merged[-1][1],b))
  else:merged.append((a,b))
 return merged
def exclude(r,z,p,q,kk,dep):
 targetlo=F(z,D);targethi=F(z+1,D);cur=targetlo
 for a,b in union(r,p,q,kk,dep):
  if b<=cur:continue
  if a>=targethi:return (cur+targethi)/2 if cur<targethi else None
  if a>cur:return (a+cur)/2
  cur=max(cur,b)
  if cur>=targethi:return None
 return (cur+targethi)/2 if cur<targethi else None
# Audit EVERY excluded atom, reuse the exact union for each parameter.
from hashlib import sha256
H=sha256();records=[list(map(int,s.split()))for s in Path(exclusions).read_text().splitlines()]
count=0;rows=set();details=[]
for r,a,h,x,y,t,dep in records:
 for z in range(a,h):
  v=exclude(r,z,x,y,t,dep)
  assert v is not None,(r,z,x,y,t,dep)
  assert F(z,D)<v<F(z+1,D)
  H.update(f'{r} {z} {x} {y} {t} {dep} {v}\n'.encode());count+=1
 rows.add(r)
 print('verified',r,a,h,count,flush=True,file=sys.stderr)
 details.append(dict(row=r,first=a,last=h,x=x,y=y,ratio=t,depth=dep))
print(json.dumps(dict(checked_atoms=count,checked_rows=len(rows),record_count=len(records),status='pass',witness_hash=H.hexdigest(),records=details),indent=2))
