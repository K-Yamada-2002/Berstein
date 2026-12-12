"""Prove absence of a target range for two fixed artificial parameter points.
This is not a gap in the classical spectra, nor an assertion that the
parameter triple is realized by a physical marked root."""
from fractions import Fraction as F
from pathlib import Path
import json
from decimal import Decimal,localcontext
unit=1<<48
def cf(w,a):
 for k in reversed(w):a=1/(int(k)+a)
 return a
def hull(w):return sorted((cf(w,F(0)),cf(w,F(1))))
def dec(x):
 with localcontext() as c:c.prec=20;return str(Decimal(x.numerator)/Decimal(x.denominator))

def parse(path):
 src=iter((path/'candidate.dat').read_text().split())
 assert next(src)=='FREIMAN_DYADIC_GRAPH_V1'
 n,e,L,H,t,P,root=(int(next(src)) for _ in range(7))
 def box():return tuple(F(int(next(src)),unit)for _ in range(2))
 bands=[box()for _ in range(t)]
 for _ in range(P*3):next(src)
 grid=[box()for _ in range(H-L+2)]
 S=[]
 for i in range(n):
  w=box();odd=int(next(src));r=box();a,N=(int(next(src))for _ in range(2));tails=[box()for _ in range(N)]
  p=None
  for j in range(e):
   state=int(next(src))
   if state>=0:
    tokens=[int(next(src))for _ in range(10)]
    if j==0:
     assert tokens[-2]==a and state==i
     p=tokens[-1]
  assert p is not None
  S.append((odd,r,tails[a],tails[p]))
 assert next(src,None) is None
 return n,L,grid,S,bands

def run(name,g,k,ty,m,M):
 p=Path('fresh42')/name;j=json.loads((p/'candidate.json').read_text());n,L,grid,S,bands=parse(p)
 u,v=divmod(g,n);B=j['forbidden'];l,r=(j['geometry'][a][0] for a in (u,v))
 ratio=(grid[k-L][0]+grid[k-L+1][1])/2
 assert grid[k-L][1]<=ratio<=grid[k-L+1][0]
 def side(z,f):
  p,R,A,H=z;rr=sum(R)/2;aa=sum(A)/2
  def Z(a):return (-1 if p else 1)*(a-aa)*(1+rr*aa)/(1+rr*a)
  def d(u):return sorted(Z(x)*f for x in u)
  return d
 X,Y=side(S[u],F(1)),side(S[v],ratio)
 xl,xh=X(S[u][2]),X(S[u][3]);yl,yh=Y(S[v][2]),Y(S[v][3])
 lo,hi=bands[ty]
 def pos(t,q):return (1-t)*(xl[q]+yl[q])+t*(xh[q]+yh[q])
 assert pos(lo,1)<m<M<pos(hi,0)
 def valid(w):return not any(a in w for a in B)
 Q=[('','')];count=0;maxdepth=0;leaves=0
 while Q:
  x,y=Q.pop();count+=1;maxdepth=max(maxdepth,len(x)+len(y))
  a,b=X(hull(x));c,d=Y(hull(y))
  if b+d<m or a+c>M:leaves+=1;continue
  assert len(x)+len(y)<30, (x,y)
  if b-a>=d-c:Q.extend((x+s,y)for s in '123' if valid(l+x+s))
  else:Q.extend((x,y+s)for s in '123' if valid(r+y+s))
 return dict(name=name,row=[g,k,ty],contexts=[l,r],interval=list(map(str,[m,M])),parent_inner=list(map(dec,[pos(lo,1),pos(hi,0)])),ratio=str(ratio),explored=count,terminal=leaves,maxdepth=maxdepth)
for args in [('F2313',228,-62,16,F('0.36775'),F('0.36825')),('F1323',26,-86,15,F('0.24175'),F('0.24225'))]:
 print(json.dumps(run(*args)))
