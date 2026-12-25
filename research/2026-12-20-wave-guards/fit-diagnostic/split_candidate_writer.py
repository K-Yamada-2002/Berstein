"""Checkpoint a fixed number of *unconverged* ratio-partition sweeps."""
from pathlib import Path
import sys
p=Path("research/2026-12-20-width/search/discover.cpp")
s=p.read_text()
a=s.index("int refine(");b=s.index("void save_masks",a)
f=s[a:b]
assert f.count("if (changed)")==1 and f.count("return 0;")==1
f=f.replace("if (changed)","if (changed && r<rounds)").replace("return 0;","return changed ? 2 : 0;")
Path(sys.argv[1]).write_text(s[:a]+f+s[b:])
