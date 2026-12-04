"""Exact deletion tests for the *uniform* X5 marked-root guard."""
from fractions import Fraction as F
from itertools import product
from collections import deque
import json
J=F(1,4),F(4,5)
B=('12121','21312','311131213','312131113','1313','3131')
assert set(B)=={w[::-1] for w in B}
Q=[(('12121',),'1113121','1212132',F(1581656,361639)),
   (('21312',),'1211111','1211111',F(965,217)),
   (('311131213','312131113'),'1113111','1213111',F(517699,118295)),
   (('1313','3131'),'1111111','1311111',F(191405,43489))]
assert set(B)=={w for orbit,*_ in Q for w in orbit}
assert all(set(orbit)=={w[::-1]for w in orbit}for orbit,*_ in Q)
def cf(w,x):
 for d in reversed(w):x=1/(int(d)+x)
 return x
def box(w):return sorted(cf(w,t)for t in J)
def height(L,R):
 a,b=box(L),box(R)
 return 3+a[0]+b[0],3+a[1]+b[1]
R=[]
for orbit,l,r,bound in Q:
 u='111331231323'+'2'*36
 init='121322112313'+'2'*24
 v=init+l[::-1]+'3'+r+'2'*36
 assert all(z not in u and z not in v for z in B if z not in orbit)
 assert any(z in u or z in v for z in orbit)
 M=height(u,v)
 assert F('4.373456')<M[0]<=M[1]<F('4.373456005295')
 q=u[::-1]+'3'+v
 j=len(u)+1+len(init)+len(l)
 assert q[j]=='3'
 low,high=height(q[:j][::-1],q[j+1:])
 assert low>=bound==height(l,r)[0]>F('4.373476835167')>M[1]
 R.append(dict(removed=orbit,rival=[l,r],marked_bounds=list(map(str,M)),lower=str(bound),rival_coordinate=j-len(u)))
assert '131212131'=='1'+'3121213'+'1' and '3121213'=='3'+'12121'+'3'
print(json.dumps(R,indent=2))
