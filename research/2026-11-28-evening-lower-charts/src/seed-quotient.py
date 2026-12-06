"""Heuristically transfer a corresponding relaxed chart seed: no proof transfer."""
from pathlib import Path
import json,sys
left=Path(sys.argv[1]); right=Path(sys.argv[2]); mask=Path(sys.argv[3]).read_bytes()
a=json.loads(left.read_text());b=json.loads(right.read_text())
S=len(a['geometry']);T=len(b['geometry']);row=281*32
assert len(mask)==S*S*row
B=a['forbidden'];P={w[:k] for w in B for k in range(len(w))}
old={tuple(w):j for j,w in enumerate(a['geometry'])}
def oldstate(w):
    if any(x in w for x in B):return None
    return old.get((max((t for t in P if w.endswith(t)),key=len),len(w)%2,w[-2:]))
reps=b['prototypes']
axes=[oldstate(w) for w in reps]
blank=bytes([1])*row
acc=known=0
with open(sys.argv[4],'wb') as out:
    for i in axes:
        for j in axes:
            sl=blank
            if i is not None and j is not None:
                off=(i*S+j)*row
                sl=mask[off:off+row]
                known+=1
            out.write(sl)
            acc+=sl.count(1)
print("mapped sides",sum(i is not None for i in axes),T,"mapped geometry",known,"alive",acc)
