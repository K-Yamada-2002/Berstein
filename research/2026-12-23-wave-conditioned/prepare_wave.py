from pathlib import Path
import sys
sys.path.insert(0,str(Path("research/2026-12-20-width").resolve()))
from chart import Chart,UNIT
import os
bans="111312 12131 13121 1313 213111 21312 3131".split()
memory=int(os.getenv("MEMORY","2"))
c=Chart(bans,155,96,'2.42',memory=memory,split=('11','12','21','111') if memory==2 else (),group='23+12')
print(c.n,UNIT)
for i,(row,r,ends) in enumerate(zip(c.edges,c.shapes,c.ends)):
 print(*row,*r,*ends,"".join(map(str,c.reps[i])) if i<len(c.reps) else '-',c.partial[i])
print(*c.second)
