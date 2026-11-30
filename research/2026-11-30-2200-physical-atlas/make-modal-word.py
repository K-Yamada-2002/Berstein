"""Add fused modal moves without accepting new digit paths."""
from pathlib import Path
import sys
source,out=sys.argv[1:]
s=Path(source).read_text()
anchor="E=[(u,0) for u in base]+[(u,1) for u in S] # identical coordinates in both comparisons"
assert s.count(anchor)==1
s=s.replace(anchor,'''E=[(u,0) for u in base]+[(u,1) for u in base if 1<=len(u)<=3]
@cache
def can_fuse(model,s,u,new):
    possible={model}; suf=s
    for d in u:
        nxt=(suf+d)[-2:]
        possible={b for a in possible if good(sources[a],suf+d) for b in (a,1-a) if nxt in live[b]}
        suf=nxt
    return new in possible
''')
anchor="switch=bool(int(sys.argv[2]))"
assert s.count(anchor)==1
s=s.replace(anchor,"switch=int(sys.argv[2]); assert switch in (0,1,2)")
anchor="if (other and not switch) or k is None or not good(sources[m],s+u):"
assert s.count(anchor)==1
s=s.replace(anchor,"if k is None or not (can_fuse(m,s,u,new) if switch==2 else good(sources[m],s+u) and (not other or switch==1 and len(u)==1)):")
s=s.replace("modes=[sorted(s) for s in sources],details=meta","modes=[sorted(s) for s in sources],details=meta,stage=switch")
Path(out).write_text(s)
