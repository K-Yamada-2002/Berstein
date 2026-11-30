"""Independent finite graph audit: accompany certificates with actual modal traces."""
import json,sys
from itertools import product
from pathlib import Path
A,B=[json.loads(Path(p+'.json').read_text()) for p in sys.argv[1:]]
N=len(A['geometry'])
assert A['ext']==B['ext'] and A['geometry']==B['geometry']
modes=[set(w) for w in A['modes']]
ambient=set(A['ambient'])
index={tuple(w):i for i,w in enumerate(A['geometry'])}
def paths(start,u,dst):
 rec=[]
 for flip in product((0,1),repeat=len(u)):
  m,s,p=start
  for digit,f in zip(u,flip):
   w=s+digit
   if w in modes[m] or w in ambient:break
   m,s,p=m^f,w[-2:],p^1
   if (m,s,p) not in index:break
  else:
   if [m,s,p]==dst:rec.append(flip)
 return rec
count=0;fused=0;new=0;old=0
for i,(a,b) in enumerate(zip(A['details'],B['details'])):
 for j,(t,u) in enumerate(zip(a['dest'],b['dest'])):
  w,flip=A['ext'][j]
  st=A['geometry'][i]
  expected=[st[0]^flip,(st[1]+w)[-2:],(st[2]+len(w))%2]
  ways=paths(st,w,expected) if tuple(expected) in index else []
  assert bool(ways)==(u is not None)
  if t is not None:assert u==t;old+=1
  if u is not None:
   assert A['geometry'][u]==expected
   fused+=any(any(z[:-1]) for z in ways)
   new+=t is None
   count+=1
C=[s for s in index if s[2]==0]
suffix_by_mode=[{s for m,s,p in C if m==i} for i in (0,1)]
assert suffix_by_mode[0]==suffix_by_mode[1]
live=suffix_by_mode[0]
live_edges={(s,d) for s in live for d in '123' if s+d not in ambient}
assert all((s+d)[-2:] in live and ((s+d not in modes[0]) or (s+d not in modes[1])) for s,d in live_edges)
print(json.dumps(dict(old=old,new=new,total=count,possible_internal_switch=fused,common_live=sorted(live),ambient_outgoing=len(live_edges),proof_interval=False)))
