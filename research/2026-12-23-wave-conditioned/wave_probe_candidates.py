from pathlib import Path
import sys,random
sys.path.insert(0,str(Path("research/2026-12-20-width").resolve()))
from chart import Chart
w=Path("work/wave_dual")
B="111312 12131 13121 1313 213111 21312 3131".split()
c=Chart(B,155,96,'2.42',memory=1,group="23+12")
for T in (32,128):c.write(w/("small.chart"+str(T)),T)
rows=(w/"small.sample").read_bytes().splitlines()
rng=random.Random(20261223); ids=list(range(len(rows)));rng.shuffle(ids)
with (w/"wave-atoms.txt").open("w") as f:
 for i in ids[:4000]:
    z=list(map(int,rows[i].split()))
    if not z:continue
    # Pick one boundary cell from a deterministic pseudo-random run.
    k=rng.randrange(len(z)//2); a,b=z[2*k:2*k+2]
    j=rng.choice((a,b-1))
    print(i,j,j+1,file=f)
