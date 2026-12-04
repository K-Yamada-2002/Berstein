"""Exact proof-language comparison, not chart-index rewriting."""
from itertools import product
from collections import deque
import json
alphabet='123'
base=('1313','21312','311131213','312131113','3131','131212131')
def norm(B):
 B=set(B);return tuple(sorted(w for w in B if all(z==w or z not in w for z in B)))
def automaton(B):
 P={w[:i]for w in B for i in range(len(w))}
 def ok(w):return all(z not in w for z in B)
 suf=lambda w:max((u for u in P if w.endswith(u)),key=len)
 todo=[''];states={''};E={}
 for w in todo:
  E[w]=tuple(suf(w+d) if ok(w+d)else None for d in alphabet)
  for t in E[w]:
   if t is not None and t not in states:states.add(t);todo.append(t)
 E[None]=(None,)*3
 classes={q:0 if q is None else 1 for q in E}
 previous=0
 while previous!=len(set(classes.values())):
  previous=len(set(classes.values()))
  key={};world={}
  for p in (None,*sorted(states)):
   label=(classes[p],*[classes[t]for t in E[p]])
   world[p]=key.setdefault(label,len(key))
  classes=world
 blocks=len(set(classes.values()))-1
 pads={q:('' if ok(q+'2'*9)else '1') for q in states}
 for u,v in product(states,repeat=2):
  assert ok(u+pads[u]+'2'*9+pads[v][::-1]+v[::-1])
 return suf,E,dict(states=len(states),future_languages=blocks,padded_pairs=len(states)**2,padded=sorted(k for k,v in pads.items()if v))
def equivalent(old):
 a,A,P=automaton(old)
 new=norm(old); b,B,Q=automaton(new)
 for w,x in A.items():
  if w is None:continue
  v=b(w)
  assert tuple(b(d)if d is not None else None for d in x)==B[v]
 assert P['future_languages']==Q['future_languages']
 return dict(old=old,normalized=new,old_stats=P,normalized_stats=Q)
print(json.dumps(dict(R7=equivalent(base+('3121213',)),X5=equivalent(base+('12121',))),indent=2))
