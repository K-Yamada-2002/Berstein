"""Exact one-sided forbidden-language bounds for separately selected physical roots."""
from fractions import Fraction as F
from functools import cache
import json,sys
from pathlib import Path
base=Path(sys.argv[1]);maxpts=int(sys.argv[2])
D=json.load(open(base/'candidate.json'));B=set(D['forbidden']+D['additional_bans'])
A='123'
def legal(w):return not any(z in w for z in B)
P=sorted({w[:i]for w in B for i in range(len(w)) if legal(w[:i])},key=lambda s:(-len(s),s))
@cache
def state(w):return next(q for q in P if w.endswith(q))
G={s:{d:state(s+d)for d in A if legal(s+d)}for s in P}
while True:
 T={s for s,v in G.items() if v}
 if len(T)==len(G):break
 G={s:{d:u for d,u in G[s].items()if u in T} for s in T}
def f(w,x):
 for d in reversed(w):x=1/(int(d)+x)
 return x
@cache
def ext(s,hi):
 u=''
 for k in range(60):
  d=(min if hi^(k%2==1)else max)(G[s]);u+=d;s=G[s][d]
 return sorted((f(u,F(0)),f(u,F(1))))
@cache
def box(w):
 s=state(w);a=ext(s,bool(len(w)%2));b=ext(s,not bool(len(w)%2))
 return min(f(w,x)for x in a),max(f(w,x)for x in b)
def one(xy,t):
 Q=[tuple(xy)];n=0;u=None;v=None;cap=0
 while Q and n<3000:
  x,y=Q.pop();n+=1
  a,b=box(x);c,d=box(y);l,h=3+a+c,3+b+d
  if h<t:u=h if u is None else max(h,u);continue
  if l>t:v=l if v is None else min(l,v);continue
  if len(x)==len(y)==32:cap+=1;continue
  if len(y)==32 or len(x)<32 and b-a>=d-c:Q.extend((x+j,y)for j in G[state(x)])
  else:Q.extend((x,y+j)for j in G[state(y)])
 done=not Q and not cap
 return [n,len(Q)+cap,([str(u)if u is not None else None,str(v)if v is not None else None]if done else None)]
R=json.load(open(base/'small.json.alts'));l,h=map(F,(R[0]['guard_floor'],R[0]['upper']))
for i in range(1,maxpts):
 t=l+(h-l)*F(i,maxpts);X=[]
 for q in R:
  x=q['chain'][0][2:4];X.append(one(x,t))
 left=[F(x[2][0])for x in X if x[2] and x[2][0] is not None]
 right=[F(x[2][1])for x in X if x[2] and x[2][1] is not None]
 print(json.dumps(dict(i=i,point=str(t),excluded=sum(z[2] is not None for z in X),trials=len(R),all_excluded=all(z[2] is not None for z in X),
   joint_gap=([str(max(left))if left else None,str(min(right))if right else None]if all(z[2]is not None for z in X) else None),records=X)),flush=True)
