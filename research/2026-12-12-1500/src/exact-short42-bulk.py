"""Exact Fraction bulk enclosure by exhaustive collars and greedy cylinder tails."""
from itertools import product
from functools import lru_cache
from fractions import Fraction as F
import sys,json
from decimal import Decimal,localcontext
A='123';B=tuple(sys.argv[1].split(','))
h=max(map(len,B))-1;assert set(B)=={q[::-1]for q in B}
@lru_cache(None)
def legal(w):return not any(u in w for u in B)
@lru_cache(None)
def step(s,w):return (s+w)[-h:] if legal(s+w) else None
S=[''.join(w)for w in product(A,repeat=h)]
S={s for s in S if legal(s)}
while True:
 T={s for s in S if any(step(s,d) in S for d in A)}
 if T==S:break
 S=T
assert S
@lru_cache(None)
def exact(w):
 # In [0;w,...], digits ordered monotonically, alternating at every place.
 # Removing nonproductive width-h suffixes means all greedy choices extend.
 q=w;seen={};path=w
 while (q,len(path)%2) not in seen:
  seen[q,len(path)%2]=len(path)
  E=[d for d in A if step(q,d) in S]
  d=(min if len(path)%2==0 else max)(E)
  path+=d;q=step(q,d)
 mid=seen[q,len(path)%2];pre,cycle=path[:mid],path[mid:]
 path=pre+cycle*((100-len(pre))//len(cycle)+1)
 def cf(y):
  for a in reversed(path):y=1/(int(a)+y)
  return y
 return sorted((cf(F(0)),cf(F(1)))),pre,cycle
def dec(x):
 with localcontext() as c:c.prec=45;return str(Decimal(x.numerator)/Decimal(x.denominator))
capL=capH=F(18,5);matches=[];cases=0;all_bounds=[]
for l,r in product(sorted(S),repeat=2):
 if not legal(l[::-1]+'3'+r):continue
 cases+=1
 a,u,v=exact(l);b,x,y=exact(r)
 lo,hi=3+a[0]+b[0],3+a[1]+b[1]
 all_bounds.append((hi,lo))
 if lo>capL:capL=lo
 if hi>capH:
  capH=hi;matches=[(l,r,u,v,x,y)]
 elif hi==capH:matches.append((l,r,u,v,x,y))
other=max(x for x,y in all_bounds if x!=capH)
assert other<capL<=capH<F('4.202495')
assert all(y==capL for x,y in all_bounds if x==capH)
# independently count legal 48-words directly from recent suffixes, no orbit/state ranking import
g={'':1}
for _ in range(48):
 H={}
 for w,c in g.items():
  for a in A:
   if legal(w+a):v=(w+a)[-h:];H[v]=H.get(v,0)+c
 g=H
print(json.dumps(dict(bans=B,collars=cases,cap_lower=dec(capL),cap_upper=dec(capH),separation_lower=dec(capL-other),cap_exact=[str(capL),str(capH)],xtremal=matches,words48=sum(g.values()))))
