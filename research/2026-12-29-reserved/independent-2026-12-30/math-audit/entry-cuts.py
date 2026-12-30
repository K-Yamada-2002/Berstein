from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,sys
D=json.load(open('literal-input.json'));B=D['bans']; pre=sorted({w[:i]for w in B for i in range(len(w))},key=lambda s:(-len(s),s))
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
root=Path('..'); chart=(root/'chart').read_text().splitlines();N,W,D,T,Q=map(int,chart[0].split());assert (N,W,D,T)==(42,419,208,64)
shapes=[list(map(int,r.split())) for r in chart[1:N+1]]; cuts=list(map(int,chart[N+1].split()))
assert sha256((root/'chart').read_bytes()).hexdigest()=='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'
row=62405; g,k=divmod(row,W); i,j=divmod(g//2,N);assert (i,j,g%2,k-W)==(1,32,0,-26)
vals=[]
for w,state in [('111111',1),('1231',32)]:
 lo,hi=extrema(w); a,b,c,d=matrix(w);assert d==13 and len(w)%2==0
 s=shapes[state];assert F(s[3],Q)<=F(c,d)<=F(s[4],Q)
 assert F(s[5],Q)<=lo[0]<=lo[1]<=F(s[6],Q)<F(s[7],Q)<=hi[0]<=hi[1]<=F(s[8],Q)
 vals.append((transform(w,lo[0]),transform(w,lo[1]),transform(w,hi[0]),transform(w,hi[1])))
x,X,y,Y=vals[0];u,U,v,V=vals[1];l=F(2999,3000);h=F(3001,3000)
rmin=l*(v-U)/(h*(Y-x));rmax=h*(V-u)/(l*(y-X))
assert F(cuts[k*T],Q)<rmin<rmax<F(cuts[(k+1)*T],Q)
a=(186*(X+U)+22*(Y+V))/208; b=(9*(x+u)+199*(y+v))/208
assert 3+h*a<F('4.311268')<F('4.311350055452570359')<F('4.312')<F('4.313149')<3+l*b
from itertools import islice
with (root/'rows').open() as f:r=list(map(int,next(islice(f,row,None)).split()))
assert (22,199) in set(zip(r[::2],r[1::2]))
def parse(path):
 out={}
 for line in path.read_text().splitlines():
  i,z,s,j,k,l,h=map(int,line.split()); assert i!=row and 0<=i<2*N*N*W and 0<=z<D and s in (0,1) and 0<=j<7 and -1<=k<=[2,4,4,3,3,3,1][j] and 0<=l<h<=1024
  key=(i,z,s,j,k);assert key not in out;out[key]=(l,h)
 return out
old=parse(root/'holes');new=parse(root/'selected'); assert len(old)==5772 and len(new)==5829 and old.keys()<=new.keys()
reserved=set(tuple(map(int,t.split()))for t in Path('../../reserved/research/2026-12-29-reserved/cells.txt').read_text().splitlines());assert len(reserved)==265 and all(i!=row for i,z in reserved)
changed={k for k,v in new.items() if k not in old or v!=old[k]}; assert len(changed)==72
for k in changed:
 assert k[:2] in reserved
 if k in old:assert new[k][0]<=old[k][0]<old[k][1]<=new[k][1]
# Independently bind every initial mark to valid row/cell, and confirm none at root.
with (root/'alarms').open() as f:
 next(f);nr=int(next(f));assert nr==11
 for _ in range(nr):next(f)
 count=int(next(f));marks=set()
 for line in f:
  i,z,s,k,j=map(int,line.split());assert i!=row and 0<=i<2*N*N*W and 0<=z<D and s in (0,1) and -1<=j<11
  v=(i,z,s,k,j);assert v not in marks;marks.add(v)
 assert len(marks)==count==2512758
print(json.dumps(dict(entry=row,ratio=[str(rmin),str(rmax)],scaled_band=[str(3+h*a),str(3+l*b)],base_cuts=len(old),final_cuts=len(new),reserved_cells=len(reserved),changes=len(changed),new_keys=len(new.keys()-old.keys()),enlarged=len(changed)-len(new.keys()-old.keys()),marks=len(marks)),indent=2))
