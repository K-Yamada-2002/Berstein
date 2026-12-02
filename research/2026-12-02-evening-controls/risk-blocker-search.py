"""Enumerate guard-risk windows, then compare exact DFA move losses for blockers."""
from collections import deque,defaultdict
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from pathlib import Path
from itertools import product
import json,sys
p=Path(sys.argv[1]); T=Q(sys.argv[2]); N=int(sys.argv[3]); maxlen=int(sys.argv[4]); m=json.loads(p.with_suffix('.json').read_text())
A='123'; B=tuple(m['forbidden']); G=[tuple(z) for z in m['geometry']]; E=m['ext']; pnames={tuple(x):i for i,x in enumerate(G)}
cc={w[:i]for w in B for i in range(len(w))}; mem=len(G[0][2])
J=(Q(1,4),Q(4,5)); assert all(J[0]<=1/(d+J[1])<=1/(d+J[0])<=J[1] for d in (1,2,3))
def legal(w,b):return all(u not in w for u in b)
def ctx(w,p):return max((q for q in p if w.endswith(q)),key=len)
@cache
def base_step(c,d):
 w=c+d
 return ctx(w,cc) if legal(w,B) else None
@cache
def box(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
stack=[('','')];stop=[];visits=0
while stack:
 p0,q0=stack.pop();visits+=1
 a,b=box(p0);c,d=box(q0)
 if 3+b+d<=T:continue
 if len(p0)==len(q0)==N:
  stop.append(p0[::-1]+'3'+q0);continue
 left=len(q0)==N or len(p0)<N and b-a>=d-c
 for digit in A:
  u,v=(p0+digit,q0) if left else (p0,q0+digit)
  if legal(u[::-1]+'3'+v,B):stack.append((u,v))
stop=sorted(stop); assert set(stop)=={w[::-1] for w in stop}
subs={z[i:i+k] for z in stop for k in range(5,min(maxlen,len(z))+1) for i in range(len(z)-k+1)}
candidates={tuple(sorted(set((w,w[::-1])))) for w in subs}
candidates=[w for w in candidates if all(not legal(z,w) for z in stop) and all(legal(r,w) for r in ('111321','121331'))]
raw=p.with_suffix('.dat').read_text().splitlines()
_,n,e,l,h,t,P,_=raw[0].split(); n,e,l,h,t,P=map(int,(n,e,l,h,t,P))
pos=1+t+P+h-l+2
edge=[]
for i in range(n):
 count=int(raw[pos+1].split()[-1]);pos+=2+count
 edge.append([(j,int(s.split()[0])) for j,s in enumerate(raw[pos:pos+e]) if j and not s.startswith('-')]);pos+=e
assert pos==len(raw) and n==len(G)
# Measure only disabled transitions, not a claim about which adopted atoms survive.
def score(BB):
 pp={w[:i]for w in BB for i in range(len(w))}
 @cache
 def move(q,d):
  w=q+d
  return ctx(w,pp) if legal(w,BB) else None
 Q=defaultdict(set); todo=[('',0,'',''),('',1,'','')];done=set(todo)
 for c,p,w,q in todo:
  if (c,p,w) in pnames:Q[pnames[c,p,w]].add(q)
  for d in A:
   z=base_step(c,d);r=move(q,d)
   if z is None or r is None:continue
   u=(z,1-p,(w+d)[-mem:],r)
   if u not in done:todo.append(u);done.add(u)
 drops=0
 for i,ed in enumerate(edge):
  X=Q[i]
  drops+=sum(not X or any(not legal(q+E[j],BB) for q in X) for j,z in ed)
 return dict(bans=BB,states=sum(map(len,Q.values())),ambiguous=sum(len(q)>1 for q in Q.values()),moves_lost=drops)
scores=[score(z) for z in sorted(candidates,key=lambda x:(len(x[0]),x))]
scores.sort(key=lambda z:(z['moves_lost'],z['states'],len(z['bans'][0]),z['bans']))
print(json.dumps(dict(threshold=str(T),radius=N,visits=visits,unresolved_windows=stop,candidates=scores)))
