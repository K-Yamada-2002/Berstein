#!/usr/bin/env python3
"""Construct full finite safe-language branch clock, not a return-word subset.
Start at legal all-2 context, retain raw suffix plus memory, quotient only
equal futures with bounded union of past shape intervals. Then contract
forced branches, add shape-preserving 12/23 restrictions and legal jumps.
Exact graph audit and raw shortest-block language equivalence are separate.
"""
import argparse,json
from pathlib import Path
from collections import deque
from fractions import Fraction as F
from itertools import product
Q=10**12
I=(1,0,0,1)
def mat(w):
 a,b,c,d=I
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def ev(m,x):
 a,b,c,d=m;return (a*x+b)/(c*x+d)
def transpose(m):a,b,c,d=m;return a,c,b,d
def bounds(xs):
 return F((min(xs)*Q).__floor__(),Q),F((max(xs)*Q).__ceil__(),Q)
def fd(d,x):return 1/(d+x)
def graph(bans,memory):
 prefixes={''}|{w[:k]for w in bans for k in range(1,len(w))}
 def step(s,d):
    x,y=s;v=x+d
    if any(v.endswith(w)for w in bans):return None
    return max((w for w in prefixes if v.endswith(w)),key=len),(y+d)[-memory:]
 root=('','2'*memory)
 for d in '2'*20:root=step(root,d)
 S=[root];idx={root:0};edges=[]
 for s in S:
    E=[]
    for d in '123':
       v=step(s,d)
       if v is None:E.append(-1);continue
       if v not in idx:idx[v]=len(S);S.append(v)
       E.append(idx[v])
    edges.append(E)
 # All states reachable from root, and can return (safe X/Short13).
 rev=[[]for _ in S]
 for i,E in enumerate(edges):
    for j in E:
       if j>=0:rev[j].append(i)
 todo=[0];seen={0}
 for i in todo:
    for j in rev[i]:
       if j not in seen:seen.add(j);todo.append(j)
 live=set(range(len(S)))
 while True:
    V={i for i in live if any(j in live for j in edges[i])}
    if V==live:break
    live=V
 assert seen==live,('nonreturning live states',len(seen),len(live))
 keep=sorted(live);K={i:k for k,i in enumerate(keep)}
 assert keep[0]==0
 return [S[i]for i in keep],[[K.get(j,-1)for j in edges[i]]for i in keep]

def hulls(E):
 n=len(E);B=[(F(1,4),F(4,5))]*n;P=[(F(0),F(1))]*n
 for _ in range(48):
    nB=[bounds([fd(d,x)for d,j in enumerate(V,1)if j>=0 for x in B[j]])for V in E]
    nP=[[]for _ in E]
    for i,V in enumerate(E):
       for d,j in enumerate(V,1):
          if j>=0:nP[j]+=[fd(d,x)for x in P[i]]
    nP=list(map(bounds,nP))
    for i in range(n):
       assert B[i][0]<=nB[i][0]<nB[i][1]<=B[i][1]
       assert P[i][0]<=nP[i][0]<nP[i][1]<=P[i][1]
    B,P=nB,nP
 return B,P

def quotient(E,B,P,cap):
 labels=[0]*len(E)
 while True:
    lookup={};new=[lookup.setdefault(tuple(-1 if j<0 else labels[j]for j in V),len(lookup))for V in E]
    if new==labels:break
    labels=new
 # Greedy shape-compatible split of future labels. Root kept apart.
 C={0:0};k=1
 for typ in sorted(set(labels)):
    items=sorted((i for i in range(1,len(E))if labels[i]==typ),key=lambda i:P[i]);lo=hi=None
    for i in items:
       a,b=P[i]
       if lo is None or max(hi,b)-lo>cap:lo,hi=a,b;k+=1
       else:hi=max(hi,b)
       C[i]=k-1
 labels=[C[i]for i in range(len(E))]
 while True:
    lookup={};V=[lookup.setdefault((labels[i],tuple(-1 if j<0 else labels[j]for j in E[i])),len(lookup))for i in range(len(E))]
    if all((labels[i]==labels[j])==(V[i]==V[j])for i,j in product(range(len(E)),repeat=2)):
       labels=V;break
    labels=V
 classes=[[]for _ in set(labels)]
 for i,l in enumerate(labels):classes[l].append(i)
 assert classes[0]==[0]
 EE=[];BB=[];PP=[]
 for members in classes:
    trans=tuple(-1 if j<0 else labels[j]for j in E[members[0]])
    assert all(tuple(-1 if j<0 else labels[j]for j in E[i])==trans for i in members)
    EE.append(trans);BB.append((min(B[i][0]for i in members),max(B[i][1]for i in members)));PP.append((min(P[i][0]for i in members),max(P[i][1]for i in members)))
 return labels,EE,BB,PP

def write(bans,memory,cap,depth,digitlimit,out):
 S,E=graph(bans,memory);B,P=hulls(E)
 labels,EE,BB,PP=quotient(E,B,P,cap)
 keep=[i for i,V in enumerate(EE)if sum(x>=0 for x in V)>1];K={i:k for k,i in enumerate(keep)}
 assert keep[0]==0
 BE=[]
 for i in keep:
    O=[]
    for d,j in enumerate(EE[i],1):
       if j<0:continue
       w=str(d);seen=set()
       while j not in K:
          assert j not in seen;seen.add(j)
          (d,j),=[(d,j)for d,j in enumerate(EE[j],1)if j>=0];w+=str(d)
       O.append((K[j],w))
    BE.append(O)
 n=len(BE);BB=[BB[i]for i in keep];PP=[PP[i]for i in keep]
 G=[(i,'all',V)for i,V in enumerate(BE)];C=[[i]for i in range(n)]
 for i,V in enumerate(BE):
    if len(V)!=3:continue
    for typ in ['12','23']:
       W=[(j,w)for j,w in V if w[0]in typ];assert len(W)==2
       C[i].append(len(G));G.append((i,typ,W))
       BB.append(bounds([ev(mat(w),x)for j,w in W for x in BB[j]]));PP.append(PP[i])
 def traverse(V,w='',d=0):
    for j,v in V:
       x=w+v
       if d and len(x)>digitlimit:continue
       yield j,x
       if d+1<depth:yield from traverse(BE[j],x,d+1)
 edges=[]
 for i,(src,typ,V)in enumerate(G):
    O=[]
    if typ=='all':O.extend((j,'~',I)for j in C[src][1:])
    for j,w in traverse(V):
       O.extend((k,w,mat(w))for k in C[j])
    O=sorted(set(O),key=lambda t:(min(ev(t[2],x)for x in BB[t[0]]),t))
    for j,w,m in O:
       assert all(BB[i][0]<=ev(m,x)<=BB[i][1]for x in BB[j])
       assert all(PP[j][0]<=ev(transpose(m),x)<=PP[j][1]for x in PP[i])
    edges.append(O)
 with open(out,'w')as f:
    print(len(G),Q,file=f)
    for i,(src,typ,V)in enumerate(G):
       print(f'{src}_{typ}',*[int(x*Q)for x in (*BB[i],*PP[i])],len(edges[i]),file=f)
       for j,w,m in edges[i]:print(j,w,*m,file=f)
 doc={'bans':bans,'memory':memory,'cap':str(cap),'depth':depth,'digitlimit':digitlimit,'raw_states':S,'raw_edges':E,'quotient':labels,'quotient_edges':EE,'keep':keep,'base_edges':BE,'groups':G,'branch_states':n,'total_states':len(G),'total_edges':sum(map(len,edges)),'max_ordinary_shape_width':str(max(PP[i][1]-PP[i][0]for i in range(n)))}
 Path(out+'.json').write_text(json.dumps(doc,indent=2)+'\n')
 print(json.dumps({k:doc[k]for k in ['memory','cap','depth','branch_states','total_states','total_edges','max_ordinary_shape_width']}))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('bans');p.add_argument('out');p.add_argument('--memory',type=int,default=2);p.add_argument('--cap',default='.03');p.add_argument('--depth',type=int,default=2);p.add_argument('--digits',type=int,default=9)
 a=p.parse_args();bans=json.loads(Path(a.bans).read_text())['bans'];write(bans,a.memory,F(a.cap),a.depth,a.digits,a.out)
