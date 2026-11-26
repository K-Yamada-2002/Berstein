"""Independent rational replay of the seven-phase mesh."""
import gzip
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from math import isqrt, log
from itertools import product
from pathlib import Path
import json,sys
B=10**66
def root(k):
 r=isqrt(k*B**2)
 return Q(r,B),Q(r+1,B)
def scaled(a):return (a,a)
def env(u):return min(u),max(u)
def add(A,B):return A[0]+B[0],A[1]+B[1]
def mul(A,B):return env([a*b for a,b in product(A,B)])
def sub(A,B):return A[0]-B[1],A[1]-B[0]
def div(A,B):
 assert B[0]*B[1]>0
 return env([a/b for a,b in product(A,B)])
@cache
def mt(w):
 a,b,c,d=1,0,0,1
 for z in map(int,w[::-1]):a,b,c,d=c,d,a+z*c,b+z*d
 return a,b,c,d
def f(w,T):
 a,b,c,d=mt(w)
 return env([(a*t+b)/(c*t+d) for t in T])
def mm(A,B):return tuple(sum(A[i*2+k]*B[k*2+j] for k in range(2)) for i in range(2) for j in range(2))
def inv(m):
 a,b,c,d=m;return d,-b,-c,a
def co(t,g):return mm(mm(t,g),inv(t))
def equal(m,n):return all(a*d==b*c for (a,b),(c,d) in product(zip(m,n),repeat=2))
P,V='12122','23112311';S,W='2122','1111112221'
R=(-10,11,0,10)
old=co(mt(P),mt(V))
assert equal(old,co(R,co(mt(S),mt(W))))
a,b,c,d=old
rt=root(11)
assert -c*(1328**2-99)==1805**2*b and c*(-2*1328)==1805*(d-a)
alpha=div(sub(scaled(1328),mul(scaled(3),rt)),scaled(1805))
beta=div(add(scaled(1328),mul(scaled(3),rt)),scaled(1805))
X=add(scaled(199),mul(scaled(60),rt))
lam=div(scaled(Q(1)),mul(X,X))
assert lam[1]<Q(7,10**6)
J=Q(2637,10000),Q(7914,10000)
for x in '123':assert J[0]<=f(x,J)[0]<=f(x,J)[1]<=J[1]
rules='131 2313 3132 323 23121 12132 23122 22132 22312 21322'.split()
assert all('3' in w and len(w)<=5 and w[::-1] in rules for w in rules)
def legal(s):return all(w not in s for w in rules)
w3=list(map(''.join,product('123',repeat=3)))
assert max(3+f(p,J)[1]+f(q,J)[1] for p,q in product(w3,repeat=2) if legal(p[::-1]+'3'+q))<Q('4.098')
torus=['12221','1221122'],['22112','2212211']
squares=[('', '')]+[(''.join(torus[0][i]*2 for i in ix),''.join(torus[1][i]*2 for i in ix)) for n in (1,2) for ix in product(range(2),repeat=n)]
Z=Q(1,10**8)
near=(alpha[0]-Z,alpha[1]+Z)
small=Q(2,10**9)
assert lam[1]*Q(1,4000)<small
assert (beta[1]-alpha[0])*small/(1-small)<Z
error=Q(11,10**8)
factors=[]
for l,r in squares:
 X,Y=co(mt('12'),mt(l)),co(mt('21'),mt(r))
 assert equal(X,co(R,Y))
 assert '3' not in l+r and X[0]*X[3]-X[1]*X[2]==1
 def den(z):return add(mul(scaled(X[2]),z),scaled(X[3]))
 u,v=den(alpha),den(near)
 assert min(abs(t) for t in v)>0 and v[0]*v[1]>0
 h=div(u,v);h=mul(h,h)
 assert (1-error)*(1+small)**2<=h[0]<=h[1]<=(1+error)*(1-small)**2
 factors.append(div(scaled(Q(1)),mul(u,u)))
blob=Path(sys.argv[1]).read_bytes()
assert sha256(blob).hexdigest()=='7bff9f304b282010ef0508346822f6b75ea87c87dcb8ee0365e4a3cb4be4db32'
pts=json.loads(gzip.decompress(blob))
end=sub(root(2),scaled(1))
C=scaled(Q(11,10))
@cache
def coord(w,j):
 pre,cycle,guard=(S,W,'2122111111') if j else (P,V,'121222311')
 assert w.startswith(guard)
 assert all(legal(pre+cycle*n+w[len(pre):]+'2'*6) for n in range(3))
 assert all('3' not in (pre+cycle*n+w[len(pre):])[:6] for n in range(3))
 v=f(w,end)
 if j:v=sub(C,v)
 h=div(sub(v,alpha),sub(v,beta))
 assert max(abs(x) for x in h)<Q(1,4000)
 return h
@cache
def tilt(k):
 return (lam[0]**k,lam[1]**k) if k>=0 else (lam[1]**k,lam[0]**k)
bound=Q('1.0017');mid=Q('0.0000001');min_n=5
@cache
def rounds(q):
 return q.numerator*B//q.denominator
targets=(mid*lam[0]/Q('1.0005'),mid*Q('1.0005'))
for j,ps in enumerate(pts):
 ans=[]
 for l,r in ps:
  x,y=coord(l,0),coord(r,1)
  g=mul(sub(alpha,beta) if j else sub(beta,alpha),sub(x,y))
  assert g[0]>0
  for v in factors:
   d=mul(v,g)
   # Floating point NOMINATION only. Each admitted point is then
   # independently enclosed and all final ratios are tested exactly.
   at=round(log(float(mid)/float(d[0]))/log(float(lam[0])))
   for n in range(at-2,at+3):
    if n<1-min_n:continue
    u,v=mul(d,tilt(n))
    if u<=targets[1] and v>=targets[0]:
     ans.append((rounds(u),rounds(v)+1))
 ans.sort()
 assert len(ans)>=2
 assert ans[-1][0]*(1-error)>mid*B
 assert ans[-1][0]*(1-error)*lam[0]>ans[0][1]*(1+error)
 assert all(v*(1+error)<u*bound*(1-error) for ((u,_),(_,v)) in zip(ans,ans[1:]))
 assert tilt(min_n)[0]*mid>Q(1,10**33)
 print('independent seven-phase replay',j,len(ans),'ratio < 1.0017 and radius >= 1e-33',flush=True)
