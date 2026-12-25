#!/usr/bin/env python3
"""Compress a full branch graph by a finite feedback vertex return clock."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,itertools,random
I=(1,0,0,1)
def mat(w):
 a,b,c,d=I
 for x in map(int,w):a,b,c,d=b,a+x*b,d,c+x*d
 return a,b,c,d
def val(M,t):
 a,b,c,d=M;return (a*t+b)/(c*t+d)
def tr(M):a,b,c,d=M;return a,c,b,d
def read(path):
 it=iter(Path(path).read_text().splitlines());N,Q=map(int,next(it).split());S=[];E=[]
 for i in range(N):
  name,a,b,l,h,n=next(it).split();a,b,l,h=[F(int(x),Q)for x in(a,b,l,h)]
  row=[]
  for _ in range(int(n)):
   j,w,*m=next(it).split();row.append((int(j),w,tuple(map(int,m))))
  S.append((name,(a,b),(l,h)));E.append(row)
 V={i for i,s in enumerate(S)if s[0].endswith('_all')}
 P={i:[j for j,w,m in E[i]if w=='~']for i in V}
 B={}
 for i in V|{j for v in P.values()for j in v}:
  D={}
  for j,w,m in E[i]:
   if w=='~'or j not in V:continue
   d=w[0]
   if d not in D or len(w)<len(D[d][1]):D[d]=j,w,m
   elif len(w)==len(D[d][1]):assert D[d]==(j,w,m)
  B[i]=list(D.values())
 return Q,S,V,P,B
def cycle(G,V):
 # Independent of any external library. Return one directed cycle, or [].
 done=set();active=[];idx={}
 def dfs(v):
  if v in idx:return active[idx[v]:]
  if v in done:return []
  idx[v]=len(active);active.append(v)
  for t,w,m in G[v]:
   if t in V:
    c=dfs(t)
    if c:return c
  active.pop();idx.pop(v);done.add(v);return []
 for v in sorted(V):
  c=dfs(v)
  if c:return c
 return []
def fvs(B,V,seed=0):
 rng=random.Random(seed)
 H={0}
 while (c:=cycle(B,V-H)):
  # Favor high out/in degree and selfloops across the remaining graph.
  v=max(c,key=lambda v:sum(t in V-H for t,w,m in B[v])+sum(t==v for u in V-H for t,w,m in B[u])+rng.random())
  H.add(v)
 # remove any redundant choice
 for v in sorted(H-{0}):
  if not cycle(B,V-(H-{v})):H.remove(v)
 assert not cycle(B,V-H)
 return H
def first(B,H,i):
 def gen(j,w):
  if j in H:
   yield j,w;return
  for k,v,m in B[j]:yield from gen(k,w+v)
 for j,w,m in B[i]:yield from gen(j,w)
def graph(path,out,seed,maxextra=0,limit=10,return_limit=0):
 Q,S,V,P,B=read(path)
 # Try several greedy orders, rank by fewest hubs then number of returns.
 configs=[]
 for s in range(seed,seed+32):
  H=fvs(B,V,s)
  count=sum(sum(1 for t,w in first(B,H,i))for i in H)
  configs.append((len(H),count,sorted(H)))
 _,_,H=min(configs);H=set(H)
 assert 0 in H and not cycle(B,V-H)
 if return_limit:
  def metric(K):
   L=[len(w)for i in K for _,w in first(B,K,i)]
   return max(L),sum(x>return_limit for x in L),sum(max(0,x-return_limit)for x in L),len(L)
  initial=sorted(H);trace=[]
  while metric(H)[0]>return_limit and len(H)<len(V):
   best=min((metric(H|{i}),i)for i in V-H)
   trace.append((best[1],best[0]));H.add(best[1])
  print('bounded-return hubs',initial,sorted(H),'metric',metric(H),'added',trace)
 F1={i:list(first(B,H,i))for i in H|{j for i in H for j in P[i]}}
 def ret(i):
  out=set(F1[i]);front=list(F1[i])
  for _ in range(maxextra):
   nex=[]
   for j,w in front:
    for k,v in F1[j]:
     t=w+v
     if len(t)>limit:continue
     out.add((k,t));nex.append((k,t))
   front=nex
  return sorted(out)
 keep=sorted(H)+sorted({j for i in H for j in P[i]})
 ix={j:k for k,j in enumerate(keep)};assert keep[0]==0
 R=[]
 for i in keep:
  row=[]
  if i in H:
   for j in P[i]:row.append((ix[j],'~',I))
  for j,w in ret(i):
   m=mat(w)
   row.append((ix[j],w,m))
   for k in P[j]:row.append((ix[k],w,m))
  R.append(sorted(set(row),key=lambda x:(min(val(x[2],t)for t in S[keep[x[0]]][1]),x)))
 # Original hulls remain valid by exact composition of original graph bounds.
 # Recheck, without trusting an inherited assertion.
 for i,U in enumerate(R):
  _,B0,R0=S[keep[i]]
  for j,w,m in U:
   _,B1,R1=S[keep[j]]
   assert all(B0[0]<=val(m,x)<=B0[1]for x in B1)
   assert all(R1[0]<=val(tr(m),x)<=R1[1]for x in R0)
 with open(out,'w')as f:
  print(len(keep),Q,file=f)
  for i,j in enumerate(keep):
   name,B0,R0=S[j]
   print(name,*[int(x*Q)for x in (*B0,*R0)],len(R[i]),file=f)
   for k,w,m in R[i]:print(k,w,*m,file=f)
 doc=dict(source=path,hubs=sorted(H),kept=keep,ordinary=len(H),total=len(keep),edges=sum(map(len,R)),initial_branch_states=len(V),
          first_return_counts={str(i):len(F1[i])for i in keep},
          max_first_word=max(len(w)for v in F1.values()for j,w in v),maxextra=maxextra,limit=limit)
 Path(out+'.json').write_text(json.dumps(doc,indent=2)+'\n')
 print(doc)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('out');p.add_argument('--seed',type=int,default=0);p.add_argument('--extra',type=int,default=0);p.add_argument('--digits',type=int,default=10);p.add_argument('--return-limit',type=int,default=0);a=p.parse_args();graph(a.graph,a.out,a.seed,a.extra,a.digits,a.return_limit)
