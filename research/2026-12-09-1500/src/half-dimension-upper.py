"""Directed integer sufficient condition for upper box dimension < 1/2."""
from pathlib import Path
import json,sys
base=Path(sys.argv[1]);Z=10**12;Y=1<<46;floor=lambda a,b:a//b;ceil=lambda a,b:-(-a//b)
for p in sorted(base.glob('bridge-witnesses-*.json')):
 x=json.loads(p.read_text());tot=[0]*3;allq=0;limits={};cases=[]
 for Q in x['certified']:
  E=Q['graph'];G={i:[]for i,_,_ in E}
  for i,d,j in E:G[i].append((d,j))
  assert all(j in G for _,_,j in E)
  allq+=1
  def make(steps):
   B={i:(Y//4,ceil(4*Y,5))for i in G}
   for _ in range(steps):
    B={i:(min(floor(Y*Y,d*Y+B[j][1])for d,j in e),
          max(ceil(Y*Y,d*Y+B[j][0])for d,j in e))for i,e in G.items()}
   return {i:[(j,ceil(Z*Y,d*Y+B[j][0]))for d,j in e]for i,e in G.items()}
  def test(W,k):
   v={i:Z for i in G}
   for n in range(1,k+1):
    v={i:ceil(sum(w*v[j]for j,w in e),Z)for i,e in W.items()}
    u=max(v.values())
    if u<Z:return n,u
  g=test(make(0),32);h=g or test(make(12),32)
  if h:
   v=0 if g else 1;tot[v]+=1;limits[v]=max(limits.get(v,0),h[1]);cases.append((E,v,h[0]))
  else:tot[2]+=1
 out=dict(file=p.name,graphs=allq,universal_certified=tot[0],state_bounds_only=tot[1],unresolved=tot[2],largest_weight=limits)
 print(json.dumps(out),flush=True)
 (Path('half-certs')/p.name).write_text(json.dumps(cases,separators=(',',':'))+'\n')
