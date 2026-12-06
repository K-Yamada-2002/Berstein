from pathlib import Path
from collections import deque
import sys,json
D=json.loads(Path(sys.argv[1]).read_text());G=D['left_graph']
def shortest(start,end):
 seen={start};todo=deque([(start,'')])
 while todo:
  x,w=todo.popleft()
  if x==end:return w
  for d,y in enumerate(G[x],1):
   if y is None or y in seen:continue
   seen.add(y);todo.append((y,w+str(d)))
def key(K):
 a,b=K
 return max(len(a),len(b)),len(a)+len(b),K
R=[]
for q,(a,b) in enumerate(G):
 if a is None or b is None:continue
 x,y=shortest(a,q),shortest(b,q)
 if x is None or y is None:continue
 R.append((('1'+x,'2'+y),q,shortest(0,q)))
R.sort(key=lambda r:key(r[0]))
out=dict(height=D['height'],branching_SCC_vertices=len(R),best_cycles=R[:6])
print(json.dumps(out))
