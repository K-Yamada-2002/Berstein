from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,sys
D=json.load(open('../e11/math-audit/literal-input.json'));B=D['bans']; pre=sorted({w[:i]for w in B for i in range(len(w))},key=lambda s:(-len(s),s))
def step(s,d):
 t=s+str(d)
 if any(t.endswith(w)for w in B):return None
 return next(w for w in pre if t.endswith(w))
def read(w):
 s=''
 for d in w:s=step(s,d);assert s is not None
 return s
def extrema(w):
 result=[]
 for low in (True,False):
  s=read(w); seq=[]
  for i in range(200):
   ds=[d for d in (1,2,3) if step(s,d)is not None]
   d=(max if (i%2==0)==low else min)(ds);seq.append(d);s=step(s,d)
  l,h=F(0),F(1)
  for d in reversed(seq):l,h=1/(d+h),1/(d+l)
  result.append((l,h))
 return result
def matrix(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 assert abs(a*d-b*c)==1
 return a,b,c,d
def transform(w,t):
 a,b,c,d=matrix(w);return (a*t+b)/(c*t+d)
root=Path('../rescache/state'); chart=(root/'chart').read_text().splitlines();N,W,D,T,Q=map(int,chart[0].split());assert (N,W,D,T)==(42,419,208,64)
shapes=[list(map(int,r.split())) for r in chart[1:N+1]]; cuts=list(map(int,chart[N+1].split()))
assert sha256((root/'chart').read_bytes()).hexdigest()=='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'
row=62405; g,k=divmod(row,W); i,j=divmod(g//2,N);assert (i,j,g%2,k-W)==(1,32,0,-26)
vals=[]
for w,state in [('111111',1),('1231',32)]:
 lo,hi=extrema(w); a,b,c,d=matrix(w);assert d==13 and len(w)%2==0
 s=shapes[state];assert F(s[3],Q)<=F(c,d)<=F(s[4],Q)
 assert F(s[5],Q)<=lo[0]<=lo[1]<=F(s[6],Q)<F(s[7],Q)<=hi[0]<=hi[1]<=F(s[8],Q)
 vals.append((transform(w,lo[0]),transform(w,lo[1]),transform(w,hi[0]),transform(w,hi[1])))
x,X,y,Y=vals[0];u,U,v,V=vals[1];l=F(14999,15000);h=F(15001,15000)
rmin=l*(v-U)/(h*(Y-x));rmax=h*(V-u)/(l*(y-X))
assert F(cuts[k*T],Q)<rmin<rmax<F(cuts[(k+1)*T],Q)
a=(186*(X+U)+22*(Y+V))/208; b=(9*(x+u)+199*(y+v))/208
# Exact enclosure of the cap and inward rounded public decimal.
from math import isqrt
S=10**100;t=isqrt(10*S*S);lower=F(16867,3834)-F(107,3834)*F(t+1,S);upper=F(16867,3834)-F(107,3834)*F(t,S)
assert 3+h*a< F('4.311') < lower < upper < F('4.311068411675008715') < F('4.312') < 3+l*b
assert F('4.311068411675008714')<lower
from itertools import islice
with (root/'rows').open() as f:r=list(map(int,next(islice(f,row,None)).split()))
assert (22,199) in set(zip(r[::2],r[1::2]))
# The target flags are the exact full sorted plan; there is no activated mark on root.
with open('pair-live.plan') as f:
 next(f);n=int(next(f));assert n==2;[next(f) for _ in range(n)];count=int(next(f));records=set()
 for line in f:
  i,z,side,k,rule=map(int,line.split());assert i!=row and 0<=i<2*N*N*W and 0<=z<D and side in (0,1) and 0<=k<=5 and rule in (0,1)
  assert (i,z,side,k,rule) not in records;records.add((i,z,side,k,rule))
 assert len(records)==count==1167207
print(json.dumps(dict(entry=row,range=[str(3+h*a),str(3+l*b)],ratio=[str(rmin),str(rmax)],epsilon='1/15000',cap_enclosure=[str(lower),str(upper)],marks=count),indent=2))
