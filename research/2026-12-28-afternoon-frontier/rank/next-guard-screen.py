"""Exact integer outer bounds for small changes to the two-pasts guard.
This is a height-only screen; no closure or endpoint claim."""
from pathlib import Path
from collections import defaultdict,Counter
from fractions import Fraction as F
import json,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('pr152-replay')
adj=[tuple(map(int,line.split()[:3])) for line in (root/'chart').read_text().splitlines()[1:35]]
patterns=[]
with (root/'alarms').open() as f:
 active=list(map(int,next(f).split()))
 for _ in range(int(next(f))):
  z=next(f).split();q=int(z[0]);a,b,c=z[1+q:]
  for t in map(int,z[1:1+q]):
   for post in c.split(','):
    patterns.append((t,tuple(map(int,('' if a=='-' else a)+b+('' if post=='-' else post)))))
patterns.extend((6,tuple(map(int,w))) for w in ('1321131211231','121321131211231'))
def cap(P):
 states=[(i,()) for i in range(34)];ids={s:i for i,s in enumerate(states)}
 edges=[];origins=defaultdict(list)
 for p,(i,w) in enumerate(P):origins[i].append((p,0))
 for r,(i,matched) in enumerate(states):
  for d,j in enumerate(adj[i],1):
   if j<0:continue
   nxt=[(p,k+1)for p,k in (*matched,*origins[i]) if P[p][1][k]==d]
   if any(k==len(P[p][1])for p,k in nxt):continue
   s=(j,tuple(sorted(set(nxt))))
   if s not in ids:ids[s]=len(states);states.append(s)
   edges.append((r,d,ids[s]))
 V=len(states);G=defaultdict(list)
 for i,d,j in edges:G[i].append((d,j));G[V+j].append((d,V+i))
 fresh=2*V
 for r,w,j in [(1,'11111131231',32),(32,'13213111111',1)]:
  s=V+r
  for k,d in enumerate(map(int,w)):
   t=j if k==len(w)-1 else fresh;fresh+=1
   G[s].append((d,t));s=t
 Q=10**45
 U={i:(0,Q)for i in G}
 for _ in range(140):
  new={}
  for i,paths in G.items():
   g=[(Q*Q//(d*Q+U[j][1]),-(-Q*Q//(d*Q+U[j][0]))) for d,j in paths if j in U]
   if g:new[i]=min(x for x,_ in g),max(y for _,y in g)
  U=new
 # Upper bound on all noncentral 3's (fixed stem upper below 4.135
 # from prior independent screen, strengthening cannot increase it).
 B,best_i,best_j=max((3*Q+U[V+i][1]+U[j][1],i,j)for i,d,j in edges if d==3 and V+i in U and j in U)
 # Verify ability to continue via state16 all2 from every state.
 back=defaultdict(list)
 for a,d,b in edges:back[b].append(a)
 seen={16};queue=[16]
 for i in queue:
  for j in back[i]:
   if j not in seen:seen.add(j);queue.append(j)
 return dict(upper=str(F(B,Q)),approx=float(F(B,Q)),states=V,edges=len(edges),pad_all=len(seen)==V,winner=[states[best_i],states[best_j]])
all2=[i for i,a in enumerate(adj)if a[1]==17]
def seq(s):return tuple(map(int,s))
checks=[('current',[])]
for i in all2:
 if i not in (8,11,27):
  checks.append((f'Rule5 origin {i}',[(i,seq('2112131123121'))]))
 if i!=8:
  checks.append((f'Rule6 origin {i}',[(i,seq('21131211231'+p))for p in ('2','113','1121')]))
for p in ('2','11','12','1'):
 for i in (8,11,27):
  checks.append((f'Rule5 post {p} origin {i}',[(i,seq('21121311231'+p))]))
# For a specific max, forbid entire core only after one additional origin
# or selected literal context, retaining all old patterns.
for i in all2:
 checks.append((f'Rule5 bare core origin {i}',[(i,seq('21121311231'))]))
result=[]
for name,add in checks:
 v=cap(patterns+add);result.append(dict(name=name,added=[[o,''.join(map(str,w))]for o,w in add],**v))
print(json.dumps(result,indent=2))
