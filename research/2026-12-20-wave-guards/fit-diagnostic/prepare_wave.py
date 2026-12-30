import os,sys
from pathlib import Path
sys.path.insert(0,str(Path("research/2026-12-20-width").resolve()))
from chart import Chart,UNIT
bans="111312 12131 13121 1313 213111 21312 3131".split()
c=Chart(bans,419,208,'2.42',split=('11','12','21','111'),group='' if os.getenv('WAVE_ORDINARY') else '23')
assert c.n==(25 if os.getenv("WAVE_ORDINARY") else 32)
print(c.n,UNIT)
for i,(row,r,ends) in enumerate(zip(c.edges,c.shapes,c.ends)):
    print(*row,*r,*ends,"".join(map(str,c.reps[i])) if i<len(c.reps) else '-',c.partial[i])
