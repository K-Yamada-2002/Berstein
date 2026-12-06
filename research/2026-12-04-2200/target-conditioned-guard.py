"""Exact interval near-mark test restricted to a numeric target.
A passing case does not replace the bulk guard or successor closure.
"""
from fractions import Fraction as F
from functools import cache
import json,sys,os
root=tuple(sys.argv[1].split('/'));lo,hi=map(F,sys.argv[2:4]);B=tuple(sys.argv[4:]);A='123'
J=F(1,4),F(4,5)
assert lo<hi
def legal(w):return not any(b in w for b in B)
assert all(legal(p)for p in root) and set(B)=={b[::-1] for b in B}
@cache
def box(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def compare(p,q,j):
 x=p[:j-1][::-1]+'3'+q;y=p[j:]
 L,R=box(x),box(y)
 return (3+L[0]+R[0],3+L[1]+R[1]),L[1]-L[0],R[1]-R[0]
def branch(a,b,j,N=16):
 todo=[(a,b)];n=0;disjoint=0;excluded=0;peak=F(0)
 while todo:
  p,q=todo.pop();n+=1
  X,Y=box(p),box(q);c0,c1=3+X[0]+Y[0],3+X[1]+Y[1]
  if c1<lo or c0>hi:disjoint+=1;continue
  if len(p)<j:
   todo.extend((p+d,q)for d in A if legal(p+d));continue
  if p[j-1]!='3':continue
  T,L,R=compare(p,q,j)
  if T[1]<=max(lo,c0):
   excluded+=1;peak=max(peak,T[1]);continue
  # This entire cylinder is an actual obstruction to uniform target-conditioned
  # dominance if its center is wholly in range and the rival is strictly higher.
  if lo<=c0<=c1<=hi and T[0]>c1:
   return dict(p=p,q=q,result='rival-exceeds-center',visits=n,disjoint=disjoint,
               central=list(map(str,(c0,c1))),rival=list(map(str,T)))
  if n>20000 or len(p)>=j+N and len(q)>=N+1-j:
   return dict(p=p,q=q,result='not-resolved',visits=n,disjoint=disjoint,
               central=list(map(str,(c0,c1))),rival=list(map(str,T)))
  # q is the external continuation on the far side of the rival; p is
  # the direct outward continuation from the rival. Chart arms retain
  # their fully independent local information, so splitting either is valid.
  if len(q)>=N+1-j or len(p)<j+N and R+X[1]-X[0]>=L+Y[1]-Y[0]:
   todo.extend((p+d,q)for d in A if legal(p+d))
  else:todo.extend((p,q+d)for d in A if legal(q+d))
 return dict(result='covered',visits=n,disjoint=disjoint,guarded=excluded,peak=str(peak))
rows=[]
for a,b in (root,root[::-1]):
 for j in range(1,int(os.getenv("MAX_OFFSET","16"))+1):
  rows.append(dict(arm=a,offset=j,**branch(a,b,j)))
issues=[x for x in rows if x['result']!='covered']
print(json.dumps(dict(root=root,window=list(map(str,(lo,hi))),issues=issues,
                      visits=sum(x['visits']for x in rows),passed=not issues,rows=rows),indent=2))
