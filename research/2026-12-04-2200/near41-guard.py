from fractions import Fraction as F
from itertools import product
from collections import deque
import json
B=('131','213','312','313'); A='123'; cap=F(515,126)
J=F(1,4),F(4,5)
assert all(J[0]<=1/(d+J[1])<=1/(d+J[0])<=J[1] for d in (1,2,3))
def legal(w):return not any(b in w for b in B)
def box(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
assert box('11')[1]==F(9,14)
assert box('2')[1]==F(4,9)>box('3')[1]
assert 3+box('11')[1]+box('2')[1]==cap<4.09
# At each non-marked 3, an adjacent 1 forces the next digit to be 1;
# the 131 ban ensures at most one such adjacent 1. Every other tail
# starts 2 or 3. The first two symbols of each marked arm are binary.
root=('12122','2122')
assert all(legal(p) and set(p[:2])<=set('12')for p in root)
S={b[:i]for b in B for i in range(len(b))}
def st(w):return max((s for s in S if w.endswith(s)),key=len)
alive=tuple(sorted(S))
def pad(s):
 todo=deque([(s,'')]);seen={s}
 while todo:
  u,v=todo.popleft()
  if legal(u+'222'):return v
  for d in A:
   x=st(u+d)
   if legal(u+d)and x not in seen:
    seen.add(x);todo.append((x,v+d))
 raise AssertionError(s)
P={s:pad(s)for s in alive}
assert all(legal(x+P[x]+'222'+P[y][::-1]+y[::-1])for x,y in product(alive,repeat=2))
# The older quadratic height 4.1 witness remains legal. Verify its
# period by full repeated segments, then solve two explicit fixed-point polynomials.
arms=[('12122','2311'),('2122','1111112221')]
def mat(w):
 a,b,c,d=1,0,0,1
 for j in reversed(w):a,b,c,d=c,d,a+int(j)*c,b+int(j)*d
 return a,b,c,d
for p,r in arms:assert legal(p+r*4)
# Fixed points in the common quadratic field, obtained by exact symbolic arithmetic.
from math import isqrt
def exact(p,r):
 a,b,c,d=mat(r);D=(a-d)**2+4*b*c
 k=int(isqrt(D//11));assert 11*k*k==D
 v,w=F(a-d,2*c),F(k,2*c)
 a,b,c,d=mat(p)
 x,y=a*v+b,a*w;s,t=c*v+d,c*w
 g=s*s-11*t*t
 return (x*s-11*y*t)/g,(y*s-x*t)/g
a,b=map(lambda p:exact(*p),arms)
assert a[0]+b[0]+3==F(41,10) and a[1]+b[1]==0
print(json.dumps(dict(bans=B,background_cap=str(cap),roots=root,pad=P,seams=len(P)**2,arms=arms,
                      exact_pairs=[[str(v)for v in a],[str(v)for v in b]],exact='41/10'),indent=2))
