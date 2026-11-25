"""Exact perturbation guard for the necessary near-4.1 centered chart."""
import json
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd
import importlib.util
spec=importlib.util.spec_from_file_location("vf","verify-fiber.py")
vf=importlib.util.module_from_spec(spec);spec.loader.exec_module(vf)
D=vf.D
J=vf.J
q=F(41,10)

def exact_chart(R):
 P=sorted({w[:i] for w in R for i in range(len(w))},key=lambda w:(-len(w),w))
 def legal(w):return all(b not in w for b in R)
 @lru_cache(None)
 def ctx(w):return next(s for s in P if w.endswith(s))
 E={s:{d:ctx(s+d) for d in D if legal(s+d)} for s in P}
 while True:
  N={s:{d:t for d,t in x.items() if t in E and E[t]} for s,x in E.items() if x}
  if N==E:break
  E=N
 @lru_cache(None)
 def greedy(s,lower):
  w=''
  for i in range(48):
   d=(max if lower==(i%2==0) else min)(E[s])
   w+=d;s=E[s][d]
  return vf.edge_extreme(w,lower)
 def rect(v):
  s,t,m=v
  return (greedy(s,True),greedy(s,False)),(greedy(t,True),greedy(t,False))
 def residual(v):
  a,b,c,d=v[2]
  vv=[c*x*y+d*y-a*x-b for x,y in product(*rect(v))]
  return min(vv),max(vv)
 def gap(v):
  a,b=residual(v)
  return max(a,-b,F(0))
 def split(v):
  # Fraction cutoff of feasible x projected from the rectangle. The
  # bounded matrices in this graph always give a connected projection.
  X,Y=rect(v);a,b,c,d=v[2]
  assert not gap(v)
  cuts=set(X)
  if c and X[0]<-F(d,c)<X[1]:cuts.add(-F(d,c))
  for y in Y:
   if a-c*y:
    x=(d*y-b)/(a-c*y)
    if X[0]<x<X[1]:cuts.add(x)
  C=sorted(cuts)
  def ok(x):return c*x+d!=0 and Y[0]<=vf.app(v[2],x)<=Y[1]
  K=sorted([(x,x) for x in C if ok(x)]+[(x,y) for x,y in zip(C,C[1:]) if ok((x+y)/2)])
  assert K
  hi=K[0][1]
  for x,h in K[1:]:
   assert x<=hi;hi=max(h,hi)
  x=(K[0][0]+hi)/2
  return abs(a*d-b*c)>=(c*x+d)**2
 V=[('', '', vf.T)];idx={V[0]:0};A=[];bad=[]
 for v in V:
  s,t,m=v;left=split(v)
  A.append([]);bad.append([])
  for d,p in E[s if left else t].items():
   Z=vf.mul(m,vf.dig(d)) if left else vf.mul(vf.inv(vf.dig(d)),m)
   assert gcd(*Z)==1
   child=(p,t,vf.canonical(Z)) if left else (s,p,vf.canonical(Z))
   bound=F(d)+rect(child)[0 if left else 1][1]
   h=gap(child)
   if h:
    bad[-1].append((d,bound,h));continue
   if child not in idx:idx[child]=len(V);V.append(child)
   A[-1].append((idx[child],d,left,bound))
 assert len(V)==1210
 L=set(range(len(A)))
 dead=0
 while True:
  W={i for i in L if any(j in L for j,*_ in A[i])}
  if L==W:break
  L=W;dead+=1
 assert len(L)==936 and 0 in L
 X=[[x for x in row if x[0] in L] for row in A]
 return A,bad,L,dead,X

def cap_min(R):
 return min(max(3+vf.edge_extreme(w[:i][::-1],True)+vf.edge_extreme(w[i+1:],True)-q
      for i,d in enumerate(w) if d=='3') for w in R)
def collars(X):
 # Once both arms have 14 digits, either the chart prefix is accepted
 # or a detected off-center lower bound is strictly > q.
 todo=[(0,'','')];ny=nn=0;bad_margin=F(1);good=[]
 while todo:
  i,L,R=todo.pop()
  if min(len(L),len(R))>=14:
   w=L[:14][::-1]+'3'+R[:14]
   lo=F(0);hi=F(0)
   for k in range(7,22):
    if k==14 or w[k]!='3':continue
    a=w[k-7:k][::-1];b=w[k+1:k+8]
    lo=max(lo,3+vf.edge_extreme(a,True)+vf.edge_extreme(b,True))
    hi=max(hi,3+vf.edge_extreme(a,False)+vf.edge_extreme(b,False))
   if lo>q:
    nn+=1;bad_margin=min(bad_margin,lo-q)
   else:
    assert hi<F(4099131,10**6);ny+=1;good.append((L,R))
  else:
   for j,d,left,_ in X[i]:
    todo.append((j,L+d if left else L,R if left else R+d))
 assert (ny,nn)==(202,4)
 for k in [8,10,12]:
  Z={(a[:k],b[:k]) for a,b in good}
  seen=set();T=[(0,'','')]
  while T:
   j,a,b=T.pop()
   if min(len(a),len(b))>=k:seen.add((a[:k],b[:k]));continue
   T.extend((i,a+d if l else a,b if l else b+d) for i,d,l,_ in X[j])
  print('small collar',k,len(seen),len(seen-Z),sorted(seen-Z))
  if k==12:
   m=F(1)
   for a,b in seen-Z:
    w=a[::-1]+'3'+b
    lower=max(3+vf.edge_extreme(w[c-7:c][::-1] if c>=7 else w[:c][::-1],True)+vf.edge_extreme(w[c+1:c+8],True)
        for c in range(len(w)) if w[c]=='3' and c!=k)
    assert lower>q+F('0.0007')
    m=min(m,lower-q)
   assert len(seen-Z)==2
   print('short collar rejection margin',str(m))
 return bad_margin

def guard(A,bad,X,margin,dead,cap=110):
 # We propagate simple rational upper bounds on amplification along
 # paths. Round them *up* at each step to a common denominator to
 # avoid unnecessary growth of the greedy-endpoint denominators.
 scale=10**9
 g={0:10*scale} # root residual = 10 |t-4.1|
 L={0:0};R={0:0}
 lower=margin
 log=[]
 steps={}
 for n in range(cap+1):
  if n>=dead:log.append((n-dead,lower))
  steps[n]=min(L.values()),min(R.values())
  U={};V={};H={}
  for i,M in g.items():
   for d,b,h in bad[i]:
    v=h*scale/(M*b)
    lower=min(lower,v)
   for j,d,left,b in A[i]:
    Mnew=-(-M*b.numerator//b.denominator)
    U[j]=max(U.get(j,0),Mnew)
   assert M>0
  for i,nl in L.items():
   nr=R[i]
   for j,d,left,b in X[i]:
    V[j]=min(V.get(j,cap+1),nl+int(left))
    H[j]=min(H.get(j,cap+1),nr+int(not left))
  g=U;L=V;R=H
 return log,steps

def optimal_guard(A,B,L,nd):
 # A maximal safe stopping prefix must be live and have nd emitted
 # digits on each arm. Dead exact states cannot re-enter L.
 @lru_cache(None)
 def f(i,nl,nr):
  if nl>=nd and nr>=nd and i in L:return None,0
  admissible=[h/b for _,b,h in B[i]]
  height=1 if B[i] else 0
  for j,d,left,b in A[i]:
   h,n=f(j,min(nd,nl+int(left)),min(nd,nr+int(not left)))
   if h is not None:admissible.append(h/b)
   height=max(height,n+1)
  return (min(admissible) if admissible else None),height
 v,n=f(0,0,0)
 assert v>0
 return v/10,n,f.cache_info().currsize

def main():
 R=json.load(open('necessary-complete.json'))
 margin=cap_min(R)
 A,B,L,dead,X=exact_chart(R)
 col=collars(X)
 z,n=guard(A,B,X,min(col,margin),dead)
 print('live and dead height',len(L),dead,'margin',str(margin),'collar',str(col),'excluded moves',sum(map(len,B)))
 target=[8,10,12,14,16,18,20,24,28,32,36,40]
 proven=[12,12,15,16,19,22,22,26,29,34,37,40]
 for d,e0 in zip(target,proven):
  k,g=next((k,g) for k,g in z if min(n[k])>=d)
  # Floor to a simple integer power of 10, with a strict threshold.
  exp=0
  while F(1,10**exp)>=g:exp+=1
  h,steps,count=optimal_guard(A,B,L,d)
  h=min(h,margin,col)
  assert h>=g
  e=0
  while F(1,10**e)>=h:e+=1
  assert h>F(1,10**e0)
  print(d,k,k+dead,exp,f'{float(g):.6g}',steps,e,f'{float(h):.6g}',count)
if __name__=='__main__':main()
