"""Generate witnesses with pinned owner's solver, then independent checker."""
from pathlib import Path
import json, sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'owner/research/2026-12-29-rational-contacts'))
from loops import ordered, split
from graphs import graph, solve
from hashlib import sha256
small="131 2132 2312 2313 3132".split()
edges,o=graph(small)
for m in range(1,15):
    sha=sha256()
    for h in ordered(m):
        status,n,pair=solve(h,edges,o,20000,branch=True)
        assert status=="pair"
        sha.update(bytes(4+x for w in pair for x in w+[0]))
        print(json.dumps(dict(m=m,M=h,words=[["".join(map(str,p)) for p in split(w)] for w in pair])),flush=True)
    print(m,sha.hexdigest(),file=sys.stderr)
