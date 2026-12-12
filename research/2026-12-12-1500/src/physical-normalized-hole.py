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
from itertools import product
from bisect import bisect_left
from math import sqrt
def cv(w):
 a,b=0,1
 for d in w:a,b=b,a+int(d)*b
 return a,b
def candidate(name,g,k,ty,m,M):
 p=Path('fresh42')/name;j=json.loads((p/'candidate.json').read_text());n,L,grid,S,bands=parse(p)
 u,v=divmod(g,n);B=j['forbidden'];E=json.loads((p/'roots/113-111/entry.json').read_text())
 _,_,actual_left,actual_right,*_=E['chain'][0]
 lower,upper=grid[k-L][1],grid[k-L+1][0]; mid=(lower+upper)/2
 Q={b[:i]for b in B for i in range(len(b))}
 def valid(w):return not any(a in w for a in B)
 def build(w,s):
  ctx,odd,last=j['geometry'][s];_,rr,A,_=S[s];a=sum(A)/2;R=[];S0=[w]
  for _ in range(8):
   S1=[]
   for w in S0:
    if len(w)%2==odd and w.endswith(last) and max((p for p in Q if w.endswith(p)),key=len)==ctx:
     x,y=cv(w);rs=F(x,y)
     if rr[0]<=rs<=rr[1]:R.append((float(y+x*a),w,x,y,rs))
    S1.extend(w+d for d in '123' if valid(w+d))
   S0=S1
  return sorted(R)
 A,Bs=build(actual_left,u),build(actual_right,v)
 assert A and Bs
 xx=[a[0] for a in Bs]
 pairs=[]
 for a in A:
  loc=bisect_left(xx,a[0]/sqrt(float(mid)))
  for z in range(max(0,loc-3),min(len(xx),loc+4)):
   c=Bs[z];al=sum(S[u][2])/2;ar=sum(S[v][2])/2
   AR=S[u][2];BR=S[v][2]
   lo=((a[3]+a[2]*AR[0])/(c[3]+c[2]*BR[1]))**2
   hi=((a[3]+a[2]*AR[1])/(c[3]+c[2]*BR[0]))**2
   if lower<=lo<=hi<=upper:
    q=((a[3]+a[2]*al)/(c[3]+c[2]*ar))**2
    score=abs(float(q-mid))+0.01*(abs(float(a[4]-sum(S[u][1])/2))+abs(float(c[4]-sum(S[v][1])/2)))
    pairs.append((score,q,a,c))
 for _,ratio,a,c in sorted(pairs)[:12]:
  def side(z,f,rr):
   p,_,A,H=z;aa=sum(A)/2
   def Z(x):return (-1 if p else 1)*(x-aa)*(1+rr*aa)/(1+rr*x)
   def d(u):return sorted(Z(x)*f for x in u)
   return d
  X,Y=side(S[u],F(1),a[4]),side(S[v],ratio,c[4])
  xl,xh=X(S[u][2]),X(S[u][3]);yl,yh=Y(S[v][2]),Y(S[v][3])
  lo,hi=bands[ty]
  def pos(t,k):return (1-t)*(xl[k]+yl[k])+t*(xh[k]+yh[k])
  if not pos(lo,1)<m<M<pos(hi,0):continue
  Q1=[('','')];ct=depth=leaves=0
  while Q1:
   x,y=Q1.pop();ct+=1;depth=max(depth,len(x)+len(y))
   l,r=X(hull(x));b,d=Y(hull(y))
   if r+d<m or l+b>M:leaves+=1;continue
   if len(x)+len(y)>=20:break
   if r-l>=d-b:Q1.extend((x+e,y)for e in '123' if valid(a[1]+x+e))
   else:Q1.extend((x,y+e)for e in '123' if valid(c[1]+y+e))
  else:
   aa,bb=sum(S[u][2])/2,sum(S[v][2])/2
   center=3+cf(a[1],aa)+cf(c[1],bb); scale=1/(a[3]+a[2]*aa)**2
   physical=[center+scale*x for x in [m,M]]
   return dict(name=name,row=[g,k,ty],physical_hole=list(map(dec,physical)),physical_width=dec(physical[1]-physical[0]),physical_prefixes=[a[1],c[1]],start=[actual_left,actual_right],admissible_pairs=len(pairs),ratio=str(ratio),target=list(map(str,[m,M])),explored=ct,terminal=leaves,maxdepth=depth)
 return dict(name=name,checked_pairs=len(pairs),closed=False)
for args in [('F2313',228,-62,16,F('0.36775'),F('0.36825')),('F1323',26,-86,15,F('0.24175'),F('0.24225'))]:
 print(json.dumps(candidate(*args)))
