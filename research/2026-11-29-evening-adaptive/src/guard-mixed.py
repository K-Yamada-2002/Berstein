"""Separate-language all-position guard with rational cylinder enclosures."""
from fractions import Fraction as Q
from functools import cache
import sys,json
t=Q(sys.argv[3]);N=int(sys.argv[2]);A='123';J=(Q(1,4),Q(4,5))
@cache
def box(w):
 a,b=J
 for d in w[::-1]:a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
assert all(J[0]<=box(a)[0]<box(a)[1]<=J[1]for a in A)
assert box('3')[1]<box('2')[0]<box('2')[1]<box('1')[0]
def side(b):
 B=set(b.split(','));M=max(map(len,B))-1
 assert B=={x[::-1]for x in B}
 def good(w):return all(b not in w for b in B)
 P={w[:i] for w in B for i in range(len(w))}
 @cache
 def ctx(w):return max((p for p in P if w.endswith(p)),key=len)
 @cache
 def step(s,j):return ctx(s+j) if good(s+j) else None
 V=set(P)
 while (W:={s for s in V if any(step(s,j) in V for j in A)})!=V:V=W
 @cache
 def top(w,c):
  a=w;p=len(w)%2
  for _ in range(56):
   j=next(d for d in (A[::-1] if p else A) if step(c,d) in V)
   a+=j;c=step(c,j);p^=1
  return box(a)[1]
 nd=0;todo=[('','')]
 while todo:
  p,q=todo.pop();nd+=1
  if 3+box(p)[1]+box(q)[1]<=t:continue
  assert len(p)<N or len(q)<N,(p,q)
  if len(q)==N or (len(p)<N and box(p)[1]-box(p)[0]>=box(q)[1]-box(q)[0]):
   cand=((p+d,q) for d in A)
  else:cand=((p,q+d)for d in A)
  todo.extend((x,y)for x,y in cand if good(x[::-1]+'3'+y))
 return good,ctx,V,top,M,nd
s=[side(b)for b in sys.argv[1].split('/')]
assert len(s)==2
out=[]
for z in sys.argv[4:]:
 p,q=z.split('/');tested=0
 for i,(arm,other) in enumerate(((p,q),(q,p))):
  ok,ctx,V,top,M,nd=s[i];good,oth,U,upper,_,_=s[1-i]
  assert ok(arm) and good(other) and ctx(arm) in V and oth(other) in U
  for j,d in enumerate(arm):
   if d!='3':continue
   tested+=1
   x=arm[:j][::-1]+'3'+other;y=arm[j+1:]
   assert 3+upper(x,oth(other))+top(y,ctx(arm))<=t,(arm,other,j)
  todo=['']
  while todo:
   z0=todo.pop();h=arm+z0[::-1]+'3'
   if len(z0)>=M:
    c=ctx(z0[::-1]+'3')
    if c not in V or 3+box(z0)[1]+top('',c)<=t:continue
   elif 3+box(z0)[1]+J[1]<=t:continue
   if ok(h) and ctx(h) in V:
    tested+=1
    assert 3+upper(z0+arm[::-1]+'3'+other,oth(other))+top('',ctx(h))<=t,(arm,other,z0)
   if len(arm)+len(z0)+1<N:
    todo.extend(z0+d for d in A if ok('3'+z0+d))
 out.append(dict(root=z,noncenter_probes=tested))
print(json.dumps(dict(guard=t.__str__(),background_nodes=[row[-1] for row in s],roots=out)))
