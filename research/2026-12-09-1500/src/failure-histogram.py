from collections import Counter
from pathlib import Path
import json,re,sys
D=Path(sys.argv[1]);suffix=r'(\d+) bin=(-?\d+) types=([\d,]+), vertices=(\d+)'
pat=re.compile(r'uncovered adopted row\(s\): geometry='+suffix)
for x in sys.argv[2:]:
 w,k=x.rsplit(':',1);p=D/w;j=json.load((p/'candidate.json').open());G=j['geometry'];A=j.get('copied_base_states');n=len(G)
 b,g,z,C,v=Counter(),Counter(),Counter(),Counter(),Counter();seen=set();rows=0
 for line in (p/(k+'.err')).open():
  m=pat.search(line)
  if not m:continue
  i,kk,t,num=m.groups();i,kk,num=map(int,(i,kk,num));q=[int(s)for s in t.split(',')if s];rows+=len(q)
  u,w0=divmod(i,n);g[i]+=len(q);b[kk]+=len(q);v[min(num//50,255)*50]+=len(q)
  S=tuple((tuple(G[s]),A[s][1] if A else '')for s in (u,w0))
  for ii in q:seen.add((i,kk,ii))
  for u1 in S:C[u1]+=len(q)
  z[tuple(G[u][:1])+tuple(G[w0][:1])]+=len(q)
 print(json.dumps(dict(branch=w,phase=k,failed_observations=rows,distinct_failed_atoms=len(seen),counts_by_absolute_bin20=sorted(Counter({b0:sum(q for k,q in b.items() if abs(k)//20==b0) for b0 in {abs(k)//20 for k in b}}).items()),top_geometries=g.most_common(8),top_side_contexts=C.most_common(10),top_vertex_classes=v.most_common(10))))
