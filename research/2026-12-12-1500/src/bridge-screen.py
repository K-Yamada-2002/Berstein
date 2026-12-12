"""Exact intervals for a small-step Hall/Newhouse presentation preflight.
This does not check marked-height guards or infer non-membership."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import json
from decimal import Decimal,localcontext
def reciprocal(d,x):return 1/(d+x)
def cf(w,x):
 for d in reversed(w): x=reciprocal(d,x)
 return x
def enclosure(w):return tuple(sorted([cf(w,F(0)),cf(w,F(1))]))
def dec(f):
 with localcontext() as c:c.prec=18;return str(Decimal(f.numerator)/Decimal(f.denominator))
def run(digits,bans,depth):
 A=tuple(map(int,digits));ban=tuple(map(tuple,(map(int,b)for b in bans)))
 Q={w[:i]for w in ban for i in range(len(w))}|{()}
 def state(w):return max((v for v in Q if not v or w[-len(v):]==v),key=len)
 def legal(w):return not any(w[i:i+len(b)]==b for b in ban for i in range(len(w)-len(b)+1))
 E={q:[(d,state(q+(d,)))for d in A if legal(q+(d,))]for q in Q}
 assert all(len(e)>0 for e in E.values())
 @lru_cache(None)
 def ext(q,mx):
  w=[]
  for k in range(44):
   d,q=(min if mx else max)(E[q]) if k%2==0 else (max if mx else min)(E[q])
   w.append(d)
  return enclosure(w)
 @lru_cache(None)
 def branches(q):
  def walks(q,w):
   if len(w)==depth:
    l,h=ext(q,False),ext(q,True)
    a=tuple(sorted(cf(w,x)for x in l))
    b=tuple(sorted(cf(w,x)for x in h))
    yield (a,b) if depth%2==0 else (b,a)
   else:
    for d,s in E[q]: yield from walks(s,w+(d,))
  A=tuple(sorted(walks(q,()),key=lambda z:z[0][0]))
  assert all(b[1]<c[0]for (_,b),(c,_)in zip(A,A[1:]))
  return A
 def ratio_at(a,b,c,d,r,side):
  return (b-a)*(1+r*c)/((c-b)*(1+r*a)) if side==0 else (d-c)*(1+r*b)/((c-b)*(1+r*d))
 def split(a,b,c,d,M):
  # Coordinate intervals guard each ratio directly using monotonicity.
  # Left increases in b, decreases in a and c; right increases in b,d and decreases in c.
  lo,hi=M
  return (min(ratio_at(a[1],b[0],c[1],d[0],lo,0),ratio_at(a[0],b[0],c[1],d[0],hi,1)),
          min(ratio_at(a[0],b[1],c[0],d[1],hi,0),ratio_at(a[1],b[1],c[0],d[1],lo,1)))
 @lru_cache(None)
 def best(C,M):
  if len(C)==1:return None
  if len(C)==2:return split(*C[0],*C[1],M)
  pairs=[]
  for j in range(1,len(C)):
   s=split(C[0][0],C[j-1][1],C[j][0],C[-1][1],M)
   X=[s,*[x for x in (best(C[:j],M),best(C[j:],M)) if x is not None]]
   pairs.append((min(x[0]for x in X),min(x[1]for x in X)))
  assert pairs
  return max(x[0]for x in pairs),max(x[1]for x in pairs)
 R=[]
 for rt in product(A,repeat=max(2,max((len(b)-1 for b in ban),default=0))):
  if not legal(rt):continue
  q=state(rt);v=best(branches(q),enclosure(rt[::-1]))
  if v is not None:R.append((v,rt,q))
 # Any legal two-digit prefix is itself enough to realize the given ratio exactly at its own depth.
 X=[]
 for rt in product(A,repeat=max(2,max((len(b)-1 for b in ban),default=0))):
  if not legal(rt):continue
  q=state(rt);rho=cf(rt[::-1],F(0));v=best(branches(q),(rho,rho))
  if v is not None:X.append((v,rt,q))
 def report(c):return {'low':dec(c[0][0]),'high':dec(c[0][1]),'context':''.join(map(str,c[1])),'state':''.join(map(str,c[2]))}
 return dict(digits=digits,bans=bans,split_depth=depth,min_guarantee=report(min(R,key=lambda x:x[0][0])),exact_prefix_obstruction=report(min(X,key=lambda x:x[0][1])),legal_two_letter_contexts=len(R))
for d,b in [('1234',[]),('123',[]),('12',[]),('123',['131','323']),('123',['131','313']),('123',['131']),('123',['1313','3131','21312'])]:
 for depth in (1,2): print(json.dumps(run(d,b,depth)),flush=True)
