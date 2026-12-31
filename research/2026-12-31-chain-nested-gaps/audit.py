"""Independent exact rational matrix certificate for radius <=4 exclusion and r=5 escape."""
from fractions import Fraction as F
from math import isqrt
from itertools import product
from functools import lru_cache
from decimal import Decimal,localcontext
import json
Q=1<<120
s=isqrt(3*Q*Q);BI=(F(s-Q,2*Q),F(s+1-Q,Q))
r=isqrt(2*Q*Q);TW=(F(r-Q,Q),F(r+1-Q,Q))
J=F(1,4),F(4,5)
TLO=F('4.12604257882887193410');THI=F('4.12604257882887193427')
LO=F('4.12604257882887193414');HI=F('4.12604257882887193424')
def mat(w):
 a,b,c,d=1,0,0,1
 for k in w:
  z=int(k);a,b,c,d=b,a+z*b,d,c+z*d
 return a,b,c,d
@lru_cache(None)
def interval(w,tail=BI):
 a,b,c,d=mat(w)
 return tuple(sorted((a*x+b)/(c*x+d)for x in tail))
def exclude():
 words=[''.join(w)for w in product('123',repeat=4)]
 count=0;stack=[]
 for u,v in product(words,repeat=2):
  lo,hi=interval(u);p,q=interval(v)
  if 3+hi+q>=TLO and 3+lo+p<=THI:stack.append((u,v))
 initial=len(stack);guard=disjoint=0;maxlen=0
 while stack:
  u,v=stack.pop();count+=1;maxlen=max(maxlen,len(u),len(v))
  lo,hi=interval(u);p,q=interval(v)
  if 3+hi+q<TLO or 3+lo+p>THI:disjoint+=1;continue
  w=u[::-1]+'3'+v
  if any(3+interval(w[:i][::-1])[0]+interval(w[i+1:])[0]>THI for i,z in enumerate(w)if z=='3'and i!=len(u)):
   guard+=1;continue
  assert max(len(u),len(v))<55 and count<100000
  # Alternating literal lengths; discovery instead split the wider hull.
  if len(u)<=len(v):stack.extend((u+d,v)for d in '12')
  else:stack.extend((u,v+d)for d in '12')
 return dict(initial_pairs=len(words)**2,initial_retained=initial,visited=count,guard=guard,disjoint=disjoint,max_prefix=maxlen)
def bounds():
 C='313313';V='21322132223122312';A=V+C;f=C[1:]
 p=interval(A*12,J);s=interval(V+'312132'+'113231'*18,J)
 t=3+p[0]+interval(f,p)[0],3+p[1]+interval(f,p)[1]
 a=interval(A*2,s)
 t3=3+a[0]+interval(f,s)[0],3+a[1]+interval(f,s)[1]
 assert TLO<t[0]<t[1]<LO<HI<t3[0]<t3[1]<THI
 return t,t3
def evaluate(w):
 a,b,c,d=mat(w)
 # evaluate (a*(sqrt2−1)+b)/(c*(sqrt2−1)+d)
 x,y=b-a,a;z,v=d-c,c;norm=z*z-2*v*v
 assert norm
 return F(x*z-2*y*v,norm),F(y*z-x*v,norm)
def text(x,n=55):
 with localcontext() as c:
  c.prec=n
  return str(Decimal(x.numerator)/Decimal(x.denominator))
def witness():
 u='22132112111222211121122112221122121'
 v='12213211211111112122222221222112122'
 w=u[::-1]+'3'+v
 assert all(d in '12'for d in u[5:]+v[5:])
 assert (u+v).count('3')==2
 assert all(f not in w for f in ('3132','2313','31331321322132223122312313313'))
 z=[3+interval(u,TW)[0]+interval(v,TW)[0],3+interval(u,TW)[1]+interval(v,TW)[1]]
 assert LO<z[0]<z[1]<HI
 other=[]
 for i,d in enumerate(w):
  if d=='3'and i!=len(u):
   high=3+interval(w[:i][::-1],TW)[1]+interval(w[i+1:],TW)[1]
   assert high<z[0];other.append(text(high))
 a,b=evaluate(u);c,d=evaluate(v)
 return dict(left=u,right=v,exact=[str(3+a+c),str(b+d)],height=[text(x)for x in z],other_upper=other)
if __name__=='__main__':
 t,t3=bounds()
 print(json.dumps(dict(Tper=[text(x)for x in t],T3=[text(x)for x in t3],window=[str(TLO),str(THI)],radius4=exclude(),witness=witness()),indent=2))
