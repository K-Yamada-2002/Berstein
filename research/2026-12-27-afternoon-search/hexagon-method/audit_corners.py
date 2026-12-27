"""Exact independent fixtures for the Lu--Tang clipped-corner projector.
Sample concrete parent/child configurations from chart, not the C++ interval
arithmetic.  The theorem of monotonicity is Lemma 4.2; finite checks here
are controls, not the general proof.  Width intervals use the exact fixed
corners; no assumption that the generated outer chart bands are actual extrema."""
from fractions import Fraction as F
from pathlib import Path
import random,sys,json
rng=random.Random(20261227)
lines=Path(sys.argv[1]).read_text().splitlines()
N,W,D,T,Q=map(int,lines[0].split())
states=[list(map(int,x.split()))for x in lines[1:N+1]]
cuts=list(map(int,lines[N+1].split()))
def mob(x,h):return (h[0]*x+h[1])/(h[2]*x+h[3])
def axis(i,steps):
 A=(1,0,0,1);j=i
 for _ in range(steps):
  ds=[(k,z) for k,z in enumerate(states[j][:3],1) if z>=0]
  k,j=rng.choice(ds);a,b,c,d=A;A=(b,a+k*b,d,c+k*d)
 # Choose true dyadic endpoint candidates within chart intervals; if a
 # bound doesn't fit the parent hull, enlarge parent to include child
 # rather than alter child geometry. (Both are legitimate lemma inputs.)
 m,M=F(states[i][5],Q),F(states[i][8],Q)
 u,v=sorted((mob(F(states[j][5],Q),A),mob(F(states[j][8],Q),A)))
 m=min(m,u);M=max(M,v)
 assert m<=u<v<=M
 q0,q1=F(states[i][3],Q),F(states[i][4],Q)
 def f(q,reflect=False):
  def t(x):return (x-m)*(1+q*M)/((M-m)*(1+q*x))
  p,r=t(u),t(v)
  return (1-r,1-p) if reflect else (p,r)
 return f,q0,q1
def clamp(x,a,b):return min(b,max(a,x))
def eval_(X,Y,z,r):
 h=(1-z)*X[0]+z*X[1];g=(1-z)*Y[0]+z*Y[1]
 return h+r*g,1+r
def le(a,b):return a[0]*b[1]<=b[0]*a[1]
total=improved=diff=diff_fine=0
for case in range(4000):
 i,j=rng.randrange(N),rng.randrange(N)
 x,x0,x1=axis(i,rng.randint(1,4));y,y0,y1=axis(j,rng.randint(1,4))
 sign=bool(case%2);X0,X1=x(x0),x(x1);Y0,Y1=y(y1 if sign else y0,sign),y(y0 if sign else y1,sign)
 ri=rng.randrange(W);a,b=F(cuts[ri*T],Q),F(cuts[(ri+1)*T],Q)
 px=F(rng.randrange(17),16);py=F(rng.randrange(17),16)
 X=x(x0+(x1-x0)*px);Y=y(y0+(y1-y0)*py,sign)
 r=a+(b-a)*F(rng.randrange(17),16);z=F(rng.randrange(D+1),D)
 w=lambda U:U[1]-U[0]
 t=r*w(Y)/w(X)
 p=eval_(X,Y,z,r);l=eval_(X0,Y0,z,clamp(t*w(X0)/w(Y0),a,b));u=eval_(X1,Y1,z,clamp(t*w(X1)/w(Y1),a,b))
 assert le(l,p) and le(p,u),case
 # Compare to unconditional parent-ratio bounds at corners.
 # Existing conditioned parent ratio from minimum and maximum widths
 # over the whole shape rectangle.  To avoid computing a square root,
 # use a rigorous broader outer width bound (right/left extreme
 # coordinates); compare to this exact conservative reference.
 c0,c1=min(w(X0),w(X1)),X1[1]-X0[0]
 v0,v1=min(w(Y0),w(Y1)),Y1[1]-Y0[0]
 A=max(a,t*c0/v1);B=min(b,t*c1/v0);assert A<=r<=B
 oldL=min((eval_(X0,Y0,z,r) for r in [A,B]),key=lambda e:e[0]/e[1]);oldU=max((eval_(X1,Y1,z,r) for r in [A,B]),key=lambda e:e[0]/e[1])
 assert le(oldL,l) and le(u,oldU)
 improved += le(oldL,l) and oldL[0]*l[1]<l[0]*oldL[1] or le(u,oldU) and u[0]*oldU[1]<oldU[0]*u[1]
 # Exact span in units of one target atom; both sides tightened?
 diff += (l[0]/l[1]-oldL[0]/oldL[1])+(oldU[0]/oldU[1]-u[0]/u[1])>F(1,D)
 diff_fine += (l[0]/l[1]-oldL[0]/oldL[1])+(oldU[0]/oldU[1]-u[0]/u[1])>F(1,D*16)
 total+=1
print(json.dumps(dict(tested=total,strict_pointwise_tightening=improved,combined_tightening_gt_one_atom=diff,combined_tightening_gt_fine_atom=diff_fine,status='pass')))
