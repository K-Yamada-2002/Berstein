"""Replace two broad bans with necessary one-neighbour contextual exclusions."""
from itertools import product
from pathlib import Path
import json,sys
w='1113121';old=(w,w[::-1])
leaf=json.loads(Path(sys.argv[1]).read_text())
canon=lambda x:min(x,x[::-1])
full=sorted({canon(a+w+b) for a,b in product('123',repeat=2)})
def choices(s):
    return tuple(t for t in full if t in s or t[::-1] in s)
requirements=set(choices(s) for s,_ in leaf)
assert () not in requirements
forced=sorted({t[0] for t in requirements if len(t)==1})
assert len(forced)==8 and all(set(t)&set(forced) for t in requirements)
rules=['1313','3131','21312',*forced,*[s[::-1] for s in forced]]
out=full.copy()
for p in forced:out.remove(p)
(t,)=out
assert any(b in t for b in old)
# Concrete two-sided extension: add periodic 2s on both sides.
assert all(b not in '2'*9+t+'2'*9 for b in rules)
print(','.join(rules))
print(t)
