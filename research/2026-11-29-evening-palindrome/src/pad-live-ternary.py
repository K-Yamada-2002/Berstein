"""Find explicit bridges from every live outward suffix to an all-2 separator."""
from pathlib import Path
from collections import deque
from itertools import product
import json
m=json.loads(Path("candidate.json").read_text())
bans=m["forbidden"]; N=max(map(len,bans))
states=m["live_contexts"]
pref={b[:i] for b in bans for i in range(len(b))}
assert sorted(b[::-1] for b in bans)==sorted(bans)
def good(w):return not any(b in w for b in bans)
def state(w):return max((p for p in pref if w.endswith(p)),key=len)
def pad(s):
    todo=deque([(s,'')]);visited={s}
    while todo:
        c,w=todo.popleft()
        if good(c+'2'*N):return w
        for d in '123': # All legal padding digits; guard must cover any new 3.
            if good(c+d):
                a=state(c+d)
                if a not in visited:
                    visited.add(a);todo.append((a,w+d))
    raise RuntimeError(s)
P={s:pad(s) for s in states}
for a,b in product(states,repeat=2):
    w=a+P[a]+'2'*N+P[b][::-1]+b[::-1]
    assert good(w)
print("live contexts",len(states),"pairs",len(states)**2,
      "pad counts",{w:list(P.values()).count(w)for w in sorted(set(P.values()))},"separator",N)
Path("padding-map.json").write_text(json.dumps(P,indent=2)+"\n")
