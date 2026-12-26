import json,sys
from pathlib import Path
p=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(p/'repo/research/2026-12-25-revisable/branch'))
from active import Controller
c=Controller(p/'rank127/state/chart',json.load(open(p/'rank127/branch/layers.json')))
lim=c.width_bounds()
with open(p/'data19/branch-width-limits.tsv','w') as f:
 for (t,b),d in sorted(lim.items()):
  for (i,w),h in sorted(d.items()):
   print(t,b,i,''.join(map(str,w)),h.numerator,h.denominator,file=f)
print(sum(map(len,lim.values())))
