from fractions import Fraction as F
from itertools import product
from functools import cache
import sys,json
lo,hi=map(F,sys.argv[1:3]); depth=int(sys.argv[3]);B=tuple(sys.argv[4:]);A='123'
J=F(1,4),F(4,5)
def legal(w):return not any(b in w for b in B)
def cf(w,t):
 for d in reversed(w):t=1/(int(d)+t)
 return t
@cache
def sides(w):
 return tuple(sorted(cf(w,t)for t in J))
def greedy(p,maximize):
 w=p
 for _ in range(41):
  d=next(d for d in (A if maximize==(len(w)%2==0)else A[::-1])if legal(w+d))
  w+=d
 return w
@cache
def exp(p):
 return sides(greedy(p,False))[0],sides(greedy(p,True))[1]
S=[''.join(w)for w in product(A,repeat=depth)if all(w[0]==z for z in ('1',))and legal(''.join(w))]
v=[]
for i,p in enumerate(S):
 for q in S[i:]:
  x,y=exp(p),exp(q)
  lower=3+x[0]+y[0];upper=3+x[1]+y[1]
  cross=min(hi,upper)-max(lo,lower)
  if cross>0:v.append((cross,upper-lower,p,q,lower,upper))
v.sort(reverse=True)
print(json.dumps(dict(pairs=len(v),leading=[(float(a),float(b),p,q,float(lo),float(hi))for a,b,p,q,lo,hi in v[:50]]),indent=2))
