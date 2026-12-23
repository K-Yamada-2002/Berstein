"""Refine only heights; leave the sampled candidate's geometric bands intact."""
from pathlib import Path
import sys
p=Path(sys.argv[1]); out=Path(sys.argv[2]); f=int(sys.argv[3])
assert f>=1
out.mkdir(parents=True,exist_ok=False)
with (p/'chart').open() as g, (out/'chart').open('w') as h:
    first=list(map(int,g.readline().split()))
    first[2]*=f
    print(*first,file=h)
    for line in g:h.write(line)
with (p/'rows').open() as g, (out/'rows').open('w') as h:
    for line in g:print(*(f*int(z) for z in line.split()),file=h)
