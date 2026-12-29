"""Affine-height interval return enumeration for the old nine-state chart."""
from old_lost_root import *
p=next(x for x in json.load(open(sys.argv[3])) if x['row']==429 and x['atom']==56)
row=p['row'];w,v=p['stem'];T=F(p['height'])
sg=row//K//W%2;j=row//K//W//2%N;i=row//K//W//2//N
A=mul(mat(w),adj(C[i]));Bmat=orient(mul(mat(v),adj(C[j])),1,(-1)**sg)
lo,hi=map(F,p['entrance'])
def form(h):
 g,p0,q,z=[(-1)**len(w)*u for u in mul(mul(tr(A),(0,1,1,3-h)),Bmat)]
 return p0,q,g,-z
hs=[form(lo),form(hi)]
def restrict(I,*forms):
 for x,y in forms:
  if x<0 and y<0:return None
  if x>=0 and y>=0:continue
  t=F(-x,y-x)
  I=(max(I[0],t),I[1]) if x<0 else (I[0],min(I[1],t))
  if I[0]>I[1]:return None
 return I
def returns(i,j,sg,H):
 p,q,g,z=zip(*H);t=tuple(p[k]+q[k] for k in range(2));rad=tuple(R[j]*p[k]+R[i]*q[k] for k in range(2))
 def val(fn):return tuple(fn(k) for k in range(2))
 x,y=HULL[i];u,v=HULL[j]
 if sg:u,v=-v,-u
 I=restrict((F(0),F(1)),p,q,val(lambda k:z[k]-x*p[k]-u*q[k]-x*u*g[k]-t[k]/10**8),val(lambda k:y*p[k]+v*q[k]+y*v*g[k]-z[k]-t[k]/10**8),val(lambda k:rad[k]-S*g[k]),val(lambda k:rad[k]+S*g[k]))
 if I is None:return
 for sw in range(2):
  if sw:
   i,j=j,i;p,q=q,p
   if sg:g=tuple(-x for x in g);z=tuple(-x for x in z)
  J=restrict(I,val(lambda k:p[k]-q[k]))
  if J is None:continue
  for k in range(W):
   U=restrict(J,val(lambda n:q[n]*S-cuts[k]*t[n]),val(lambda n:cuts[k+1]*t[n]-q[n]*S))
   if U is None:continue
   for gb in range(K):
    V=restrict(U,val(lambda n:S*K*g[n]-(2*gb-K)*rad[n]),val(lambda n:(2*gb+2-K)*rad[n]-S*K*g[n]))
    if V is None:continue
    rid=rowid(i,j,sg,k,gb)
    for a,b in runs(rid):
     l,h=2*a-D,2*b-D
     X=restrict(V,val(lambda n:(2*D)**2*z[n]-t[n]*l*(2*D)-g[n]*l*l),val(lambda n:t[n]*h*(2*D)+g[n]*h*h-(2*D)**2*z[n]))
     if X and all(p[0]+t0*(p[1]-p[0])>0 and q[0]+t0*(q[1]-q[0])>0 for t0 in X):yield rid,a,b,X
def value(h,A,B,sign):
 p,q,g,z=h;a,b=A;c,d=B
 return sign*(g*a*c+p*a*d+q*b*c-z*b*d)
out=[]
for d in range(1,int(sys.argv[4])+1):
 cnt=0
 for l in range(d+1):
  for _,_,w,u in branches(i,l)[0]:
   for _,_,v,t in branches(j,d-l)[0]:
    cnt+=1;f=sg^(d%2)
    a0,a1=[image(i,u,w,k,1) for k in (0,1)];b0,b1=[image(j,t,v,k,1,(-1)**sg,(-1)**f) for k in (0,1)]
    H=[]
    for h in hs:
     a,b,c,e=value(h,a0,b0,(-1)**l),value(h,a1,b0,(-1)**l),value(h,a0,b1,(-1)**l),value(h,a1,b1,(-1)**l)
     H.append((b-a,c-a,e-b-c+a,-a))
    for rid,a,b,(L,H) in returns(u,t,f,H):out.append((L,H,d,w or '-',v or '-',u,t,rid,a,b))
 print(d,cnt,len(out),file=sys.stderr,flush=True)
 merged=[]
 for L,H,*_ in sorted(out):
  if merged and L<=merged[-1][1]:merged[-1]=(merged[-1][0],max(H,merged[-1][1]))
  else:merged.append((L,H))
 if merged==[(F(0),F(1))]:break
print(str(lo),str(hi),file=open(sys.argv[6],'w'))
for L,H,d,w,v,u,t,rid,a,b in out:print('SPAN',d,w,v,u,t,rid,a,b,L,H)
