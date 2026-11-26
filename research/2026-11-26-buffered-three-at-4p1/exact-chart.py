"""A restricted-language exact 4.1 root. Searches charts; rechecks quadratic identity."""
from pathlib import Path
from collections import deque
import sys
p=Path(sys.argv[1])
exec(compile(p.read_text().split('if __name__')[0],str(p),'exec'))
R=['13','31']
G=chart(R,necessary=False)
raw=chart(R,necessary=False,use_hull=False)
for X in (G,raw):
 assert len(X)==65 and sum(map(len,X.values()))==72
 assert all(d!="3" for edges in X.values() for j,d,left in edges)
if not G:raise ValueError('no surviving root')
# Find a shortest path/cycle pair from the reachable chart.
winner=None
for t in G:
 pred={t:None};Q0=deque([t]);last=None
 while Q0 and last is None:
  u=Q0.popleft()
  for edge in G[u]:
   v,d,left=edge
   if v==t:last=(u,d,left);break
   if v in pred:continue
   pred[v]=(u,d,left);Q0.append(v)
 if last is None:continue
 cyc=[]
 while last is not None:
  u,d,l=last;cyc.append((d,l));last=pred[u]
 cyc.reverse()
 if len({l for d,l in cyc})<2:continue
 P={0:None};todo=deque([0])
 while t not in P and todo:
  u=todo.popleft()
  for v,d,l in G[u]:
   if v not in P:P[v]=(u,d,l);todo.append(v)
 if t not in P:continue
 a=t;prefix=[]
 while P[a] is not None:
  a,d,l=P[a];prefix.append((d,l))
 prefix.reverse()
 z=tuple(''.join(d for d,l in s if l==i) for s in (prefix,cyc) for i in (True,False))
 score=(sum(map(len,z)),sum(map(len,z[2:])),z)
 if winner is None or score<winner:winner=score
assert winner is not None
A,B,U,V=winner[-1]
def signpol(m):
 a,b,c,d=m
 return canonical((c,d-a,-b))
M1=mul(mul(Mat(A),Mat(U)),inv(Mat(A)))
M2=mul(mul(Mat(B),Mat(V)),inv(Mat(B)))
M2=mul(mul(T,M2),inv(T))
p=signpol(M1);assert p==signpol(M2)
root1=edge_extreme(A+U*48,True),edge_extreme(A+U*48,False)
root2=tuple(Q(11,10)-edge_extreme(B+V*48,s) for s in (False,True))
sep=Q(-p[1],2*p[0]); assert (root1[1]<sep and root2[1]<sep) or (root1[0]>sep and root2[0]>sep)
assert all(not any(w in s for w in R) for s in (A+3*U,B+3*V))
print('Independent polynomial identity for true 4.1:',A,B,U,V,p)
