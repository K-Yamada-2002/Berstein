"""Exact check of the additional local facts needed for conditional E11 two-lattice consequence."""
import json
from fractions import Fraction as F
from collections import defaultdict,deque
from pathlib import Path
D=json.load(open('source/eleven-monitor.json'));adj=D['edges'];rules=D['rules'];trig=defaultdict(set)
for ids,before,w,after in rules:
 for i in ids:
  for a in after.split(','):trig[i].add(before+w+a)
def step(s,d):
 i,p=s;j=adj[i][d-1]
 if j<0:return None
 nxt=tuple(sorted({w[1:]for w in set(p)|trig[i] if w[0]==str(d)}))
 if ''in nxt:return None
 return j,nxt
root=(1,());o=(16,())
def follow(s,w):
 for d in w:s=step(s,int(d));assert s is not None
 return s
assert follow(root,'122')==follow(root,'1222')==o
assert step(o,2)==o
states={root,o};todo=deque(states)
while todo:
 s=todo.popleft()
 for d in(1,2):
  t=step(s,d);assert t is not None
  if t not in states:states.add(t);todo.append(t)
assert len(states)==13 and all(follow(s,'22')==o for s in states)
reserved=[tuple(map(int,r.split()))for r in Path('source/reservations.txt').read_text().splitlines()]
assert len(reserved)==len(set(reserved))==265
assert not any(16 in divmod(i//(2*419),42)for i,z in reserved)
def f(w,t):
 for d in reversed(w):t=1/(int(d)+t)
 return t
left,right=f('2222',F(0)),f('2222',F(1))
assert f('2221',F(1))<=left<right<=f('221',F(1))
# The left expression is decreasing or increasing? Rather assert BOTH extrema bracket.
assert max(f('2221',F(0)),f('2221',F(1)))<=left
assert min(f('221',F(0)),f('221',F(1)))>=right
print(json.dumps(dict(binary_states=len(states),reservations=len(reserved),touch_state16=0,bracketing=[str(max(f('2221',F(0)),f('2221',F(1)))),str(left),str(right),str(min(f('221',F(0)),f('221',F(1))))]),indent=2))
