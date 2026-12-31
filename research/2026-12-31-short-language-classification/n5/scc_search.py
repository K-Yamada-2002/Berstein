'''Alternative exact branching directly on actual all-2 SCCs, not raw masks.
A safe strongly connected n-local language satisfies every high-window clause.
Removing non-live edges is canonical and cannot remove any sublanguage's edges.
'''
from itertools import product
from fractions import Fraction as F
from functools import lru_cache
import sys,json,time
n,R,T=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];cap=F(T);K=n-1
W=lambda n:(''.join(p)for p in product('123',repeat=n));orb=lambda w:min(w,w[::-1]);orbits=sorted(set(map(orb,W(n)))-{w for w in map(orb,W(n))if '3' not in w});I={q:i for i,q in enumerate(orbits)}
A=list(W(K));Aidx={w:i for i,w in enumerate(A)};hub=Aidx['2'*K];N=len(A);edges=[];E=[[]for _ in A];Rev=[[]for _ in A]
for w in W(n):
 i,j=Aidx[w[:-1]],Aidx[w[1:]];bit=1<<I[orb(w)] if '3'in w else 0;edges.append((i,j,bit));E[i].append((j,bit));Rev[j].append((i,bit))
@lru_cache(None)
def close(mask):
 def walk(EE):
  seen=1<<hub;todo=[hub]
  for i in todo:
   for j,b in EE[i]:
    if mask&b or seen>>j&1:continue
    seen|=1<<j;todo.append(j)
  return seen
 v=walk(E)&walk(Rev);x=mask
 for i,j,b in edges:
  if not ((v>>i)&(v>>j)&1):x|=b
 return x
# Generate strict unsafe constraints independently by integer-scaled rational bounds.
GRID=2**80
def lower(w):
 lo,hi=F(0),F(1)
 for d in map(int,reversed(w)):lo,hi=1/(d+hi),1/(d+lo)
 return int(lo*GRID)
S=[(w,lower(w))for w in W(R)];c=cap*GRID;clauses={};tot=0
# Use integer threshold to discard all non-excluded; exact Fraction test not needed.
for i,(l,x) in enumerate(S):
 for r,y in S[i:]:
  if 3*GRID+x+y<=c:continue
  w=l[::-1]+'3'+r;m=sum(1<<I[q]for q in {orb(w[k:k+n])for k in range(len(w)-n+1)}if q in I)
  assert m;clauses.setdefault(m,w);tot+=1
M=[]
for m in sorted(clauses,key=lambda x:(x.bit_count(),x)):
 if not any(m&k==k for k in M):M.append(m)
def contains(t,x):
 if -1 in t:return True
 return any((x&b) and contains(c,x) for b,c in t.items())
def insert(t,x):
 while x:b=x&-x;x-=b;t=t.setdefault(b,{})
 t[-1]={}
P={0};time0=time.time();traces=[]
for i,m in enumerate(M):
 Q=set()
 for a in P:
  if a&m:Q.add(a);continue
  j=m
  while j:
   b=j&-j;j-=b;Q.add(close(a|b))
 P=set();trie={}
 for a in sorted(Q,key=lambda x:(x.bit_count(),x)):
  if not contains(trie,a):P.add(a);insert(trie,a)
 traces.append(len(P))
 if i%20==0:print(i,len(P),close.cache_info(),flush=True)
 if len(P)>25000:break
print('final',len(P),len(traces),len(M),'sec',time.time()-time0)
json.dump(dict(n=n,R=R,cap=str(cap),orbits=orbits,constraints=[(m,clauses[m])for m in M],masks=sorted(P),processed=len(traces),trace=traces,unsafe_windows=tot),open(f'scc-{n}-{R}-{T}.json','w'),indent=2)
