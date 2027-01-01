#!/usr/bin/env python3
"""Exact graph of rational center equalities, independent implementation.
Upper bound: every true center witness lies in the graph using only
necessary language bans on each arm. Lower bound: fixed stem pair in a
strictly guarded language can use the same graph with legal continuations.
"""
from fractions import Fraction as F
from collections import deque
from functools import lru_cache
from pathlib import Path
import sys,json,time,math
DIG='123';J=(F(5,19),F(19,24));SCALE=10**9
@lru_cache(maxsize=None)
def hull(w):
 a,b=J
 for d in w[::-1]:a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b

def step(t,d,left):
 a,b,c,e=t;i=int(d)
 m=(b,a+i*b,e,c+i*e) if left else (c-i*a,e-i*b,a,b)
 if next(x for x in m if x)<0:m=tuple(-x for x in m)
 return m

@lru_cache(maxsize=None)
def hit(t):
 a,b,c,d=t;v=[]
 for x,u in ((5,19),(19,24)):
  for y,w in ((5,19),(19,24)):
   v.append((c*x+d*u)*y-(a*x+b*u)*w)
 return min(v)<=0<=max(v)

class DFA:
 def __init__(self,bans):
  self.bans=set(bans)
  self.p=['']+sorted({b[:i]for b in bans for i in range(1,len(b))})
  self.idx={p:i for i,p in enumerate(self.p)}
  self.nxt=[]
  for p in self.p:
   row=[]
   for d in DIG:
    s=p+d
    if any(s[i:]in self.bans for i in range(len(s))):row.append(-1)
    else:row.append(next(self.idx[s[i:]]for i in range(len(s)+1)if s[i:]in self.idx))
   self.nxt.append(row)
 def context(self,w):
  return next(self.idx[w[i:]]for i in range(len(w)+1)if w[i:]in self.idx)

def graph(q,bans,arms,maxstates):
 D=DFA(bans);n=q.denominator
 t=(n,3*n-q.numerator,0,-n)
 for flag,w in zip((True,False),arms):
  assert all(b not in w for b in bans)
  for d in w:t=step(t,d,flag)
 assert hit(t)
 start=(t,D.context(arms[0]),D.context(arms[1]))
 todo=[start];ids={start:0};edges=[]
 tic=time.monotonic()
 for i,(t,l,r) in enumerate(todo):
  a,b,c,e=t;assert abs(a*e-b*c)==n*n
  left=abs(c+2*e)<2*n
  s=l if left else r;row=[]
  for digit in DIG:
   k=D.nxt[s][int(digit)-1]
   if k<0:continue
   u=step(t,digit,left)
   if not hit(u):continue
   w=(u,k,r)if left else(u,l,k)
   if w not in ids:
    ids[w]=len(todo);todo.append(w)
   row.append((ids[w],left,digit))
  edges.append(row)
  if len(todo)>maxstates:raise RuntimeError("graph budget reached, no proof")
  if i%50000==0:print("base states",i,len(todo),'sec',round(time.monotonic()-tic,2),file=sys.stderr,flush=True)
 # exact prune all states that cannot reach a cycle
 pred=[[] for t in todo];deg=[len(r)for r in edges];queue=deque(i for i,v in enumerate(deg)if not v)
 for i,row in enumerate(edges):
  for j,_,_ in row:pred[j].append(i)
 alive=[True]*len(todo)
 while queue:
  j=queue.popleft();alive[j]=False
  for i in pred[j]:
   deg[i]-=1
   if not deg[i]:queue.append(i)
 assert alive[0]
 edges=[[z for z in row if alive[z[0]]]for row in edges]
 print("base done",len(todo),sum(alive),"live",len({s[0]for s,a in zip(todo,alive)if a}),"forms",round(time.monotonic()-tic,2),file=sys.stderr,flush=True)
 Knum=max([n]+[max(abs(t[0])+abs(t[2]),abs(t[2])+abs(t[3]))for (t,_,_),ok in zip(todo,alive)if ok])
 return edges,dict(reached=len(todo),live=sum(alive),forms=len({s[0]for s,a in zip(todo,alive)if a}),gradient_K=str(F(Knum,n)))

@lru_cache(maxsize=None)
def weight(history,d,s,upper):
 h=hull(history[::-1]);q=1/(int(d)+(h[0]if upper else h[1]))
 p,n=s.numerator,s.denominator
 u=q**p;target=SCALE**n*u.numerator
 a,b=0,SCALE
 while b-a>1:
  k=(a+b)//2
  if k**n*u.denominator<=target:a=k
  else:b=k
 assert a**n*u.denominator<=target<=b**n*u.denominator
 return b if upper else a

def history_graph(base,m,maxstates):
 start=(0,'','')
 todo=[start];ids={start:0};edges=[]
 tic=time.monotonic()
 for i,(k,l,r)in enumerate(todo):
  row=[]
  for j,left,d in base[k]:
   h=l if left else r;z=(h+d)[-m:] if m else ''
   w=(j,z,r)if left else(j,l,z)
   if w not in ids:ids[w]=len(todo);todo.append(w)
   row.append((ids[w],h,d))
  edges.append(row)
  if len(todo)>maxstates:raise RuntimeError("history budget reached, no proof")
  if i%50000==0:print("hist states",i,len(todo),'sec',round(time.monotonic()-tic,2),file=sys.stderr,flush=True)
 print("hist done",len(todo),round(time.monotonic()-tic,2),file=sys.stderr,flush=True)
 return edges

def pressure(hist,s,upper,iterations):
 tic=time.monotonic()
 g=[[(j,weight(h,d,s,upper))for j,h,d in row]for row in hist]
 # Power method on averaged positive vector, storing integer exact outputs.
 v=[10**18]*len(hist)
 for k in range(iterations):
  w=[sum(c*v[j]for j,c in row)for row in g]
  if upper:
   gaps=[SCALE*a-b for a,b in zip(v,w)]
  else:gaps=[b-SCALE*a for a,b in zip(v,w)]
  if min(gaps)>0:
   assert min(v)>0
   print('strict',s,'upper',upper,'steps',k,'sec',round(time.monotonic()-tic,2),file=sys.stderr,flush=True)
   return dict(power=str(s),upper=upper,vertices=len(v),steps=k,min_slack=str(min(gaps)),min_entry=str(min(v)),max_entry=str(max(v)))
  v=[(a+b//SCALE)//2 for a,b in zip(v,w)]
  if min(v)<=0:break
  if k%50==0:print('pressure',s,k,'ratio min/max',min(F(b,SCALE*a)for a,b in zip(v,w)if a),max(F(b,SCALE*a)for a,b in zip(v,w)if a),'sec',round(time.monotonic()-tic,2),file=sys.stderr,flush=True)
 return dict(power=str(s),upper=upper,vertices=len(v),steps=iterations,status="no strict arithmetic certificate")

def run(q,bans,arms,m,exps,upper,limit):
 base,st=graph(q,bans,arms,limit)
 hist=history_graph(base,m,limit)
 p=[]
 for s in exps:
  p.append(pressure(hist,F(s),upper,500))
 return dict(q=str(q),bans=sorted(bans),arms=list(arms),history=m,base=st,pressure=p)
if __name__=='__main__':
 q=F(sys.argv[1]);bans=Path(sys.argv[2]).read_text().split();arms=tuple(sys.argv[3:5])
 m=int(sys.argv[5]);upper=bool(int(sys.argv[6]));limit=int(sys.argv[7]);exps=sys.argv[8:]
 print(json.dumps(run(q,bans,arms,m,exps,upper,limit),indent=2))
