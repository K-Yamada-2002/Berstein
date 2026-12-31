"""Exact noncentral-cap comparison for every subset of the eight state
contexts of the first H2 core, with the second H2 core fixed. Guard-only:
no recursively covered central values are inferred."""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
from math import isqrt
import json,time
N=34;chart=Path('../rescache/state/chart').read_text().splitlines();A=[tuple(map(int,l.split()[:3]))for l in chart[1:35]]
S=[8,11,13,22,27,30,31,33];T=[7,18,19,20]
assert S==[i for i,r in enumerate(A)if r[1]==17] and T==[i for i,r in enumerate(A)if r[0]==21]
D=10**80;t=isqrt(10*D*D);qlo=F(t,D);qhi=F(t+1,D);t2=isqrt(165*D*D);Elo=F(87886987,19977326)-qhi/547324-F(t2+1,D)/146;Ehi=F(87886987,19977326)-qlo/547324-F(t2,D)/146
Hlo=F(16867,3834)-F(107,3834)*qhi;Hhi=F(16867,3834)-F(107,3834)*qlo

def guard(mask):
 trig=defaultdict(set)
 for i in T:trig[i].add('121311231')
 for k,i in enumerate(S):
  if mask>>k&1:trig[i].add('211312112')
 G=[(1,()),(32,())];idx={x:i for i,x in enumerate(G)};E=[]
 for i,w in G:
  for d,j in enumerate(A[i],1):
   if j<0:continue
   v=tuple(sorted({s[1:]for s in set(w)|trig[i]if s[0]==str(d)}))
   if ''in v:continue
   x=(j,v)
   if x not in idx:idx[x]=len(G);G.append(x)
   E.append((idx[i,w],d,idx[x]))
 live=set(range(len(G)))
 while True:
  z={i for i,d,j in E if j in live}
  if z==live:break
  live=z
 assert {0,1}<=live;E=[(i,d,j)for i,d,j in E if i in live and j in live]
 O=defaultdict(list)
 for i,d,j in E:O[i].append((d,j));O[~j].append((d,~i))
 z=len(G)
 for i,w,j in [(0,'11111131231',1),(1,'13213111111',0)]:
  k=~i
  for a,d in enumerate(w):
   e=j if a+1==len(w) else z;O[k].append((int(d),e));k=e;z+=1
 def greedy(i,small=False):
  live=frozenset([i]);seen={};ds=[]
  while (live,len(ds)%2)not in seen:
   seen[live,len(ds)%2]=len(ds);v=defaultdict(set)
   for q in live:
    for d,j in O[q]:v[d].add(j)
   d=(max if (len(ds)%2==0)==small else min)(v);ds.append(d);live=frozenset(v[d])
  n=seen[live,len(ds)%2];return ds[:n],ds[n:]
 def bound(path):
  pre,period=path;w=(pre+period*100)[:100];l,h=F(0),F(1)
  for d in reversed(w):l,h=1/(d+h),1/(d+l)
  return l,h
 # Check all 3 edge maxima, using exact alternating-tail enclosure.
 vals=[]
 for i,d,j in E:
  if d==3:
   p,q=greedy(~i),greedy(j);a,b=bound(p);c,e=bound(q);vals.append((3+a+c,3+b+e,i,j,p,q))
 x,y=greedy(0,True),greedy(1,True);a,b=bound(([2,1,3,1,1,1,1,1,1]+x[0],x[1]));c,e=bound(([1]+y[0],y[1]));assert 3+b+e<max(v[0]for v in vals)
 lo=max(v[0]for v in vals);hi=max(v[1]for v in vals);best=[v for v in vals if v[1]>=lo]
 return lo,hi,len(G),len(E),best

def cmp(lo,hi,a,b):return -1 if hi<a else 1 if lo>b else 0
R=[];start=time.monotonic()
for mask in range(256):
 lo,hi,n,e,best=guard(mask);R.append(dict(mask=mask,sources=[i for k,i in enumerate(S)if mask>>k&1],lo=str(lo),hi=str(hi),states=n,edges=e,H2=cmp(lo,hi,Hlo,Hhi),E11=cmp(lo,hi,Elo,Ehi),best=[{'edge':[i,j],'left':p,'right':q}for _,_,i,j,p,q in best]))
print(json.dumps({'cases':len(R),'source_states':S,'results':R,'wall':time.monotonic()-start},indent=2))
