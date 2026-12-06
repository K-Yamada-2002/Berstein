"""Replay chosen actual gaps independently via exact Fraction continued fractions."""
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
import json,sys
bounds=list(map(Q,('3/4','71/1000','2/125','4/125','71/1000','311/1000')))
seq=[json.loads(s)for s in Path(sys.argv[1]).read_text().splitlines()]
assert len(seq)==len(bounds)
for rec,goal in zip(seq,bounds,strict=True):
 B=rec['bans'];q=rec['c']
 legal=lambda w:all(s not in w for s in B)
 prefixes={s[:i]for s in B for i in range(len(s))}|{''}
 ctx=lambda w:max((s for s in prefixes if w.endswith(s)),key=len)
 nodes={s for s in prefixes if legal(s)}
 def child(s,d):return ctx(s+d) if legal(s+d) else None
 while True:
  attain={s for s in nodes if any(child(s,d) in nodes for d in '123')}
  if attain==nodes:break
  nodes=attain
 routes=dict(rec['routes']);assert set(routes)==nodes
 assert all(legal(s+w) and ctx(s+w)==q for s,w in routes.items())
 def ext(s,maximum):
  # Digit ordering from disjoint cylinder images, which reverse parity.
  w=''
  order=['123','321']
  for i in range(56):
   d=next(d for d in order[(i+(not maximum))%2] if child(s,d) in nodes)
   w+=d
   s=child(s,d)
  return w
 J=(Q(1,4),Q(4,5))
 def cf(w,a):
  for d in w[::-1]:a=1/(int(d)+a)
  return a
 def hull(w):return tuple(sorted(cf(w,z)for z in J))
 assert all(J[0]<=hull(d)[0]<=hull(d)[1]<=J[1] for d in '123')
 assert hull('3')[1]<hull('2')[0]<hull('2')[1]<hull('1')[0]
 def size(u,s,maxim):
  c=ctx(s+u); direction=(bool(maxim)^bool(len(u)%2));return hull(u+ext(c,direction))
 def gap(info):
  root,d,e=info;s=ctx(q+root);assert legal(q+root) and s in nodes
  order=[x for x in ('321' if len(root)%2==0 else '123') if child(s,x) in nodes]
  j=order.index(d);assert order[j+1]==e
  return size(root+d,q,True),size(root+e,q,False)
 A,Bi=gap(rec['first']);C,E=gap(rec['second'])
 assert A[1]<Bi[0]<=Bi[1]<C[0]<=C[1]<E[0]
 # Exact bounds over every continued-fraction Möbius shape 0<=r<=1.
 top=C[1]-Bi[0]
 left=top/(Bi[0]-A[1])
 right=top/(E[0]-C[1])*(1+E[1])/(1+Bi[0])
 bound=max(left,right);assert bound<goal
 print(json.dumps(dict(bans=B,c=q,bound=str(goal),approx=float(bound),prefixes_checked=len(routes))))
