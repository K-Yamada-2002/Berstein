"""Verify one-sided arm pads; a long all-2 gap prevents seeing both
directional zones inside any local guard window."""
from collections import deque
import json,sys
B=sys.argv[1].split(','); R=int(sys.argv[2])
legal=lambda s:all(w not in s for w in B)
prefix=sorted({x[:i]for x in B for i in range(len(x)) if legal(x[:i])},key=lambda w:(-len(w),w))
state=lambda w:next(q for q in prefix if w.endswith(q))
sep='2'*(2*R+max(map(len,B)))
assert legal(sep)
pads={}
for s in prefix:
 Q=deque([(s,'')]);seen={s}
 while Q:
  p,v=Q.popleft()
  if legal(p+sep):pads[s]=v;break
  for d in '123':
   if legal(p+d) and (u:=state(p+d))not in seen:
    seen.add(u);Q.append((u,v+d))
 else:raise ValueError(s)
# Verify chosen padding also fits any further run of 2s. Since all bans
# contain a non-2, a new hit cannot be created farther along pure 2s.
assert all(set(w)!={'2'}for w in B)
assert all(legal(s+p+sep)for s,p in pads.items())
print(json.dumps(dict(bans=B,safe_outward_contexts=len(pads),separator=sep,guard_radius=R,pads=pads),indent=2))
