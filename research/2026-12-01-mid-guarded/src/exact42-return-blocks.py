"""Projective conjugacy test for several independent exact height fibers."""
from math import gcd,isqrt
from itertools import product,combinations
from functools import reduce
import json,sys
C=('131','31323','32313')
good=lambda w:all(w0 not in w for w0 in C)
def M(w):
 r=1,0,0,1
 for a in map(int,w):r=mul(r,(0,1,1,a))
 return r
def mul(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def inv(X):a,b,c,d=X;return d,-b,-c,a
def canon(X):
 g=reduce(gcd,X);g=g if next(x for x in X if x)!=abs(next(x for x in X if x)) else -g
 # canonical first nonzero positive
 return tuple(-x//g for x in X)
def pure(w):
 P=M(w);d=(P[3]-P[0])**2+4*P[1]*P[2]
 return d
P='133121';Q='2333'
H=mul(inv(M(Q)),mul((-5,6,0,5),M(P)))
table={}
for n in range(1,9):
 for w in map(''.join,product('123',repeat=n)):
  if good(w*5):table[canon(M(w))]=w
rows=[]
for key,w in table.items():
 v=table.get(canon(mul(H,mul(M(w),inv(H)))))
 if v and good(P+w*3) and good(Q+v*3):
  rows.append((w,v,pure(w)))
rows.sort(key=lambda x:(len(x[0])+len(x[1]),x))
# Pair two distinct same-length codes with all seams allowed; a witness of H(F_w)=F_v(H)
# plus equality at the original periodic seed proves the identity under arbitrary concatenation.
valid=[]
for (u,v,a),(x,y,b) in combinations(rows,2):
 if len(u)!=len(x)or len(v)!=len(y)or u==x or v==y:continue
 if min(len(u),len(v))<4:continue
 if all(good(w+z)for W in[(u,x),(v,y)]for w,z in product(W,repeat=2)):
  valid.append(((u,v),(x,y)))
print(json.dumps(dict(transform=H,pairs=rows[:50],count=len(rows),free_two_modes=valid[:25]),indent=2))
