from pathlib import Path
from collections import deque
import sys,json,importlib.util
p=Path(__file__).resolve().parents[1]/'2026-12-20-width';sys.path.insert(0,str(p))
from chart import Chart,digits
spec=importlib.util.spec_from_file_location('g',Path(__file__).resolve().parents[1]/'2026-12-25-unranked-four-guard/check.py')
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
cfg=json.load(open(p/'hazel.json'))
extra=['3211213112313','3211312112313','23132113121123','33132113121123','231321121311231','331321121311231']
c=Chart(tuple(cfg['bans']+extra),cfg['width'],cfg['grid'],cfg['scale'],split=tuple(cfg['split']),memory=cfg.get('memory',2),group='23')
n=len(c.reps);adj=c.edges[:n]
old_adj=g.chart_data();nodes,edges=g.machine(old_adj)
old_ed=[{}for _ in nodes]
for i,d,j in edges:assert d not in old_ed[i];old_ed[i][d]=j
roots=[(1,c.index[c.key(digits('111111'))]),(32,c.index[c.key(digits('1231'))])]
todo=deque(roots);seen=set();transitions=0
while todo:
 i,j=todo.popleft()
 if (i,j)in seen:continue
 seen.add((i,j))
 for d,k in enumerate(adj[j],1):
  q=old_ed[i].get(d,-1)
  assert (k>=0)==(q>=0),('disagree',nodes[i],c.reps[j],d,k,q)
  if k>=0:transitions+=1;todo.append((q,k))
end=c.index[c.key(digits('222222222222222222'))];assert adj[end][1]==end
pads=[]
for i in range(n):
    q=deque([(i,'')]);used={i}
    while q:
        j,w=q.popleft()
        if j==end:pads.append(w);break
        for d,k in enumerate(adj[j],1):
            if k>=0 and k not in used:used.add(k);q.append((k,w+str(d)))
    else:raise AssertionError('no padding')
assert max(map(len,pads))<=4
print(json.dumps(dict(extra=extra,pads=pads,all2_state=end,ordinary=n,total=c.n,edges=sum(j>=0 for row in adj for j in row),
 old_nodes=len(nodes),paired_states=len(seen),transitions=transitions,roots=roots),indent=2))
