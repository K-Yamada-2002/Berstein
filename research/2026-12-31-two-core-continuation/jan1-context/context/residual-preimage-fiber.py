"""Exact ancestor-fiber diagnosis at one actual exceptional history
and midpoint of an unresolved adaptive leaf. Empty frontier proves
insufficient fixed rewind for this physical target; nonempty is only
finite outer possibility."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import json,sys
Q=1<<40
C=[list(map(int,l.split()))for l in Path('../rescache/state/chart').read_text().splitlines()[1:43]]
X=json.load(open('residual-preimage-pair.json'))['results'][-1];assert X['witness']
B=X['witness'];t=F(B['normalized_height']);rec={'index':X['leaf']}
words=[('111111','1231')[B[s]['root']]+B[s]['word']for s in ('left','right')]
def matrix(w):
 a,b,c,d=1,0,0,1
 for z in map(int,w):a,b,c,d=b,a+b*z,d,c+d*z
 return a,b,c,d
def image(w,x):a,b,c,d=matrix(w);return (a*x+b)/(c*x+d)
def end(w,i):
 m0,m1,M0,M1=[F(x,Q)for x in C[i][5:9]]
 A=sorted(image(w,x)for x in(m0,m1));B=sorted(image(w,x)for x in(M0,M1))
 return (B,A)if len(w)%2 else(A,B)
X,Y=end(words[0],20),end(words[1],22)
s=1-t if len(words[0])%2 else t
Tlo=(1-s)*(X[0][0]+Y[0][0])+s*(X[1][0]+Y[1][0]);Thi=(1-s)*(X[0][1]+Y[0][1])+s*(X[1][1]+Y[1][1])
assert Tlo<=Thi
lang=json.load(open('../obstruction-main/language.json'));bans=lang['bans']+lang['extra']
def legal(w):return not any(b in w for b in bans)
@lru_cache(None)
def hull(w):
 a,b=F(1,4),F(4,5)
 for d in map(int,w[::-1]):a,b=1/(d+b),1/(d+a)
 return a,b
def check(i,j,K=90,N=50000):
 x,y=words[0][:-i]if i else words[0],words[1][:-j]if j else words[1]
 assert legal(x)and legal(y)
 stack=[(x,y,0)];nodes=depth=0;gap=None
 while stack:
  x,y,k=stack.pop();nodes+=1;depth=max(depth,k)
  if nodes>N:return dict(excluded=False,limit='nodes',nodes=nodes,depth=depth)
  a,b=hull(x);c,d=hull(y)
  if b+d<Tlo or Thi<a+c:
   m=max(Tlo-b-d,a+c-Thi);gap=m if gap is None else min(m,gap);continue
  if k==K:return dict(excluded=False,limit='depth',nodes=nodes,depth=depth,first_outer=[x,y])
  swap=(b-a)<(d-c)
  for z in '123':
   w=(y if swap else x)+z
   if legal(w):stack.append((x,w,k+1)if swap else(w,y,k+1))
 return dict(excluded=True,nodes=nodes,depth=depth,margin=str(gap))
out=[]
for i in range(5):
 for j in range(9):
  v=check(i,j,60,30000);out.append(dict(rewind=[i,j],**v))
  print(i,j,v['excluded'],v['nodes'],v['depth'],file=sys.stderr,flush=True)
print(json.dumps(dict(residual_leaf=rec['index'],t=str(t),source_words=words,absolute_height=[str(Tlo+3),str(Thi+3)],cases=out,
 scope='finite paired-history point and fixed ancestor nested-fiber exclusion only'),indent=2))
