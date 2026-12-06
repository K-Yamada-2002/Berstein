"""Find a purely explicit marked point in a competing chart's excluded window."""
from fractions import Fraction as Q
from functools import cache
import json
B="11131,13111,21312,313".split(',')
J=Q(1,4),Q(4,5)
ROOT=("121311311","111321123")
T=Q("4.37475"),Q("4.37476")
rootbounds=(Q(41421356237309504880,10**20),Q(41421356237309504881,10**20))
assert (1+rootbounds[0])**2<2<(1+rootbounds[1])**2
def good(x):return all(v not in x for v in B)
@cache
def f(w):
 a,b=rootbounds
 for x in reversed(w):a,b=1/(int(x)+b),1/(int(x)+a)
 return a,b
def score(p,q):
 return tuple(3+x+y for x,y in zip(f(p),f(q)))
from itertools import product
for h in range(4):
 for x,y in product(list(product("123",repeat=h)),repeat=2):
  p,q=ROOT[0]+''.join(x),ROOT[1]+''.join(y)
  if not(good(p+'2'*6) and good(q+'2'*6)):continue
  a,b=score(p,q)
  if not T[0]<a<=b<T[1]:continue
  w=p[::-1]+'3'+q
  rivals=[score(w[:j][::-1],w[j+1:])[1] for j,x in enumerate(w) if x=="3" and j!=len(p)]
  if max(rivals,default=Q(0))>=a:continue
  print(json.dumps(dict(roots=[p,q],mark=float(a),bound=str(max(rivals)),hi=float(max(rivals)),interval=list(map(str,T)))))
  raise SystemExit
raise RuntimeError('no hit')
