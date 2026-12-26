"""Independent integer-continuant support audit and sampled-hole binding."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import json,sys
from audit_roots import literal,mat,image
P=Path(sys.argv[1]);rootnum=int(sys.argv[2]);maskfile=Path(sys.argv[3]);witnesses=sys.argv[4:]
ls=(P/'chart').read_text().splitlines();N,W,D,T,Q=map(int,ls[0].split());E=[list(map(int,x.split()))for x in ls[1:N+1]]
partial=[list(map(int,x.split()))for x in ls[N+2:]]
mask=maskfile.read_text().splitlines();n,S=map(int,mask[0].split());assert n==N
bits=mask[1:];K=7
roots=json.load(open(P/'roots.json'));cfg=json.load(open(roots['source']));L,G,pad=literal(cfg['bans'])
root=roots['roots'][rootnum]
# Determine width order using independent exact greedy continuation endpoints.
def width(w):
 s=''
 for d in w:s=G[s][d]
 tails=[]
 for wantmin in (True,False):
  a=s;t=''
  for k in range(100):
   d=(max if (k%2==0)==wantmin else min)(G[a]);t+=d;a=G[a][d]
  tails.append(image(w+t,(F(0),F(1))))
 tails.sort()
 return tails[1][0]-tails[0][1],tails[1][1]-tails[0][0]
w,v=root['pair'];u,z=width(w),width(v)
if z[0]>u[1]:w,v=v,w
else:assert u[0]>=z[1] or w==v
i,j=divmod(root['row']//W//2,N)
mark=[[False]*S for _ in E]
def shape_box(i):l,h=E[i][3:5];return F(l,Q),F(h,Q)
def evaluate(m,x):a,b,c,d=m;return (a*x+b)/(c*x+d)
def put(i,b):
 l,h=b;lo,hi=shape_box(i);assert lo<=l<=h<=hi
 a,z=E[i][3:5]
 for k in range(S):
  x=F(a+(z-a)*k//S,Q);y=F(a+(z-a)*(k+1)//S,Q)
  if max(x,l)<=min(y,h):mark[i][k]=True
 for row in partial:
  if row[i]>=0:put(row[i],b)
def traverse(i,m,b,k):
 if not k:
  l,h=sorted(evaluate(m,x)for x in b);put(i,(l,h));return 1
 a,b0,c,d=m;count=0
 for digit,j in enumerate(E[i][:3],1):
  if j>=0:
   # Compose F_digit on the LEFT of current shape-update matrix.
   count+=traverse(j,(c,d,a+digit*c,b0+digit*d),b,k-1)
 return count
paths=sum(traverse(i,(1,0,0,1),shape_box(i),K)for i in range(N))
early=0
for w,i in ((w,i),(v,j)):
 _,_,d,b=mat(w);r=F(b,d)
 for k in range(K):early+=traverse(i,(1,0,0,1),(r,r),k)
actual=[''.join('1'if x else '0'for x in row)for row in mark];assert actual==bits
def member(i,r):
 a,b=E[i][3:5]
 return any(x and a+(b-a)*k//S<=r<=a+(b-a)*(k+1)//S for k,x in enumerate(mark[i]))
count=0
for path in witnesses:
 for line in Path(path).read_text().splitlines():
  z=json.loads(line);g=z['row']//W;i,j=divmod(g//2,N);r,s=z['shape'];assert member(i,r)and member(j,s);count+=1
print(json.dumps({'candidate':str(P),'root':rootnum,'K':K,'S':S,'all_paths':paths,'early_paths':early,'marked':sum(map(sum,mark)),'total':N*S,'sample_witnesses_bound':count}))
