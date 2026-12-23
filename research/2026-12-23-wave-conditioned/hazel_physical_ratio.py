"""Search literal CF prefixes realizing both failed-row shapes AND width ratio."""
from pathlib import Path
from fractions import Fraction as F
from bisect import bisect_left,bisect_right
import json,sys
from shape_domains import chart_for,digits,UNIT
c=chart_for('research/2026-12-23-wave-conditioned/hazel-config.json')
x0,x1=616137460196,616835694063
y0,y1=294339616653,297671108893
k0,k1=121656564579,121686246515
src={i for i in range(len(c.reps))if c.partial[i]==45}
ext=[tuple(F(t,UNIT)for t in e)for e in c.ends]
def wf(C,D,s):
 m0,m1,M0,M1=ext[s];m=float((m0+m1)/2);M=float((M0+M1)/2)
 return (M-m)/((D+C*m)*(D+C*M))
def wbox(C,D,s):
 m0,m1,M0,M1=ext[s]
 def w(m,M):return (M-m)/((D+C*m)*(D+C*M))
 # Width decreases with m, increases with M.
 return w(m1,M0),w(m0,M1)
left=[];right=[[],[]]
N=int(sys.argv[1])if len(sys.argv)>1 else 12
def visit(w,C,D,state):
 n=len(w)
 if state is not None:
   if state==0 and x0*D<=C*UNIT<=x1*D:left.append((wf(C,D,0),w,C,D))
   if state in src and y0*D<=C*UNIT<=y1*D:right[n%2].append((wf(C,D,45),w,C,D))
 if n==N:return
 for d in (1,2,3):
   if state is None:
     v=w+str(d);key=c.key(digits(v))
     if key is None:continue
     target=c.index.get(key)
   else:
     target=c.edges[state][d-1]
     if target<0:continue
   visit(w+str(d),D,d*D+C,target)
visit('',0,1,None)
for v in right:v.sort()
print('candidate counts',len(left),list(map(len,right)),file=sys.stderr)
for approx,w,C,D in sorted(left):
 p=right[len(w)%2];lo=bisect_left(p,(approx*k0/UNIT*(1-1e-10),));hi=bisect_right(p,(approx*k1/UNIT*(1+1e-10),chr(0x10ffff)))
 for _,v,E,G in p[lo:hi]:
   a=wbox(C,D,0);b=wbox(E,G,45);rlo,rhi=b[0]/a[1],b[1]/a[0]
   if not F(k0,UNIT)<=rlo<=rhi<=F(k1,UNIT):continue
   x=F(C,D);y=F(E,G)
   # The left-state next-digit rectangles independently enclose the sum,
   # with the full right normalized hull [0,1].
   m0,m1,M0,M1=ext[0]
   def norm(z,m,M):return (z-m)/(M-m)*(1+x*M)/(1+x*z)
   bands=[]
   for d,t in enumerate(c.edges[0],1):
    if t<0:continue
    a0,a1,b0,b1=ext[t]
    u,v0=1/(d+b1),1/(d+a0)
    lo,max0=max(F(0),norm(u,m1,M1)),min(F(1),norm(v0,m0,M0))
    # project lower (y=0) minimized at largest rho, upper (y=1)
    # maximized at largest rho.
    bands.append((lo/(1+rhi),(max0+rhi)/(1+rhi),d))
   bands.sort()
   a=max(b for a,b,d in bands if d!=1);b=min(a for a,b,d in bands if d==1)
   assert a<F(70,128)<F(71,128)<b
   print(json.dumps(dict(left=w,right=v,shapes=[str(x),str(y)],width_ratio=[str(rlo),str(rhi)],
       gap=[str(a),str(b)],bands=[dict(digit=d,lo=str(a),hi=str(b))for a,b,d in bands]),indent=2))
   raise SystemExit(0)
print(json.dumps(dict(found=False,N=N,left_count=len(left),right_counts=list(map(len,right)))))
