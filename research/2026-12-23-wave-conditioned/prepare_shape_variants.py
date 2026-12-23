"""Optional shape-specific landing rows; continuation language unchanged."""
from pathlib import Path
import sys,json
sys.path.insert(0,'research/2026-12-20-width')
from chart import Chart,UNIT,ratio_cuts
B="111312 12131 13121 1313 213111 21312 3131".split()
c=Chart(B,48,64,'2.42',memory=1,group='23')
edges=list(c.edges);shapes=list(c.shapes);ends=list(c.ends);partial=list(c.partial)
families=[[i]for i in range(c.n)]
for i in [0,1,4,6,11,19]:
 lo,hi=shapes[i];mid=(lo+hi)//2;pad=(hi-lo)//8
 for box in[(lo,mid+pad),(mid-pad,hi)]:
  j=len(edges);families[i].append(j)
  edges.append(edges[i]);shapes.append(box);ends.append(ends[i]);partial.append(partial[i])
  families.append(families[i])
n=len(edges);assert n==34 and len(families)==n
w=Path('work/wave_dual')
with (w/'variant.graph').open('w')as f:
 print(n,UNIT,file=f)
 for i,(row,r,e)in enumerate(zip(edges,shapes,ends)):
  print(*row,*r,*e,'-',partial[i],file=f)
with (w/'variant.chart').open('w')as f:
 print(n,48,64,64,UNIT,file=f)
 for row,r,e in zip(edges,shapes,ends):print(*row,*r,*e,file=f)
 print(*ratio_cuts(48,64,'2.42'),file=f);print(*partial,file=f)
with (w/'variant.map').open('w')as f:
 print(n,file=f)
 for v in families:print(len(v),*v,file=f)
print('original',c.n,'total',n)
with (w/'variant-base.graph').open('w')as f:
 print(c.n,UNIT,file=f)
 for row,r,e,p in zip(c.edges,c.shapes,c.ends,c.partial):print(*row,*r,*e,'-',p,file=f)
c.write(w/'variant-base.chart',64)
