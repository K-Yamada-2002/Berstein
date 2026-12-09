"""Complete check of the candidate endpoints, using directed decimal integer bounds and exact fractions.
Run after acquiring certificate.json. Does not import the mesh or its data.
"""
from core import *
from pathlib import Path
import sys

for c in json.loads(Path(sys.argv[1]).read_text()):
 L,H=[c[k] for k in ('left','right')]
 print(c['name'],flush=True)
 la,lb,ha,hb=map(Q,L['collar']+H['collar'])
 assert Q(18,5)<la<lb<ha<hb<Q(22,5)
 z,counts=roots(lb,ha,depth=48,cap=900)
 assert not z,(c['name'],counts)
 print('inner exhaustion',counts)
 for d,ismax in ((L,True),(H,False)):
  lo,hi=map(Q,d['collar'])
  A=d['arms']
  B=frozenset(d['bans'])
  assert B==necessary_bans(hi)
  live,counts=roots(lo,hi,depth=24,cap=3000)
  assert counts[-1]>0 and len(counts)==24
  a,b=endpoint_hull(A); assert lo<a<=b<hi
  good,ctx,states,extreme=automaton(B)
  ties=0;valid=0
  for p,q in live:
   if not good(p[::-1]+'3'+q) or ctx(p)not in states or ctx(q)not in states:continue
   e,f=extreme(ctx(p),ismax^(len(p)%2==1))
   g,h=extreme(ctx(q),ismax^(len(q)%2==1))
   Y=((p+e,f),(q+g,h));valid+=1
   if equiv(A,Y):ties+=1;continue
   z,w=endpoint_hull(Y)
   assert (w<a if ismax else b<z),(c['name'],p,q,Y,counts)
  assert ties>=1
  print('collar',dict(ismax=ismax,retained=len(live),compared=valid,ties=ties,necessary_bans=len(B)))
  prove_realization(A,a)
