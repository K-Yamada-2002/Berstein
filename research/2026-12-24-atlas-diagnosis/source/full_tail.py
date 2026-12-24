"""Rigorous finite-cylinder exclusion of exact normalized witness points from
full future-tail hulls, independent of the failed sufficient donor mask.
No inference about actual spectral gaps or reachability of sampled shapes."""
from fractions import Fraction as F
from pathlib import Path
import sys,json
from functools import lru_cache
chart=Path(sys.argv[1]);raw=list(map(int,chart.read_text().split()));N,W,D,T,Q=raw[:5];st=[raw[5+9*i:5+9*(i+1)]for i in range(N)];cut=raw[5+9*N:5+9*N+W*T+1]
# Independently bound extrema by rational DP from [0,1].
A=[(F(0),F(1),F(0),F(1))]*N
for _ in range(56):
 B=[]
 for row in st:
  v=[(1/(d+A[j][3]),1/(d+A[j][2]),1/(d+A[j][1]),1/(d+A[j][0]))for d,j in enumerate(row[:3],1)if j>=0]
  B.append(tuple(g(z[i]for z in v)for i,g in enumerate((min,min,max,max))))
 A=B
for i,(ml,mh,Ml,Mh)in enumerate(A):
 assert F(st[i][5],Q)<=ml<=mh<=F(st[i][6],Q) and F(st[i][7],Q)<=Ml<=Mh<=F(st[i][8],Q)

def matstep(f,d):a,b,c,e=f;return b,a+d*b,e,c+d*e
def hull(f,t):
 a,b,c,d=f;x,y=A[t][0],A[t][3];l=(a*x+b)/(c*x+d);h=(a*y+b)/(c*y+d);return min(l,h),max(l,h)
def norm(r,x,m,M):return max(F(0),min(F(1),(x-m)*(1+r*M)/((M-m)*(1+r*x))))

def prove(row,atom,x,y,q,z,depth):
 g,k=divmod(row,W);g,s=divmod(g,2);i,j=divmod(g,N)
 assert F(st[i][3],Q)<=x<=F(st[i][4],Q) and F(st[j][3],Q)<=y<=F(st[j][4],Q)
 assert F(cut[k*T],Q)<=q<=F(cut[(k+1)*T],Q) and F(atom,D)<=z<=F(atom+1,D)
 calls=0;branches=0;lim=0;lower=F(-1);upper=F(2)
 @lru_cache(maxsize=100000)
 def box(f,t,side):
  aa,bb=hull(f,t);u=i if side==0 else j;r=x if side==0 else y;ml,mh,Ml,Mh=A[u]
  l,h=norm(r,aa,mh,Mh),norm(r,bb,ml,Ml)
  if side and s:l,h=1-h,1-l
  return l,h
 stack=[((1,0,0,1),i,(1,0,0,1),j,0)]
 while stack:
  f,a,g,b,n=stack.pop();calls+=1;lim=max(lim,n)
  p,r=box(f,a,0);u,v=box(g,b,1);l,h=(p+q*u)/(1+q),(r+q*v)/(1+q)
  if h<z:lower=max(lower,h);continue
  if l>z:upper=min(upper,l);continue
  if n>=depth or calls>1000000:return dict(excluded=False,calls=calls,max_depth=lim)
  if r-p>=q*(v-u):
   for d,t in enumerate(st[a][:3],1):
    if t>=0:stack.append((matstep(f,d),t,g,b,n+1))
  else:
   for d,t in enumerate(st[b][:3],1):
    if t>=0:stack.append((f,a,matstep(g,d),t,n+1))
 return dict(excluded=True,calls=calls,max_depth=lim,nearest_outer_bounds=[str(lower),str(upper)],gap_width=str(upper-lower))

def main():
 for line in Path(sys.argv[2]).read_text().splitlines():
  r,a,b,passed,_,_=map(int,line.split()[:6]);assert b==a+1
  if passed:continue
  X,Y,R,Z=map(int,line.split()[6:]);x,y,q,z=F(X,2*Q),F(Y,2*Q),F(R,2*Q),F(Z,2*Q*D)
  data=dict(row=r,atom=a,shapes=[str(x),str(y)],ratio=str(q),height=str(z))
  result=prove(r,a,x,y,q,z,int(sys.argv[3]));print(json.dumps({**data,**result}),flush=True)
if __name__=='__main__':main()
