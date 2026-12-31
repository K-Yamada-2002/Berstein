"""Find an exact maximal F<=5 gap within the largest radius-6-only run."""
from audit import *
from q3 import Q3,hull as exact_hull
rows=[json.loads(l)for l in open('witnesses1024.jsonl')]
N=len(rows);L=F('4.126042578828871934106');H=F('4.126042578828871934268')
def at(j):return L+(H-L)*j/N
# witnesses in adjacent bins bound the true gap from outside.
assert rows[538]['r']==rows[599]['r']==5
a,b=at(538),at(600);probe=(at(539)+at(599))/2
words=[''.join(w)for w in product('123',repeat=5)]
stack=[]
for u,v in product(words,repeat=2):
 x,y=interval(u);z,t=interval(v)
 if 3+x+z<=b and 3+y+t>=a:stack.append((u,v))
roots=len(stack);guard=disjoint=below=above=count=0
lower=None;upper=None;t=Q3(probe-3)
while stack:
 u,v=stack.pop();count+=1
 lo,hi=interval(u);p,q=interval(v)
 if 3+lo+p>b or 3+hi+q<a:disjoint+=1;continue
 w=u[::-1]+'3'+v
 if any(3+interval(w[:i][::-1])[0]+interval(w[i+1:])[0]>b for i,z in enumerate(w)if z=='3'and i!=len(u)):
  guard+=1;continue
 x,y=exact_hull(u);z,h=exact_hull(v);mn=x+z;mx=y+h
 if mx<t:
  below+=1
  if lower is None or mx>lower[0]:lower=(mx,u,v)
  continue
 if mn>t:
  above+=1
  if upper is None or mn<upper[0]:upper=(mn,u,v)
  continue
 assert max(len(u),len(v))<90 and count<50000
 if hi-lo>q-p:stack.extend((u+c,v)for c in '12')
 else:stack.extend((u,v+c)for c in '12')
def endpoint(record,which):
 z,u,v=record
 # Tail extremizer depends on parity; min tail=21, max=12
 tu=('12' if len(u)%2==0 else '21')if which=='max' else ('21'if len(u)%2==0 else '12')
 tv=('12' if len(v)%2==0 else '21')if which=='max' else ('21'if len(v)%2==0 else '12')
 # Expand enough periods of the actual binary extremal tails to guard all other 3s.
 U=u+tu*20;V=v+tv*20;w=U[::-1]+'3'+V
 central=3+interval(U,J)[0]+interval(V,J)[0]
 other=[]
 for i,k in enumerate(w):
  if k=='3'and i!=len(U):
   h=3+interval(w[:i][::-1],J)[1]+interval(w[i+1:],J)[1]
   assert h<central;other.append(text(h))
 z=z+Q3(F(3));assert Q3(a)<z<Q3(b)
 return dict(exact=z.exact(),decimal=z.dec(),outward=[u,v],binary_periods=[tu,tv],noncentral_upper=other)
left=endpoint(lower,'max');right=endpoint(upper,'min')
delta=upper[0]-lower[0]
assert lower[0]<t<upper[0]
print(json.dumps(dict(probe=str(probe),roots=roots,visited=count,guard=guard,disjoint=disjoint,below=below,above=above,left=left,right=right,width=delta.dec()),indent=2))
