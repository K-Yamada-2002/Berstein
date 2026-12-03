"""Exact multiaffine coefficient envelopes for real W13 chart parameters.
This is a finite-depth feasibility filter, not a closed spectral certificate.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from functools import cache
from math import lcm
import random,json,sys
D=1<<48
J=(F(1,4),F(4,5))
def hull(q):
 q=list(q);return min(q),max(q)
def rd(stem):
 p=iter(Path(stem+'.dat').read_text().split())
 assert next(p)=='FREIMAN_DYADIC_GRAPH_V1'
 num=lambda:int(next(p));iv=lambda:(F(num(),D),F(num(),D))
 N,E,L,H,T,P,_=[num()for _ in range(7)]
 band=[iv()for _ in range(T)]
 for _ in range(3*P):num()
 grid=[iv()for _ in range(H-L+2)]
 side=[]
 for s in range(N):
  iv();par=num();r=iv();old_anchor,d=num(),num();tails=[iv()for _ in range(d)]
  src=num();assert src==s
  z=[num()for _ in range(10)];a,b=z[-2:];assert a==old_anchor
  side.append((par,r,tails[a],tails[b]))
  for _ in range(E-1):
   if num()<0:continue
   for _ in range(10):num()
 assert next(p,None) is None
 return side,grid,band,L,json.loads(Path(stem+'.json').read_text())
def func(r,x):return x/(1+r*x)
def Z(par,r,x,a):return (-1 if par else 1)*(x-a)*(1+r*a)/(1+r*x)
def form(r,l,a,b,L,R,E):
 # F = L(x-a)(1+l*y)+R(y-b)(1+r*x)-E(1+r*x)(1+l*y)
 return (L*l+R*r-E*r*l,L-R*b*r-E*r,R-L*a*l-E*l,-L*a-R*b-E)
def pol(u,v):
 a,b,c,d=u; x,y,z,w=v
 return a*w+d*x-b*z-c*y
def norm(v):
 r=lcm(*(q.denominator for q in v));return tuple(int(q*r)for q in v)
def at(v,x,y):
 a,b,c,d=v;return a*x*y+b*x+c*y+d
def mv(v,q,k):
 a,b,c,d=v
 return (c,d,a+q*c,b+q*d) if k==0 else (b,a+q*b,d,c+q*d)
def go(v,a,b):
 for j,w in enumerate((a,b)):
  for q in w:v=mv(v,int(q),j)
 return v
def independent_test():
 rng=random.Random(22)
 for _ in range(800):
  r,l,a,b,x,y,rho,t=[F(rng.randrange(2,80),100)for i in range(8)]
  p,q=rng.randrange(2),rng.randrange(2)
  E=t*(Z(p,r,rho,a)+Z(q,l,t,b));Lc=(-1 if p else 1)*(1+r*a);Rc=rho*(-1 if q else 1)*(1+l*b)
  v=form(r,l,a,b,Lc,Rc,E)
  assert at(v,x,y)==(Z(p,r,x,a)+rho*Z(q,l,y,b)-E)*(1+r*x)*(1+l*y)
  assert pol(v,v)/2==-rho*(-1 if (p+q)%2 else 1)*(1+r*a)**2*(1+l*b)**2
  d=rng.randrange(1,4)
  assert at(mv(v,d,0),x,y)==(d+x)*at(v,1/(d+x),y)
  assert at(mv(v,d,1),x,y)==(d+y)*at(v,x,1/(d+y))
 return 3200
def first(S0,S1,ratio,t):
 par,r,A,X=S0;pr,l,B,Y=S1
 W=hull(Z(par,a,x,b)for a,x,b in product(r,X,A))
 V=hull(Z(pr,a,x,b)for a,x,b in product(l,Y,B))
 assert min(W)>0 and min(V)>0
 L=hull((-1 if par else 1)*(1+y*a)for y,a in product(r,A))
 R=hull((-1 if pr else 1)*u*(1+y*b)for u,y,b in product(ratio,l,B))
 E=hull(k*(u+m*v)for k,u,m,v in product(t,W,ratio,V))
 q=list(dict.fromkeys(norm(form(*x))for x in product(r,l,A,B,L,R,E)))
 sign=1 if (par+pr)%2 else -1
 polar=all(sign*pol(a,b)>0 for a,b in product(q,repeat=2))
 return q,polar
def ctxs(meta):
 P,E=meta['forbidden'],meta['additional_bans']
 contexts=[sorted({w[:j]for w in B for j in range(len(w))}|{''},key=len,reverse=True)for B in (P,E)]
 def clip(w,j):return next(s for s in contexts[j]if w.endswith(s))
 @cache
 def legal(x,y,w):
  if any(r in x+w for r in P) or any(r in y+w for r in E):return None
  return clip(x+w,0),clip(y+w,1)
 @cache
 def actual_outer(s):
  p=[]
  for a in (0,1):
   w='';z=s
   for i in range(56):
    for d in ('321' if (i%2)^a==0 else '123'):
     v=legal(*z,d)
     if v is not None:break
    else:raise AssertionError(z)
    w+=d;z=v
   X=J
   for d in reversed(w):X=1/(int(d)+X[1]),1/(int(d)+X[0])
   p.append(X)
  return p[0][0],p[1][1]
 return legal,actual_outer
def corner_boxes(side,lo,hi,level):
 if not level:yield side;return
 s=side[lo];r=side[hi]
 for i in range(2):
  p=list(side);p[lo]=(s+r)/2 if i else s;p[hi]=r if i else (s+r)/2
  yield from corner_boxes(p,lo,hi,level-1)
def diagnose(stem,rows):
 S,G,T,K,meta=rd(stem);n=len(S);legal,outer=ctxs(meta)
 opts=['0']+[w for k in (1,2)for w in map(''.join,product('123',repeat=k))]
 def context(i):return (meta['geometry'][i][0],meta['copied_base_states'][i][1])
 def coverage(R,banned0,banned1,original_left,original_right):
  normed=[]
  for q0,q1 in product(opts,repeat=2):
   q0=q0.strip('0');q1=q1.strip('0')
   if not(q0 and q1):continue
   c=legal(*banned0,q0);d=legal(*banned1,q1)
   if c is None or d is None:continue
   A,B=outer(c),outer(d)
   z=[go(v,q0,q1)for v in R]
   i=(original_left+len(q0))%2;j=(original_right+len(q1))%2
   # Coefficients preserve sign under positive-denominator substitution.
   if all(at(v,A[i],B[j])<=0<=at(v,A[1-i],B[1-j])for v in z):
    normed.append((q0,q1))
  return normed
 for g,k,t in rows:
  x,y=divmod(g,n); a,b=S[x],S[y];rr=(G[k-K][0],G[k-K+1][1]);tt=T[t]
  R,sep=first(a,b,rr,tt)
  W=coverage(R,context(x),context(y),a[0],b[0])
  pieces=[]
  for i in range(4):
   zz=(tt[0]+(tt[1]-tt[0])*F(i,4),tt[0]+(tt[1]-tt[0])*F(i+1,4))
   Q,z=first(a,b,rr,zz)
   pieces.append({'index':i,'determinant_polar':z,'choices':coverage(Q,context(x),context(y),a[0],b[0])})
  print(json.dumps({'geometry':g,'bin':k,'atom':t,'rays':len(R),'determinant_polar':sep,
      'whole_atom_child_feasibility':W,'quarter_cases':pieces,'no_successor_closure':True}),flush=True)
if __name__=='__main__':
 print(json.dumps({'independent_rational_identities':independent_test()}))
 diagnose(sys.argv[1],[(116,-5,2),(40,37,8),(2882,-21,15),(2139,-16,26),(2297,-111,17)])
