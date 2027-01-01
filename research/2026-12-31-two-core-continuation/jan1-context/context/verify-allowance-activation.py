"""Exact rooted residual binding: direct core-start monitor omits the
newly activated suffix at states17/21; the corrected allowance includes
it. Check against an independent activated-pattern monitor on all states.
"""
from pathlib import Path
import json
A=json.load(open('pair-literal.json'))['edges'];G=[(1,()),(32,())];ids={v:i for i,v in enumerate(G)};E={}
cores={17:('11312112',),21:('21311231',)}
for v,(i,live) in enumerate(G):
 for d,j in enumerate(A[i],1):
  if j<0:continue
  w=tuple(sorted({s[1:]for s in live+cores.get(i,())if s[0]==str(d)}))
  if ''in w:continue
  z=(j,w)
  if z not in ids:ids[z]=len(G);G.append(z)
  E[v,d]=ids[z]
trig={i:['211312112']for i in (8,11,13,22,27,30,31,33)}
trig.update({i:['121311231']for i in (7,18,19,20)})
def step(s,d):
 i,p=s;j=A[i][d-1]
 if j<0:return None
 w=tuple(sorted({x[1:]for x in set(p).union(trig.get(i,()))if x[0]==str(d)}))
 return None if ''in w else(j,w)
F={0:(1,()),1:(32,())};q=[0,1];edges=0;changed=[]
for v in q:
 i,p=G[v];corrected=tuple(sorted(set(p+cores.get(i,()))))
 assert F[v]==(i,corrected)
 if p!=corrected:changed.append([i,p,corrected])
 for d in (1,2,3):
  u=E.get((v,d));w=step(F[v],d)
  assert (u is None)==(w is None)
  if u is None:continue
  edges+=1
  if u not in F:F[u]=w;q.append(u)
  else:assert F[u]==w
assert len(F)==len(G)==47 and edges==117
print(json.dumps(dict(vertices=len(F),edges=edges,implicit_activation_states=changed,
 scope='corrected direct residual lists equal actual activated monitor'),indent=2))
