"""Discovery graph: intersect exact adaptive boxes with length-six suffix bounds."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
at=" ext=['']"
assert s.count(at)==1
s=s.replace(at,''' # Length-six physical suffix refinement. All use roots of length >=6.
 suffixes={("",p) for p in live}
 for _ in range(6):
  suffixes={(w+d,ctx(state+d)) for w,state in suffixes for d in S if legal(state+d)}
 bounded={}
 for w,p in suffixes:
  bounded.setdefault((p,w[-memory:]),[]).append(outer(w[::-1],(F(0),F(1))))
 K=[k for k in K if (k[0],k[2]) in bounded]
 ix={k:i for i,k in enumerate(K)}
 for key in K:
  p,par,t=key;lo,hi=envelope(bounded[p,t])
  a,b=shape[key]=max(lo,shape[key][0]),min(hi,shape[key][1])
  assert a<=b
 for k in K:
  for u,d in eligible[k]:
   if u not in ix:continue
   a,b=outer(d,shape[u])
   assert shape[k][0]<=a<=b<=shape[k][1]
 roots=[("1221111","1113211")]
'''+at)
print(s,end="")
