"""Replay a fixed chart's midpoint obstruction with ordinary fractions.
This checks a frozen availability mask, not the soundness of earlier search pruning.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from bisect import bisect_left,bisect_right
import sys,json,os
graph,bits,g,k,t=sys.argv[1:6]
g,k,t=map(int,(g,k,t))
S=2**48
lines=Path(graph).read_text().splitlines();n,ext,lo,hi,T,P,_=map(int,lines[0].split()[1:])
bands=[tuple(F(int(x),S)for x in z.split())for z in lines[1:1+T]]
i=1+T
pairs=[tuple(map(int,z.split()))for z in lines[i:i+P]]; i+=P
G=[tuple(map(int,z.split()))for z in lines[i:i+hi-lo+2]];i+=hi-lo+2
shape=[];tail=[];moves=[];anchor=[];parity=[]
for a in range(n):
 p,r,s,b,num=map(int,lines[i+1].split());i+=2
 shape.append((r,s));anchor.append(b);parity.append(p)
 tail.append([tuple(F(int(z),S)for z in q.split())for q in lines[i:i+num]]);i+=num
 moves.append([tuple(map(int,z.split()))for z in lines[i:i+ext]]);i+=ext
assert i==len(lines)
available=Path(bits).read_bytes(); assert len(available)==n*n*(hi-lo+1)*T
I,J=divmod(g,n);H=k-lo
rlo,rhi=G[H][0],G[H+1][1]
def parameter(a,b,name):
 if name not in os.environ:return F((a+b)//2,S)
 x=F(os.environ[name]);assert 0<=x<=1
 return (a+(b-a)*x)/S
rhos=parameter(rlo,rhi,'BOX_RHO')
physical=sys.argv[6].split('/') if len(sys.argv)>6 else None
ratio_bounds=(rhos,rhos); qfixed={}
if physical:
 def mat(w):
  a,b,c,d=1,0,0,1
  for x in reversed(w):a,b,c,d=c,d,a+int(x)*c,b+int(x)*d
  return c,d
 zz=[]
 for i,w in zip((I,J),physical):
  c,d=mat(w);assert i not in qfixed or qfixed[i]==F(c,d);qfixed[i]=F(c,d)
  assert F(shape[i][0],S)<=qfixed[i]<=F(shape[i][1],S)
  zz.append(tuple((d+c*t)**2 for t in tail[i][anchor[i]]))
 X,Y=zz;ratio_bounds=(X[0]/Y[1],X[1]/Y[0])
 assert F(G[H][1],S)<=ratio_bounds[0]<=ratio_bounds[1]<=F(G[H+1][0],S)
 if len(sys.argv)>7 and sys.argv[7]=='remap':
  rlo=(ratio_bounds[0].numerator*S)//ratio_bounds[0].denominator
  rhi=-((-ratio_bounds[1].numerator*S)//ratio_bounds[1].denominator)
def fl(x):return (x.numerator*S)//x.denominator
def ce(x):return -fl(-x)
if physical:
 a,b=qfixed[I],qfixed[J]
 print(g,k,fl(a),ce(a),fl(b),ce(b),fl(ratio_bounds[0]),ce(ratio_bounds[1]));sys.exit()
def C(a,b):return -((-a)//b)
def mapped(x,y):
 if x[2] and x[2]==y[2]:return H,H
 l,u=(y[3]*S)//x[4],C(y[4]*S,x[3])
 L,U=(rlo*l)//S,C(rhi*u,S)
 if L<G[0][1] or U>G[-1][0]:return None
 a=bisect_right([z[1]for z in G],L)-1
 b=bisect_left([z[0]for z in G],U)-1
 a=min(a,len(G)-2);b=max(a,b)
 assert G[a][1]<=L<=U<=G[b+1][0]
 return a,b
@cache
def z(i,j):
 b=anchor[i]
 if b==j:return F(0),F(0)
 r,s=shape[i];q=qfixed.get(i,parameter(r,s,"BOX_LEFT" if i==I else "BOX_RIGHT"))
 l,h=tail[i][j];a,d=tail[i][b]
 assert 0<=q<=1 and 0<=l<=h<1
 def f(x,y):return (x-y)*(1+q*y)/(1+q*x)
 p,w=f(l,d),f(h,a)
 return (-w,-p) if parity[i]else (p,w)
@cache
def endpoint(i,j,t):
 x,y=map(lambda c:z(i,c),moves[i][j][-2:])
 return ((1-t)*x[0]+t*y[0],(1-t)*x[1]+t*y[1])
def bsum(a,b,t):
 x=endpoint(I,a,t);y=endpoint(J,b,t)
 P=[u*v for u in y for v in ratio_bounds];return x[0]+min(P),x[1]+max(P)
outer=[]
skips=0
for u,v,spine in pairs:
 x,y=moves[I][u],moves[J][v]
 if x[0]<0 or y[0]<0 or spine and (not x[1] or not y[1]):continue
 p=mapped(x,y)
 if not p:continue
 a,b=p;child=x[0]*n+y[0]
 def allowed(j):
  return all(available[(child*(hi-lo+1)+z)*T+j]for z in range(a,b+1))
 first=0
 while first<T:
  if not allowed(first):first+=1;continue
  last=first+1
  while last<T and bands[last-1][1]==bands[last][0]and allowed(last):last+=1
  c=bsum(u,v,bands[first][0])[0];d=bsum(u,v,bands[last-1][1])[1]
  assert c<=d
  outer.append((c,d));first=last
p=bsum(0,0,bands[t][0])[1];q=bsum(0,0,bands[t][1])[0]
assert p<q
outer.sort(); cover=[];cur=p;gaps=[]
for a,b in outer:
 if b<=cur:continue
 if a>cur:gaps.append((cur,min(a,q)))
 cur=b
 if cur>=q:break
if cur<q:gaps.append((cur,q))
wide=max(gaps,key=lambda z:z[1]-z[0])if gaps else None
actual=None
if physical and wide:
 def cf(w,t):
  for c in reversed(w):t=1/(int(c)+t)
  return t
 al=tail[I][anchor[I]];ar=tail[J][anchor[J]]
 L=sorted(cf(physical[0],a)for a in al);R=sorted(cf(physical[1],a)for a in ar)
 zb,zr=3+L[0]+R[0],3+L[1]+R[1]
 c,d=mat(physical[0]);sc=sorted(1/(d+c*a)**2 for a in al)
 a,b=wide
 actual=(zr+max(x*a for x in sc),zb+min(x*b for x in sc))
 if actual[0]>=actual[1]:actual=None
print(json.dumps(dict(geometry=g,bin=k,atom=t,vertices=len(outer),holes=len(gaps),
 physical=physical,remapped=bool(physical and len(sys.argv)>7),widest=None if not wide else list(map(str,wide)),widest_float=None if not wide else list(map(float,wide)),
 physical_hole=None if not actual else list(map(str,actual)),physical_hole_float=None if not actual else list(map(float,actual)),
 parent=list(map(str,(p,q)))),indent=2))
