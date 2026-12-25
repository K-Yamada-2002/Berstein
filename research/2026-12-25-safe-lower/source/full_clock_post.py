#!/usr/bin/env python3
"""Post-forced-chain quotient with past-shape-compatible partial merging.
Uses the same input and invariant bounds as full_clock.py. Independent raw
future equivalence and shape-invariance audit applies to output.
"""
import argparse,json
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from full_clock import Q,I,mat,ev,transpose,bounds,graph,hulls

def create(bans,memory,cap,pcap,depth,limit,out):
 S,E=graph(bans,memory);B,P=hulls(E)
 rawkeep=[i for i,V in enumerate(E)if sum(x>=0 for x in V)>1];K={i:k for k,i in enumerate(rawkeep)};assert rawkeep[0]==0
 A=[]
 for i in rawkeep:
    V=[]
    for d,j in enumerate(E[i],1):
       if j<0:continue
       w=str(d);seen=set()
       while j not in K:
          assert j not in seen;seen.add(j)
          (d,j),=[(d,j)for d,j in enumerate(E[j],1)if j>=0];w+=str(d)
       V.append((K[j],w))
    A.append(tuple(V))
 B=[B[i]for i in rawkeep];P=[P[i]for i in rawkeep]
 # Future equivalence in the block-labelled graph (word sequence labels).
 L=[0]*len(A)
 while True:
    lookup={};V=[lookup.setdefault(tuple((L[j],w)for j,w in O),len(lookup))for O in A]
    if V==L:break
    L=V
 C={0:0};k=1
 for t in sorted(set(L)):
    items=sorted((i for i in range(1,len(A))if L[i]==t),key=lambda i:P[i]);lo=hi=None
    for i in items:
       a,b=P[i]
       if lo is None or max(hi,b)-lo>cap:lo,hi=a,b;k+=1
       else:hi=max(hi,b)
       C[i]=k-1
 L=[C[i]for i in range(len(A))]
 while True:
    lookup={};V=[lookup.setdefault((L[i],tuple((L[j],w)for j,w in O)),len(lookup))for i,O in enumerate(A)]
    if all((L[i]==L[j])==(V[i]==V[j])for i,j in product(range(len(A)),repeat=2)):
       L=V;break
    L=V
 members=[[]for _ in set(L)]
 for i,l in enumerate(L):members[l].append(i)
 assert members[0]==[0]
 BE=[];BB=[];PP=[]
 for mem in members:
    V=tuple((L[j],w)for j,w in A[mem[0]])
    assert all(tuple((L[j],w)for j,w in A[i])==V for i in mem)
    BE.append(V);BB.append((min(B[i][0]for i in mem),max(B[i][1]for i in mem)));PP.append((min(P[i][0]for i in mem),max(P[i][1]for i in mem)))
 n=len(BE);G=[(i,'all',V)for i,V in enumerate(BE)];C=[[i]for i in range(n)];partlookup=defaultdict(list)
 for i,V in enumerate(BE):
    if len(V)!=3:continue
    for typ in ['12','23']:
       W=tuple((j,w)for j,w in V if w[0]in typ);assert len(W)==2
       box=bounds([ev(mat(w),x)for j,w in W for x in BB[j]])
       p=None
       for j in partlookup[W]:
          lo,hi=min(PP[j][0],PP[i][0]),max(PP[j][1],PP[i][1])
          if hi-lo<=pcap:
             assert box==BB[j];PP[j]=(lo,hi);p=j;break
       if p is None:
          p=len(G);G.append((i,typ,W));BB.append(box);PP.append(PP[i]);partlookup[W].append(p)
       C[i].append(p)
 def traverse(V,w='',d=0):
    for j,v in V:
       x=w+v
       if d and len(x)>limit:continue
       yield j,x
       if d+1<depth:yield from traverse(BE[j],x,d+1)
 edges=[]
 for i,(src,typ,V)in enumerate(G):
    O=[]
    if typ=='all':O.extend((j,'~',I)for j in C[src][1:])
    for j,w in traverse(V):O.extend((k,w,mat(w))for k in C[j])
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
 doc={'bans':bans,'memory':memory,'cap':str(cap),'partial_cap':str(pcap),'depth':depth,'digitlimit':limit,'raw_states':S,'raw_edges':E,'raw_branch_indices':rawkeep,'raw_block_edges':A,'quotient':L,'groups':G,'branch_states':n,'total_states':len(G),'total_edges':sum(map(len,edges)),'max_ordinary_shape_width':str(max(PP[i][1]-PP[i][0]for i in range(n))),'max_partial_shape_width':str(max(PP[i][1]-PP[i][0]for i in range(n,len(G))))}
 Path(out+'.json').write_text(json.dumps(doc,indent=2)+'\n')
 print(json.dumps({k:doc[k]for k in ['memory','cap','partial_cap','branch_states','total_states','total_edges','max_ordinary_shape_width','max_partial_shape_width']}))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('bans');p.add_argument('out');p.add_argument('--memory',type=int,default=3);p.add_argument('--cap',default='.04');p.add_argument('--partial-cap',default='.04');p.add_argument('--depth',type=int,default=2);p.add_argument('--digits',type=int,default=9)
 a=p.parse_args();create(json.loads(Path(a.bans).read_text())['bans'],a.memory,F(a.cap),F(a.partial_cap),a.depth,a.digits,a.out)
