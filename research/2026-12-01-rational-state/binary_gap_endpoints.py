"""Exact maximal relative gap for the complete binary two-arm product."""
from fractions import Fraction as Q
from functools import cache,cmp_to_key
from itertools import product
import sys,json
from audit_rational_lasso import mat
T=Q(sys.argv[1])-3
LP=(Q(-1,2),Q(1,2));HP=(Q(-1),Q(1))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def cmp(x,y):
 a,b=(u-v for u,v in zip(x,y));s=lambda t:(t>0)-(t<0)
 if not a:return s(b)
 if not b or s(a)==s(b):return s(a)
 return s(a)*s(a*a-3*b*b)
def app(m,x):
 a,b,c,d=m;u,v=x
 A,B=a*u+b,a*v;C,D=c*u+d,c*v
 den=C*C-3*D*D
 return ((A*C-3*B*D)/den,(B*C-A*D)/den)
@cache
def bounds(w):
 m=mat(w); ends=[(app(m,LP),'21'),(app(m,HP),'12')]
 return sorted(ends,key=cmp_to_key(lambda a,b:cmp(a[0],b[0])))
def outer(w):
 a,b,c,d=mat(w)
 return sorted((a*x+b)/(c*x+d)for x in (Q(1,3),Q(3,4)))
S=[('','')];below=[];above=[];nodes=0;t=(T,Q(0))
while S:
 p,q=S.pop();nodes+=1
 (a,k),(b,l)=bounds(p);(c,m),(d,n)=bounds(q)
 x,y=add(a,c),add(b,d)
 if cmp(y,t)<0:below.append((y,p,l,q,n));continue
 if cmp(x,t)>0:above.append((x,p,k,q,m));continue
 assert len(p)+len(q)<100
 A,B=outer(p);C,D=outer(q)
 S.extend((p+z,q)if B-A>=D-C else(p,q+z)for z in '12')
lo=max(below,key=cmp_to_key(lambda a,b:cmp(a[0],b[0])))
hi=min(above,key=cmp_to_key(lambda a,b:cmp(a[0],b[0])))
def show(R):
 (a,b),p,q,r,s=R;a+=3
 return {'rational':str(a),'sqrt3':str(b),'decimal':float(a)+float(b)*3**.5,'arms':[[p,q],[r,s]]}
print(json.dumps(dict(center=sys.argv[1],nodes=nodes,below=len(below),above=len(above),left=show(lo),right=show(hi)),indent=2))
