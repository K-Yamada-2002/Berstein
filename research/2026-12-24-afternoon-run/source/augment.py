import sys
from pathlib import Path
from collections import defaultdict
d=Path(sys.argv[1]);old,new,remain=sys.argv[2:5]
passed=defaultdict(list);fails=[]
for p in sys.argv[5:]:
 for L in Path(p).read_text().splitlines():
  row,a,ok,*_=L.split(); row,a,ok=int(row),int(a),int(ok)
  if ok:passed[row].append((a,a+1))
  else:fails.append((row,a))
with open(d/old)as src,open(d/new,'w')as out:
 for row,L in enumerate(src):
  if row not in passed:out.write(L);continue
  q=list(map(int,L.split()));v=sorted(list(zip(q[::2],q[1::2]))+passed[row]);merged=[]
  for a,b in v:
   if merged and a<=merged[-1][1]:merged[-1]=(merged[-1][0],max(b,merged[-1][1]))
   else:merged.append((a,b))
  out.write(' '.join(f'{a} {b}' for a,b in merged)+'\n')
with open(d/remain,'w')as f:
 for row,a in sorted(fails):f.write(f'{row} {a}\n')
print('passed',sum(map(len,passed.values())),'remaining',len(fails))
