"""Independent half-open arithmetic replay of the exact binary maximal gaps."""
from fractions import Fraction as F
from pathlib import Path
from functools import cache
from itertools import product
import json,sys
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def lo(x,y):
 a,b=map(lambda u,v:u-v,x,y)
 if b==0:return a<0
 if a==0:return b<0
 if a*b>0:return a<0
 z=a*a-3*b*b
 return a<0 if z>0 else b<0
def inv(x):
 a,b=x;d=a*a-3*b*b
 return a/d,-b/d
def value(w,t):
 for a in reversed(w):t=inv(add((F(a),F(0)),t))
 return t
pure={'12':(F(-1),F(1)),'21':(F(-1,2),F(1,2))}
assert all(value(w,t)==t for w,t in pure.items())
@cache
def hull(w):
 a,b=[value(w,t) for t in pure.values()]
 return (a,b)if lo(a,b)else(b,a)
three=(F(3),F(0))
def extremum(z):
 a,b,c,d=z['tails']; X=add(three,add(value(a,pure[b]),value(c,pure[d])))
 p,q,v=map(int,z['quadratic']);assert X==(F(p,v),F(q,v))
 return X
for d in map(json.loads,Path(sys.argv[1]).read_text().splitlines()):
 a,b=extremum(d['lower']),extremum(d['upper'])
 assert lo(a,(F(d['target']),F(0))) and lo((F(d['target']),F(0)),b)
 todo=[('','')];n=0
 while todo:
  p,q=todo.pop();n+=1
  t,u=hull(p);v,w=hull(q)
  x,y=add(three,add(t,v)),add(three,add(u,w))
  if not lo(a,y) or not lo(x,b):continue
  assert len(p)<29
  todo.extend((p+c,q+d)for c,d in product('12',repeat=2))
 print(json.dumps(dict(target=d['target'],full_gap_excluded=True,endpoint_tails_match=True,nodes=n)))
