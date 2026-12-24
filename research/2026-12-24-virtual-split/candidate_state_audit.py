#!/usr/bin/env python3
"""Read only declared local dependency graph from checkpoint. Exact census
and closed SCC core pruning of recorded selected dependencies, not proof
of actual images, and emptiness not an impossibility theorem."""
import argparse,struct,hashlib,json
from pathlib import Path
from collections import Counter,deque,defaultdict
from fractions import Fraction as F
def read(path):
 with open(path,'rb')as f:
    def take(fmt):
       n=struct.calcsize('<'+fmt);data=f.read(n);assert len(data)==n
       v=struct.unpack('<'+fmt,data);return v[0]if len(v)==1 else v
    magic=f.read(5);assert magic in [b'HSHP1',b'HSHP2',b'HSYM2']
    K,gh,A,Q,Z,q,z=take('iQiiidd');n=take('Q');assert n==4*A*A*Q*Z
    B=f.read(n);splits={take('q')for _ in range(take('Q'))};dead={take('q')for _ in range(take('Q'))}
    P={};num=take('Q');inver=0
    for _ in range(num):
       k=take('q');d=take('Q');dep=take('q'*d)if d>1 else (take('q'),);assert k not in P and len(dep)==len(set(dep))
       P[k]=dep;n=take('Q');inver+=n==0
       for _ in range(n):
          pi,ti,ps,ls=take('iiiQ');f.seek(12*ls,1)
    if magic!=b'HSHP1':
       n=take('Q');assert n==inver;seen=set()
       for _ in range(n):
          k=take('q');assert k in P and k not in seen;seen.add(k);np=take('Q')
          for _ in range(np):
             pi,ti,ps,npoly=take('iiiQ')
             for _ in range(npoly):
                a,b,nc=take('iiQ');f.seek(20*nc,1);d=take('Q');f.seek(8*d,1)
    assert not f.read(1)
 return magic.decode(),K,A,Q,Z,B,splits,dead,P,inver
def depth(k):
 n=k%1024;l=0
 while n>1:n//=4;l+=1
 assert n==1
 return l
def area(keys):
 C=Counter(map(depth,keys));return str(sum(F(v,2*4**d)for d,v in C.items())),dict(C)
def main():
 p=argparse.ArgumentParser();p.add_argument('state');p.add_argument('--root',type=int);a=p.parse_args()
 magic,K,A,Q,Z,B,splits,dead,P,ninv=read(a.state);missing=set();rev=defaultdict(list);bad=set();edges=0;me=0
 for k,ds in P.items():
    edges+=len(ds);m=False
    for d in ds:
       if d not in P:missing.add(d);m=True;me+=1
       else:rev[d].append(k)
    if m:bad.add(k)
 todo=deque(bad)
 while todo:
    k=todo.popleft()
    for v in rev[k]:
       if v not in bad:bad.add(v);todo.append(v)
 result={'state_sha256':hashlib.sha256(Path(a.state).read_bytes()).hexdigest(),'format':magic,'local_rows':len(P),'inverse_rows':ninv,'splits':len(splits),'dead':len(dead),'dependency_edges':edges,'missing_distinct':len(missing),'missing_edges':me,'selected_dependency_core':len(P)-len(bad),'local_area_depths':area(P),'missing_area_depths':area(missing)}
 if a.root is not None:
    reachable=set();want=[a.root]
    for k in want:
       if k in reachable:continue
       reachable.add(k);want.extend(d for d in P.get(k,())if d not in reachable)
    ready=reachable&P.keys();miss=reachable-P.keys()
    result.update({'root':a.root,'reachable_rows':len(reachable),'reachable_local':len(ready),'reachable_missing':len(miss),'reachable_area_depths':area(reachable),'reachable_missing_area_depths':area(miss)})
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
