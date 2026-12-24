"""Second exact exclusion check: greedy continuation enclosure and backwards
nested fractions, alternate-arm splitting (not discovery's width choice).
This checks normalized witnesses in a fixed chart, not spectral gaps."""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import json,sys
chart,receipt=Path(sys.argv[1]),Path(sys.argv[2]);r=list(map(int,chart.read_text().split()));N,W,D,T,Q=r[:5];st=[r[5+9*i:5+9*(i+1)]for i in range(N)];cuts=r[5+9*N:5+9*N+W*T+1]

def greedy(i,lower):
 w=[]
 for k in range(84):
  d,j=(max if lower^(k%2==1)else min)((d,j)for d,j in enumerate(st[i][:3],1)if j>=0);w.append(d);i=j
 return w

def invert(w,a,b):
 for d in reversed(w):a,b=1/(d+b),1/(d+a)
 return a,b
A=[(*invert(greedy(i,True),F(0),F(1)),*invert(greedy(i,False),F(0),F(1)))for i in range(N)]
for i,(m0,m1,M0,M1)in enumerate(A):assert F(st[i][5],Q)<=m0<=m1<=F(st[i][6],Q)and F(st[i][7],Q)<=M0<=M1<=F(st[i][8],Q)

def check(a):
 row,atom=a['row'],a['atom'];g,k=divmod(row,W);g,p=divmod(g,2);i,j=divmod(g,N);x,y=map(F,a['shapes']);q=F(a['ratio']);z=F(a['height'])
 assert F(st[i][3],Q)<=x<=F(st[i][4],Q)and F(st[j][3],Q)<=y<=F(st[j][4],Q)and F(cuts[k*T],Q)<=q<=F(cuts[(k+1)*T],Q)and F(atom,D)<=z<=F(atom+1,D)
 def normalized(r,t,m,M):return max(F(0),min(F(1),(t-m)*(1+r*M)/((M-m)*(1+r*t))))
 @lru_cache(None)
 def axis(w,t,side):
  lo,hi=invert(w,A[t][0],A[t][3]);m0,m1,M0,M1=A[i if side==0 else j];r=x if side==0 else y;l,h=normalized(r,lo,m1,M1),normalized(r,hi,m0,M0)
  return (1-h,1-l)if side and p else(l,h)
 stack=[((),i,(),j)];calls=0;dmax=0
 while stack:
  u,s,v,t=stack.pop();calls+=1;n=len(u)+len(v);dmax=max(dmax,n);l,h=axis(u,s,0);k,g=axis(v,t,1);lo,hi=(l+q*k)/(1+q),(h+q*g)/(1+q)
  if z<lo or z>hi:continue
  assert n<40,(row,atom,'not excluded')
  if len(u)<=len(v):stack.extend((u+(d,),ss,v,t)for d,ss in enumerate(st[s][:3],1)if ss>=0)
  else:stack.extend((u,s,v+(d,),tt)for d,tt in enumerate(st[t][:3],1)if tt>=0)
 return dict(row=row,atom=atom,visits=calls,maxdepth=dmax)
E=[a for a in map(json.loads,receipt.read_text().splitlines())if a['excluded']]
R=[check(a)for a in E];print(json.dumps(dict(verified=len(R),visits=sum(x['visits']for x in R),maxdepth=max(x['maxdepth']for x in R),checks=R),indent=2))
