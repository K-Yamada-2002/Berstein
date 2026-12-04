from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
from json import dumps
B=('1313','21312','311131213','312131113','3131','12121')
P={w[:i]for w in B for i in range(len(w))}
lo,hi=map(F,['4.37324882161','4.37324882207'])
J=F(1,4),F(4,5)
def bound(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def extension(w):
 return [d for d in '123' if not any((w+d).endswith(v) for v in B)]
def st(x):return max((p for p in P if x.endswith(p)),key=len)
@lru_cache(None)
def exact(w,maximum):
 cursor=w
 u=st(w)
 prev={}
 while (u,len(cursor)%2)not in prev:
  prev[u,len(cursor)%2]=len(cursor)
  digits=extension(u)
  d=digits[0 if maximum==(len(cursor)%2==0) else -1]
  cursor+=d;u=st(u+d)
 j=prev[u,len(cursor)%2]; p,period=cursor[:j],cursor[j:]
 x=bound(p+period*(80//len(period)+1))
 return x,(p,period)
rows=[[],[]];visits=0;stack=[('11133','12132')]
while stack:
 a,b=stack.pop();visits+=1
 X,R=exact(a,True);Y,S=exact(b,True)
 su=tuple(3+x+y for x,y in zip(X,Y))
 if su[1]<lo: rows[0].append((su,tuple(sorted((R,S)))));continue
 X,R=exact(a,False);Y,S=exact(b,False)
 su=tuple(3+x+y for x,y in zip(X,Y))
 if hi<su[0]: rows[1].append((su,tuple(sorted((R,S)))));continue
 z=bound(a);w=bound(b)
 if z[1]-z[0]>=w[1]-w[0]:stack.extend((a+d,b)for d in extension(a))
 else:stack.extend((a,b+d)for d in extension(b))
 assert visits<10000
U=max(rows[0],key=lambda x:x[0][0])
V=min(rows[1],key=lambda x:x[0][1])
# Equivalent CF strings may start the periodic tail at another rotation or restart it later.
def key(w):p,r=w;return (p+r*(max(0,120-len(p))//len(r)+2))[:120]
norm=lambda q:tuple(sorted(map(key,q)))
assert all(x[1]<U[0][0] or norm(w)==norm(U[1]) for x,w in rows[0])
assert all(x[0]>V[0][1] or norm(w)==norm(V[1]) for x,w in rows[1])
# Distinct eventual descriptions with same first 120 symbols for these short preperiods/periods 
# have a common fully matched period at the end of that window (period lengths <=58 here).
limit=max(len(p)+len(r)for q in rows for _,w in q for p,r in w)
import math
assert all(max(len(a[0]),len(b[0]))+math.lcm(len(a[1]),len(b[1]))<=120
  for q,z in zip(rows,(U,V)) for _,w in q for a,b in product(w,z[1]))
print(dumps(dict(visits=visits,leaves=list(map(len,rows)),same_period_limit=limit,
gap=[dict(arms=w,bracket=list(map(str,x)),digits=[str((t.numerator*10**32)//t.denominator) for t in x])for x,w in (U,V)]),indent=2))
