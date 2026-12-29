# Exact interval extension of the independent geometric-incidence search.
from exact_index import *
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def tr(A):a,b,c,d=A;return a,c,b,d
def adj(A):a,b,c,d=A;return d,-b,-c,a
def orient(A,a,b):
 x,y,z,w=A;return a*b*x,a*y,b*z,w
def root_form(w,v,i,j,sg,T):
 U=mul(mat(w),adj(C[i]));V=orient(mul(mat(v),adj(C[j])),1,(-1)**sg)
 H=mul(mul(tr(U),(0,1,1,3-T)),V)
 return tuple((-1)**len(w)*k for k in H)
def keep(I,x,y):
 a,b=I
 if x>=0 and y>=0:return I
 if x<0 and y<0:return None
 t=F(-x,y-x)
 if x<0:a=max(a,t)
 else:b=min(b,t)
 return (a,b) if a<=b else None
def restrict(I,*forms):
 for x,y in forms:
  I=keep(I,x,y)
  if I is None:return None
 return I
def accept_range(i,j,sg,H):
 # H consists of the two exact endpoint coefficient vectors P,Q,G,Z.
 p,q,g,z=zip(*H);t=tuple(p[k]+q[k] for k in range(2));rad=tuple(R[j]*p[k]+R[i]*q[k] for k in range(2))
 def f(fn):return tuple(fn(k) for k in range(2))
 I=restrict((F(0),F(1)),p,q,f(lambda k:rad[k]-S*g[k]),f(lambda k:rad[k]+S*g[k]))
 if I is None:return None
 for sw in range(2):
  if sw:
   i,j=j,i;p,q=q,p
   if sg:g=tuple(-x for x in g);z=tuple(-x for x in z)
  J=restrict(I,f(lambda k:p[k]-q[k]))
  if J is None:continue
  if min(t)>0:
   v=[F(q[k]*S,t[k]) for k in range(2)];lo=max(0,bisect_left(cuts,min(v))-1);hi=min(W-1,bisect_right(cuts,max(v))-1)
  else:lo,hi=0,W-1
  for k in range(lo,hi+1):
   K=restrict(J,f(lambda j:q[j]*S-t[j]*cuts[k]),f(lambda j:t[j]*cuts[k+1]-q[j]*S))
   if K is None:continue
   rid=rowid(i,j,sg,k)
   for l,h in runs(rid):
    a,b=2*l-D,2*h-D
    Z0=restrict(K,f(lambda j:z[j]*(2*D)**2-t[j]*a*(2*D)-g[j]*a*a),f(lambda j:t[j]*b*(2*D)+g[j]*b*b-z[j]*(2*D)**2))
    if Z0 is not None:return rid,l,h,Z0
 return None
def search_range(H,i,j,sg,depth):
 hh=[]
 for p,q,g,z in H:
  den=lcm(*(F(x).denominator for x in (p,q,g,z)))
  # Both endpoint forms need same scale for the interpolation, but positive
  # independent endpoint scaling preserves the set of rays on the segment.
  hh.append(tuple(int(x*den) for x in (p,q,g,z)))
 assert all(p>abs(g) and q>abs(g) and p*q+g*z>0 for p,q,g,z in hh)
 def yi(h,t):
  p,q,g,z=h;return (z-p*t)/(q+g*t)*(-1)**sg
 def xi(h,t):
  p,q,g,z=h;t*=(-1)**sg;return (z-q*t)/(p+g*t)
 def val(h,A,B,sign):
  p,q,g,z=h;a,b=A;c,d=B
  return sign*(g*a*c+p*a*d+q*b*c-z*b*d)
 total=checked=0
 for d in range(depth+1):
  nd=nc=0
  for l in range(d+1):
   ll,rr=branches(i,l),branches(j,d-l);nd+=len(ll[0])*len(rr[0])-(d==0)
   def yr(a):
    vv=[yi(h,t) for h in hh for t in a[:2]]
    return min(vv),max(vv)
   def xr(b):
    vv=[xi(h,t) for h in hh for t in b[:2]]
    return min(vv),max(vv)
   if len(ll[0])<=len(rr[0]):pairs=((a,b) for a in ll[0] for b in overlap(*yr(a),rr))
   else:pairs=((a,b) for b in rr[0] for a in overlap(*xr(b),ll))
   for (_,_,w,u),(_,_,v,t) in pairs:
    if not d and u==i and t==j:continue
    f=sg^(d%2);l0,l1=[image(i,u,w,k,1) for k in (0,1)];r0,r1=[image(j,t,v,k,1,(-1)**sg,(-1)**f) for k in (0,1)]
    hs=[]
    for h in hh:
     a,b,c,e=val(h,l0,r0,(-1)**l),val(h,l1,r0,(-1)**l),val(h,l0,r1,(-1)**l),val(h,l1,r1,(-1)**l)
     hs.append((b-a,c-a,e-b-c+a,-a))
    nc+=1
    target=accept_range(u,t,f,hs)
    if target is not None:return dict(depth=d,move=[w,v,u,t],target=str(target))
  total+=nd;checked+=nc
  print('depth',d,'all',nd,'geometry_candidates',nc,file=sys.stderr,flush=True)
 return dict(depth=depth,moves=total,checked=checked,pruned=total-checked,return_found=False)
if __name__=='__main__':
 p=json.load(open(sys.argv[3]))[0];T=F(p['height']);eps=F(sys.argv[4]);row=p['row'];sg=row//W%2;j=row//(2*W)%N;i=row//(2*W*N)
 H=[]
 for U in (T-eps,T+eps):
  h=root_form(p['word_left'],p['word_right'],i,j,sg,U);g,p0,q,z=h;H.append((p0,q,g,-z))
 result=search_range(H,i,j,sg,10)
 print(json.dumps({'height':str(T),'radius':str(eps),**result},indent=2))
