from pathlib import Path
import sys,json
root=Path('../../berstein27night/research/2026-12-25-revisable').resolve()
sys.path.insert(0,str(root/'branch'));sys.path.insert(0,str(root/'reroute'))
from active import Controller,N,W
from forbidden import compatible
c=Controller(Path('../../rank10/state/chart'),json.load(open(root/'branch/layers.json')))
r,z,side=120479,31,1;g,k=divmod(r,W);i,j=divmod(g//2,N);assert j==17
res=[]
for w in ('1131211231','11312112311','11312112312','11312112313'):
 t=17;mask=[]
 for d in map(int,w):mask.append(bool(c.active[t]&(1<<d)));t=c.adj[t][d-1];assert t>=0
 x,y=c.coordinate(17,tuple(map(int,w)),t)
 res.append(dict(word=w,active=mask,terminal=t,coordinate=[x,y],compatible=compatible(c,k,side,g%2,x,y,i,z)))
print(json.dumps(res,indent=2))
