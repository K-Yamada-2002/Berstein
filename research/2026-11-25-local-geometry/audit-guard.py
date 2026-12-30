"""Exact radius-five and seam audit for the chart-guided relaxed language."""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
from collections import deque
import json

J=(Q(2637,10000),Q(3957,5000))
W17=json.load(open("safe-rule-5-8.json"))
W9=["131","2313","3132","23121","12132","22312","21322","21323","32312"]
R={"original":("12123121231211","2123313312111"),
   "alternate":("1212312123122","2123313312121")}
def cf(w,t):
 for d in w[::-1]:t=1/(int(d)+t)
 return t
def legal(w):return all(b not in w for b in W17)
P=sorted({w[:n] for w in W17 for n in range(len(w))},key=lambda x:-len(x))
S=lambda w:next(x for x in P if w.endswith(x))
assert sorted(W17)==sorted(w[::-1] for w in W17)
assert all(legal(s) for s in P)
assert all(w in W9 or ("23121" in w or "12132" in w) for w in W17)
@lru_cache(None)
def upper(w):return max(cf(w,t) for t in J)
A=["".join(w) for w in product("123",repeat=5) if legal("".join(w))]
H=[3+upper(a)+upper(b) for a,b in product(A,repeat=2) if legal(a[::-1]+"3"+b)]
assert max(H)<Q("4.0999999")
caps={}
for s in P:
 d=deque([(s,"")]);done={s}
 while d:
  t,w=d.popleft()
  if t=="22":
   assert legal(s+w+"22222222")
   caps[s]=w;break
  for z in "123":
   u=S(t+z)
   if legal(t+z) and u not in done:done.add(u);d.append((u,w+z))
assert len(caps)==len(P)
for a,b in R.values():
 assert legal(a[-5:]) and legal(b[-5:])
 w=a[::-1]+"3"+b
 assert all(3+upper(w[:i][::-1])+upper(w[i+1:])<Q("4.095") for i,d in enumerate(w) if d=="3" and i!=len(a))
print(json.dumps(dict(bans=len(W17),contexts=len(P),offcenter_windows=len(H),max_upper=float(max(H)),
     caps=max(map(len,caps.values())),entries={k:[S(a),S(b)] for k,(a,b) in R.items()})))
# This explicit alternate-core witness needs the 23121 relaxation on
# a variable continuation (strict language gain, not an interval).
a,b=R["alternate"]
u="1212312123122321221121321"
v="21233133121212332112311"
assert u.startswith(a) and v.startswith(b)
assert all(legal(q[len(p)-7:]+"22222222") for p,q in ((a,u),(b,v)))
assert any(w in q[len(p)-4:]+"22222" for w in W9 for p,q in ((a,u),(b,v)))
d=10**38;n=41421356237309504880168872420969807856
assert (n+d)**2<2*d*d<(n+1+d)**2
T=(Q(n,d),Q(n+1,d))
lo=3+min(cf(u,t) for t in T)+min(cf(v,t) for t in T)
hi=3+max(cf(u,t) for t in T)+max(cf(v,t) for t in T)
assert Q("4.0999999998206451379378")<lo<hi<Q("4.0999999998206451379379")
z=u[::-1]+"3"+v
assert all(3+max(cf(z[:i][::-1],t) for t in T)+max(cf(z[i+1:],t) for t in T)<lo
           for i,k in enumerate(z) if i!=len(u) and k=="3")
print("Verified witness using the selective 23121 relaxation")
