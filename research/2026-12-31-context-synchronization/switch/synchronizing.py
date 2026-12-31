'''Recover a finite-type presentation of a deterministic sofic switch graph
when its future-minimized distinct-state pair graph is acyclic. The longest
common word of distinct successors bounds suffix synchronization memory.
'''
from itertools import combinations,product
from functools import lru_cache
import json,sys
X=json.load(open(sys.argv[1]));E=[dict(e)for e in X['edges']];P=[0]*len(E)
while True:
 sig=[tuple(P[e[d]]if d in e else -1 for d in (1,2,3))for e in E];H={};P2=[H.setdefault(x,len(H))for x in sig]
 if P2==P:break
 P=P2
V=[None]*len(H)
for i,e in enumerate(E):
 z={d:P[j]for d,j in e.items()};assert V[P[i]] is None or V[P[i]]==z;V[P[i]]=z
pairs=list(combinations(range(len(V)),2));A={}
for i,j in pairs:A[i,j]=[tuple(sorted((V[i][d],V[j][d])))for d in (1,2,3)if d in V[i]and d in V[j]and V[i][d]!=V[j][d]]
seen={}
def dfs(x):
 if x in seen:
  if seen[x] is None:raise ValueError('cycle')
  return seen[x]
 seen[x]=None;l=max([0]+[1+dfs(y)for y in A[x]]);seen[x]=l;return l
try:L=1+max([0]+[dfs(x)for x in pairs]);acyclic=True
except ValueError:L=None;acyclic=False
Y=dict(states=len(E),quotient=len(V),acyclic=acyclic,memory=L,edges=V)
if L is not None and L<=10:
 n=L+1;W={};todo=[(i,'')for i in range(len(V))]
 while todo:
  i,w=todo.pop()
  if len(w)==n:W.setdefault(w[:-1],set()).add(i);continue
  for d,j in V[i].items():todo.append((j,w+str(d)))
 # Literal word sets and terminal states at length L; direct complete local transition check.
 U={};todo=[(i,'')for i in range(len(V))]
 while todo:
  i,w=todo.pop()
  if len(w)==L:U.setdefault(w,set()).add(i);continue
  for d,j in V[i].items():todo.append((j,w+str(d)))
 assert all(len(v)==1 for v in U.values());U={w:next(iter(v))for w,v in U.items()};B={w+str(d)for w,i in U.items()for d,j in V[i].items()};assert all(U[(w+str(d))[1:]]==j for w,i in U.items()for d,j in V[i].items())
 bans=[]
 for k in range(1,n+1):
  W={w[j:j+k]for w in B for j in range(n-k+1)}
  for w in map(''.join,product('123',repeat=k)):
   if w not in W and not any(b in w for b in bans):bans.append(w)
 assert B=={w for w in map(''.join,product('123',repeat=n))if not any(b in w for b in bans)}
 Y.update(actual_blocks=len(B),bans=bans,reversal_invariant=set(bans)=={w[::-1]for w in bans},block_length=n)
print(json.dumps(Y,indent=2))
