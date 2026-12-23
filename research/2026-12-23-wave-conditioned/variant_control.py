from pathlib import Path
import sys,json,lzma
sys.path.insert(0,'research/2026-12-20-width')
from chart import Chart,UNIT,ratio_cuts
p=Path('research/2026-12-20-width');cfg=json.loads((p/'petal.json').read_text())
c=Chart(cfg['bans'],cfg['width'],cfg['grid'],cfg['scale'],memory=cfg['memory'],group=cfg['group'])
edges=list(c.edges);shapes=list(c.shapes);ends=list(c.ends);partial=list(c.partial);second=list(c.second)
base=list(range(c.n));fam=[[i]for i in range(c.n)]
for i in sorted(range(c.n),key=lambda i:shapes[i][1]-shapes[i][0],reverse=True)[:3]:
 lo,hi=shapes[i];m=(lo+hi)//2;pad=(hi-lo)//8
 for box in((lo,m+pad),(m-pad,hi)):
  j=len(edges);edges.append(edges[i]);shapes.append(box);ends.append(ends[i]);partial.append(partial[i]);second.append(second[i]);base.append(i);fam[i].append(j);fam.append(fam[i])
N=len(edges);w=Path('work/wave_dual')
with(w/'petal-variant.chart').open('w')as f:
 print(N,c.width,c.grid,48,UNIT,file=f)
 for row,r,e in zip(edges,shapes,ends):print(*row,*r,*e,file=f)
 print(*ratio_cuts(c.width,48,c.scale),file=f);print(*partial,file=f);print(*second,file=f)
with(w/'petal-variant.map').open('w')as f:
 print(N,file=f)
 for v in fam:print(len(v),*v,file=f)
old=lzma.decompress((p/'petal.txt.xz').read_bytes()).splitlines()
with(w/'petal-variant.rows').open('wb')as f:
 for i in base:
  for j in base:
   start=(i*c.n+j)*2*c.width
   for row in old[start:start+2*c.width]:f.write(row+b'\n')
print(c.n,N)
