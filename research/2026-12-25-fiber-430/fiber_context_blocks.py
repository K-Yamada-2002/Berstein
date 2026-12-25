#!/usr/bin/env python3
"""Independent exact bilinear graph and whole-block pressure check.
Bilinear forms rather than T Möbius matrices; alternate deterministic
arm policy (test the slope at 5/7, not 1/2). Entire k-step blocks
bound the two changing denominator ratios, without history states.
"""
from fractions import Fraction as F
from functools import lru_cache
from collections import deque
from pathlib import Path
import sys,json,time
J=(F(5,19),F(19,24));S=10**9
D='123'

def mul(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)

@lru_cache(maxsize=None)
def mat(w):
 if not w:return(1,0,0,1)
 return mul(mat(w[:-1]),(0,1,1,int(w[-1])))

def update(H,d,left):
 M=(0,1,1,int(d))
 K=mul(M,H)if left else mul(H,M)
 if next(x for x in K if x)<0:K=tuple(-x for x in K)
 return K

@lru_cache(maxsize=None)
def zero(H):
 a,b,c,d=H
 v=[a*x*y+b*x*v+c*u*y+d*u*v for x,u in ((5,19),(19,24))for y,v in ((5,19),(19,24))]
 return min(v)<=0<=max(v)

def build(q,bans,arms,limit):
 n=q.denominator;H=(0,n,n,3*n-q.numerator)
 for side,w in zip((1,0),arms):
  assert all(b not in w for b in bans)
  for d in w:H=update(H,d,side)
 assert zero(H)
 prefixes={b[:i]for b in bans for i in range(len(b))};prefixes.add('')
 def context(w):return next(w[i:]for i in range(len(w)+1)if w[i:] in prefixes)
 @lru_cache(maxsize=None)
 def transition(s,d):
  w=s+d
  if any(w.endswith(b)for b in bans):return None
  return context(w)
 start=(H,context(arms[0]),context(arms[1]))
 todo=[start];idx={start:0};edges=[]
 for H,l,r in todo:
  assert abs(H[0]*H[3]-H[1]*H[2])==n*n
  left=abs(5*H[0]+7*H[2])<7*n
  row=[]
  for d in D:
   p=transition(l if left else r,d)
   if p is None:continue
   K=update(H,d,left)
   if not zero(K):continue
   w=(K,p,r)if left else(K,l,p)
   if w not in idx:idx[w]=len(todo);todo.append(w)
   row.append((idx[w],left,d))
  edges.append(row)
  if len(todo)>limit:raise RuntimeError("budget, no certificate")
 print("reached",len(todo),file=sys.stderr,flush=True)
 # SCC alive via recursive sink queue, with independent implementation
 dead={i for i,r in enumerate(edges)if not r}
 while True:
  nxt=dead|{i for i,r in enumerate(edges)if all(j in dead for j,_,_ in r)}
  if nxt==dead:break
  dead=nxt
 live=set(range(len(todo)))-dead
 assert 0 in live
 out=[[z for z in row if z[0] in live]for row in edges]
 print("live",len(live),"forms",len({todo[i][0]for i in live}),file=sys.stderr,flush=True)
 return out,todo,dict(reached=len(todo),live=len(live),forms=len({todo[i][0]for i in live}))

@lru_cache(maxsize=None)
def ratio(w):
 a,b=J
 for d in w: a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b

@lru_cache(maxsize=None)
def cost(u,v,s,upper,lctx,rctx):
 a,b,c,d=mat(u);e,f,g,h=mat(v)
 rl=ratio(lctx)[0 if upper else 1];rr=ratio(rctx)[0 if upper else 1]
 den=(b*rl+d)*(f*rr+h)
 # den is exact product of the block's denominator ratio multipliers
 x=(1/den)**s.numerator;n=s.denominator;z=x.numerator*S**n
 a,b=0,S+1
 while b-a>1:
  c=(a+b)//2
  if c**n*x.denominator<=z:a=c
  else:b=c
 assert a**n*x.denominator<=z<=b**n*x.denominator
 return b if upper else a

def blocks(base,contexts,k,s,upper,limit):
 # keep only k-step reachable vertices from root
 todo=[0];idx={0:0};edges=[];paths=0
 for i in todo:
  _,lctx,rctx=contexts[i]
  arr=[(i,'','')]
  for _ in range(k):
   nxt=[]
   for j,u,v in arr:
    for z,left,d in base[j]:
     nxt.append((z,u+d,v)if left else(z,u,v+d))
   arr=nxt
  row={}
  for j,u,v in arr:
   if j not in idx:idx[j]=len(todo);todo.append(j)
   p=idx[j];row[p]=row.get(p,0)+cost(u,v,s,upper,lctx,rctx)
  assert row
  edges.append(sorted(row.items()));paths+=len(arr)
  if paths>limit:raise RuntimeError("block path budget")
 print("block graph",k,s,len(todo),paths,"distinct costs",cost.cache_info().currsize,file=sys.stderr,flush=True)
 return edges,paths

def certify(edges,s,upper):
 v=[10**18]*len(edges);tic=time.monotonic()
 for n in range(1000):
  w=[sum(c*v[j]for j,c in row)for row in edges]
  z=[b-S*a if not upper else S*a-b for a,b in zip(v,w)]
  if min(z)>0:
   assert min(v)>0
   return dict(steps=n,min_gap=str(min(z)),min_entry=str(min(v)),max_entry=str(max(v)))
  # damp power iteration; final strict inequalities alone are proof
  v=[(S*a+b)//(2*S)for a,b in zip(v,w)]
  if min(v)<=0:break
  if n%100==0:print("block iterate",n,"sec",round(time.monotonic()-tic,2),file=sys.stderr,flush=True)
 return dict(status="not certified")
def run(q,bans,arms,k,upper,limit,powers):
 base,contexts,stats=build(q,bans,arms,limit)
 out=[]
 for s in powers:
  s=F(s);g,np=blocks(base,contexts,k,s,upper,10000000)
  out.append(dict(power=str(s),vertices=len(g),paths=np,**certify(g,s,upper)))
  print(out[-1],file=sys.stderr,flush=True)
 return dict(q=str(q),arms=arms,block=k,upper=upper,bans=sorted(bans),graph=stats,weights=out)
if __name__=='__main__':
 q=F(sys.argv[1]);bans=Path(sys.argv[2]).read_text().split();arms=sys.argv[3:5]
 print(json.dumps(run(q,bans,arms,int(sys.argv[5]),bool(int(sys.argv[6])),int(sys.argv[7]),sys.argv[8:]),indent=2))
