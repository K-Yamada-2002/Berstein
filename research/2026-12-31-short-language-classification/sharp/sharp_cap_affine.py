'''Exact radical maximum proof for selected safe candidates; independent
period/extremum binding and arithmetic in Q(sqrt(D)).'''
from fractions import Fraction as F
from math import isqrt
from itertools import product
import json,sys
Y=json.load(open(sys.argv[1]));D=int(sys.argv[2]);coef=F(sys.argv[3]);offset=F(sys.argv[4]);T=10**60;r=isqrt(D*T*T);lower=offset+min(coef*F(r,T),coef*F(r+1,T));upper=offset+max(coef*F(r,T),coef*F(r+1,T))
W=lambda n:(''.join(x)for x in product('123',repeat=n));
def mat(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def mul(x,y):return x[0]*y[0]+D*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def add(x,y):return x[0]+y[0],x[1]+y[1]
def scale(x,a):return a*x[0],a*x[1]
def div(x,y):
 d=y[0]**2-D*y[1]**2;assert d;return scale(mul(x,(y[0],-y[1])),F(1,d))
def evalq(prefix,period):
 a,b,c,d=mat(period);delta=(a-d)**2+4*b*c;s=isqrt(delta//D);assert D*s*s==delta,(prefix,period,delta,D)
 x=(F(a-d,2*c),F(s,2*c));a,b,c,d=mat(prefix)
 return div(add(scale(x,a),(F(b),F(0))),add(scale(x,c),(F(d),F(0))))
def bounds(w):
 l,h=F(0),F(1)
 for x in map(int,reversed(w)):l,h=1/(x+h),1/(x+l)
 return l,h
out=[]
for y in Y:
 A=set(y['edges']);K=len(next(iter(A)))-1;E={w:sorted(d for d in '123' if w+d in A)for w in {w[:-1]for w in A}};V={}
 # Greedy eventually periodic tail and exact outer bounds for each state word.
 for W0 in sorted(E):
  w=W0;seen={};
  while (w[-K:],len(w)%2)not in seen:
   seen[w[-K:],len(w)%2]=len(w);w+=(min if len(w)%2==0 else max)(E[w[-K:]])
  k=seen[w[-K:],len(w)%2];p,t=w[:k],w[k:];assert t;long=p+t*((100-len(p))//len(t)+2);V[W0]=(p,t,*bounds(long))
 ties=[];strict=0
 for l in sorted(E):
  for r in sorted(E):
   w=l[::-1]+'3'+r
   if not all(w[i:i+K+1]in A for i in range(len(w)-K)):continue
   p,t,a,b=V[l];q,s,c,d=V[r]
   if 3+b+d<lower:strict+=1;continue
   u,v=evalq(p,t),evalq(q,s);x=add(add(u,v),(F(3),F(0)));assert x==(offset,coef),(l,r,x,lower,upper)
   ties.append(dict(left=[p,t],right=[q,s],u=list(map(str,u)),v=list(map(str,v))))
 assert ties
 out.append(dict(mask=y['mask'],max_radical=[str(offset),str(coef),D],strict_centers=strict,ties=ties))
print(json.dumps(out,indent=2))
