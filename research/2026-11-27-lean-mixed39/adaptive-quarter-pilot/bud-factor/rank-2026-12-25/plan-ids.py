"""Create a deterministic rank/row partition from the pinned first-rank input.
The Lean partition checker, not this script, checks that it is exact.
Usage: python3 plan-ids.py first-rank.txt ids/
"""
import sys
from pathlib import Path
import json

source, target = map(Path, sys.argv[1:])
target.mkdir(parents=True, exist_ok=True)
levels = {r: set() for r in range(1,14)}
for line in source.open():
    r, i, *_ = map(int,line.split())
    assert i not in levels[r]
    levels[r].add(i)
def write(path, ids):
    path.write_text("".join(f"{i}\n" for i in ids))
plan = []
for r, ids in levels.items():
    ordered = sorted(ids)
    write(target / f"rank{r:02}.ids", ordered)
    batches = [ordered[j:j+32768] for j in range(0,len(ordered),32768)]
    for j, batch in enumerate(batches):
        write(target / f"rank{r:02}-{j:03}.ids", batch)
    plan.append(dict(rank=r, rows=len(ordered), batches=len(batches)))
print(json.dumps(plan, indent=2))
