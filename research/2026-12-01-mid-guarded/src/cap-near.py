"""Rooted part of a guard: assume a separately verified bulk radius R."""
from fractions import Fraction as F
from functools import cache
import sys,json
B=sys.argv[1].split(',');R=int(sys.argv[2]);T=F(sys.argv[3])
J=(F(5,19),F(19,24))
assert all(J[0]<=1/(int(a)+b)<=J[1]for a in '123' for b in J)
@cache
def good(w):return not any(b in w for b in B)
@cache
def box(w):
 a,b=J
 for c in w[::-1]:a,b=1/(int(c)+b),1/(int(c)+a)
 return a,b
ans=[]
for p in sys.argv[4:]:
 a,b=p.split('/');assert good(a) and good(b)
 for l,r in ((a,b),(b,a)):
  for j in range(1,R+1):
   todo=[(l,r)];n=0;d=0
   while todo:
    l0,r0=todo.pop();n+=1;d=max(d,len(l0),len(r0));assert n<10**6 and d<=23,(p,j,l0,r0)
    if len(r0)<j:todo.extend((l0,r0+x)for x in '123' if good(r0+x));continue
    if r0[j-1]!='3':continue
    x,y=box(r0[:j-1][::-1]+'3'+l0);z,w=box(r0[j:])
    if 3+y+w<=T:continue
    if y-x>=w-z:todo.extend((l0+x,r0)for x in '123' if good(l0+x))
    else:todo.extend((l0,r0+x)for x in '123' if good(r0+x))
   ans.append((p,l==a,j,n,d))
print(json.dumps(dict(cap=str(T),bulk_radius=R,nodes=sum(x[3]for x in ans),runs=ans)))
