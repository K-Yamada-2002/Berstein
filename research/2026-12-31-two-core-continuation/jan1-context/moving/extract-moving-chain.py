"""Save only a connecting path from each moving-band forest component."""
import json,sys
from collections import defaultdict
x=json.load(open(sys.argv[1]));out=[]
for c in x['proof']:
 V=dict(c['vertices']);E=defaultdict(list)
 for i,j,a,b in c['edges']:
  E[i].append((j,a,b));E[j].append((i,b,a))
 a,b=c['lo_index'],c['hi_index'];parent={a:None};Q=[a]
 for v in Q:
  if v==b:break
  for u,x0,y0 in E[v]:
   if u not in parent:parent[u]=(v,x0,y0);Q.append(u)
 path=[];edges=[];v=b
 while v!=a:
  path.append(v);u,m,n=parent[v];edges.append((u,v,m,n));v=u
 path.append(a);path=path[::-1];edges=edges[::-1]
 out.append(dict(path=[(i,V[i])for i in path],edges=edges,covered=c['covered']))
print(json.dumps(dict(box=x['box'],need=x['need'],baseline_residual=x['baseline_residual'],moving_residual=x['moving_residual'],extra=x['extra'],proof=out),indent=2))
