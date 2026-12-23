"""Fresh CP26 table, independent of the earlier transported seeds."""
import sys,subprocess,json
from pathlib import Path
H=Path(__file__).resolve().parent
W=H.parent/'2026-12-20-width'
sys.path.insert(0,str(W))
from chart import Chart,UNIT
mem=int(sys.argv[1]);group=sys.argv[2];w=int(sys.argv[3]);grid=int(sys.argv[4])
out=Path(sys.argv[5]);out.mkdir(exist_ok=True)
c=Chart(tuple('11131112 11131113 1312 1313 21113111 2131 31113111 3131'.split()),w,grid,'2.42',memory=mem,group=group)
print('states',c.n,'ordinary',len(c.reps),flush=True)
with (out/'graph').open('w') as f:
 print(c.n,UNIT,file=f)
 for i,(row,r,ends) in enumerate(zip(c.edges,c.shapes,c.ends)):
  word=''.join(map(str,c.reps[i])) if i<len(c.reps) else '-'
  print(*row,*r,*ends,word,c.partial[i],file=f)
 if c.group=='23+12':print(*c.second,file=f)
c.write(out/'chart',64)
print('chart written',flush=True)
