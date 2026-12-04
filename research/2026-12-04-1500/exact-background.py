from fractions import Fraction as F
from functools import lru_cache
from heapq import heappop,heappush
from math import lcm
from json import dumps
import sys
B=tuple(sys.argv[1].split(','))
P={w[:i] for w in B for i in range(len(w))}
D=max(map(len,B))-1
J=F(1,4),F(4,5)
def legal(w):return all(x not in w for x in B)
@lru_cache(None)
def limits(w):
 lo,hi=J
 for x in w[::-1]:lo,hi=1/(int(x)+hi),1/(int(x)+lo)
 return lo,hi
@lru_cache(None)
def optimum(w):
 u=w; prev={}
 while True:
  p=max((x for x in P if u.endswith(x)),key=len); k=(p,len(u)%2)
  if k in prev:break
  prev[k]=len(u)
  order='321' if len(u)%2 else '123'
  u+=next(d for d in order if legal(p+d))
 j=prev[k]
 r=(u[:j],u[j:])
 return limits(r[0]+r[1]*(64//len(r[1])+1)),r
def row(a,b):
 (x,y),p=optimum(a);(u,v),q=optimum(b)
 return 3+x+u,3+y+v,tuple(sorted((p,q)))
def eq(x,y):
 def sub(p,q):
  n=max(len(p[0]),len(q[0]))+lcm(len(p[1]),len(q[1]))
  return (p[0]+p[1]*(n//len(p[1])+1))[:n]==(q[0]+q[1]*(n//len(q[1])+1))[:n]
 return (sub(x[0],y[0])and sub(x[1],y[1]))or(sub(x[0],y[1])and sub(x[1],y[0]))
Q=[]; count=0; terminal=[]; best=None
def push(a,b):
 if legal(a[::-1]+'3'+b):
  v=row(a,b)
  heappush(Q,(-v[1],a,b,v))
push('','')
while Q:
 h,a,b,z=heappop(Q);count+=1
 if best and -h<best[0]:break
 if len(a)==len(b)==D:
  terminal.append(z)
  if not best or z[0]>best[0]:best=z
  continue
 if len(a)<=len(b) or len(b)==D:
  for d in '123':push(a+d,b)
 else:
  for d in '123':push(a,b+d)
assert best and all(z[1]<best[0] or eq(best[2],z[2]) for z in terminal)
print(dumps(dict(bans=B,context=D,visited=count,periodic=best[2],exact_bracket=list(map(str,best[:2])),approx=[float(t) for t in best[:2]])))
