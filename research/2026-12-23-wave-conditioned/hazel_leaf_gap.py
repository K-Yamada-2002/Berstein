"""Independent exact finite-cylinder exclusion at the recorded Hazel leaf."""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
import json,sys
from shape_domains import chart_for,digits,UNIT,generate,root_inside
cfg=Path('research/2026-12-23-wave-conditioned/hazel-config.json')
c=chart_for(str(cfg))
# Actual finite prefix shapes, the right one followed by the {2,3} restriction.
left,right='211311','2213'
i=c.index[c.key(digits(left))];j0=c.index[c.key(digits(right))];j=c.partial[j0]
assert (i,j)==(0,45)
def shape(w):
 r=F(0)
 for d in digits(w):r=1/(d+r)
 return r
rx,ry=shape(left),shape(right)
assert (rx,ry)==(F(23,41),F(7,26))
assert F(616137460196,UNIT)<=rx<=F(616835694063,UNIT)
assert F(294339616653,UNIT)<=ry<=F(297671108893,UNIT)
_,_,dom=generate(c,6,16)
assert any(a<=rx<=b for a,b in dom[i])and any(a<=ry<=b for a,b in dom[j])
rlo,rhi=F(121656564579,UNIT),F(121686246515,UNIT)
rho=(rlo+rhi)/2
D=128

def apply(w,a,b):
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b

def normalized(r,z,m,M):
 return (z-m)/(M-m)*(1+r*M)/(1+r*z)

@cache
def hull(parent,r,w,state):
 if not w:return F(0),F(1)
 m0,m1,M0,M1=map(lambda x:F(x,UNIT),c.ends[parent])
 n0,n1,N0,N1=map(lambda x:F(x,UNIT),c.ends[state])
 x0,x1=apply(w,n0,N1)
 # For true z in [x0,x1], A increases in z and decreases in both
 # parent extrema m,M (for z in the true parent hull). Clamp safely.
 lo=max(F(0),normalized(r,x0,m1,M1));hi=min(F(1),normalized(r,x1,m0,M0))
 assert lo<=hi
 return lo,hi

def exclude(a,b,cap=200000):
 todo=[('',i,'',j)];visits=0;maxlen=[0,0];left_bound=F(0);right_bound=F(1)
 while todo:
   w,s,v,t=todo.pop();visits+=1
   x=hull(i,rx,w,s);y=hull(j,ry,v,t)
   lo=(x[0]+rho*y[0])/(1+rho);hi=(x[1]+rho*y[1])/(1+rho)
   if hi<a:left_bound=max(left_bound,hi);continue
   if lo>b:right_bound=min(right_bound,lo);continue
   maxlen=[max(maxlen[0],len(w)),max(maxlen[1],len(v))]
   if visits>=cap or len(w)+len(v)>=50:return dict(excluded=False,visits=visits,maxlen=maxlen,witness=[w,v],hull=[str(lo),str(hi)])
   if x[1]-x[0]>=rho*(y[1]-y[0]):
     todo.extend((w+str(d),u,v,t)for d,u in enumerate(c.edges[s],1)if u>=0)
   else:todo.extend((w,s,v+str(d),u)for d,u in enumerate(c.edges[t],1)if u>=0)
 return dict(excluded=True,visits=visits,maxlen=maxlen,excluded_window=[str(a),str(b)],outward_gap=[str(left_bound),str(right_bound)])

results=[]
for atom in(70,71):
 for k in(range(0,8)):
   t=F(16*atom+2*k+1,16*D);a=t-F(1,2**20);b=t+F(1,2**20)
   z=exclude(a,b);z['atom']=atom;z['t']=str(t);results.append(z)
   if z['excluded']:break
print(json.dumps(dict(states=[i,j],physical_prefixes=[left,right],shapes=[str(rx),str(ry)],ratio=str(rho),checks=results),indent=2))
