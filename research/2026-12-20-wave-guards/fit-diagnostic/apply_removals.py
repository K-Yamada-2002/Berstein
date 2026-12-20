"""Rebuild a speculative mask after a recorded trajectory of rejected atoms."""
from pathlib import Path
from collections import defaultdict
import sys
original,events,target=map(Path,sys.argv[1:4])
removed=defaultdict(set)
for q in events.read_text().splitlines():
    row,a=map(int,q.split())
    assert a not in removed[row]
    removed[row].add(a)
with original.open('rb') as f,target.open('xb') as out:
    for i,line in enumerate(f):
        bad=removed.pop(i,None)
        if bad is None:
            out.write(line)
            continue
        r=list(map(int,line.split()))
        avail={j for a,b in zip(r[::2],r[1::2]) for j in range(a,b)}
        assert bad<=avail
        bands=[]
        for j in sorted(avail-bad):
            if bands and bands[-1][1]==j:bands[-1][1]=j+1
            else:bands.append([j,j+1])
        out.write((" ".join(str(x) for b in bands for x in b)+"\n").encode())
assert not removed
