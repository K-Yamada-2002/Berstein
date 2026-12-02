"""Exact exclusion from the one-3 binary-arm family (not from M)."""
from fractions import Fraction as F
from functools import cache
from itertools import product
import json,sys
lo,hi=map(F,sys.argv[1:3]);D=int(sys.argv[3]); A='12'
J=(F(1,3),F(3,4)); assert all(J[0]<=1/(int(d)+J[1])<=1/(int(d)+J[0])<=J[1]for d in A)
# The Gauss tail is in J. Mathematical reason: two applications of the
# tail maps to [0,1] already put any binary sequence inside J.
assert all(J[0]<=1/(int(d)+1/(int(e)+x))<=J[1]for d,e,x in product(A,A,(F(0),F(1))))
@cache
def box(w):
 x,y=J
 for d in reversed(w):x,y=1/(int(d)+y),1/(int(d)+x)
 return x,y
L,R=tuple(sys.argv[4].split('/')) if len(sys.argv)>4 else ('','')
todo=[(L,R)]; n=0; unmatched=0; maxlen=0; sep=None
while todo:
 p,q=todo.pop();n+=1
 a,b=box(p);c,d=box(q)
 if 3+b+d<lo or hi<3+a+c:
  gap=max(lo-(3+b+d),3+a+c-hi)
  sep=gap if sep is None else min(sep,gap)
  continue
 if len(p)>=D and len(q)>=D:
  unmatched+=1
  continue
 maxlen=max(maxlen,len(p),len(q))
 if len(q)>=D or len(p)<D and b-a>=d-c:todo.extend((p+i,q)for i in A)
 else:todo.extend((p,q+i)for i in A)
print(json.dumps(dict(bounds=[str(lo),str(hi)],root=[L,R],cap=D,nodes=n,unresolved=unmatched,margin=str(sep),depth=maxlen,
 status='excluded_from_binary_sum' if unmatched==0 else 'incomplete')))
