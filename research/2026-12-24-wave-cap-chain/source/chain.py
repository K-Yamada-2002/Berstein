"""Greedy but certified-complete single-orbit relaxation chain.

For an old safe language with the original Hazel11 constraints and a
single additional reversed pair, enumerate all recurrent 2-sided
one-letter contexts of that pair in the relaxed Hazel11 graph. If each
unsafe singleton is removed and the union of all remaining contexts is
safe, monotonicity gives the unique complete maximal mask without
enumeration of all its subsets. If this condition fails, stop this
chain (the corresponding family may have multiple maximal masks).
"""
from fractions import Fraction as F
from pathlib import Path
import json,sys
import scan
from exact_cap import B1,B2
from sft_envelope import reverse
from finite_type import word_states
maxes=__import__('runpy').run_path('exact-result.py')
cut=F('4.3118997824499431300111733')
Y=next(x for x in map(json.loads,open('deeper.jsonl'))if x['type']=='max')['bans']
original=set(Y)-{x for x in Y if len(x)==13}
assert len(original)==11
old=scan.graph(original)
u=min(x for x in Y if len(x)==13)
assert all(z in Y for z in (u,u[::-1]))
def check(b):
 G=scan.graph(b);lo,hi=scan.cap(G,26)
 if lo<=cut<=hi:lo,hi=scan.cap(G,100)
 assert not lo<=cut<=hi, (lo,hi)
 return G,lo,hi,hi<cut
for step in range(1,31):
 U={u,u[::-1]};seed=original
 C=scan.context_orbits(seed,U);bad=[];good=[]
 print(json.dumps(dict(type='start',length=len(u)+2,u=u,contexts=C)),flush=True)
 for i,c in enumerate(C):
  b=scan.mk(seed,C,1<<i);G,lo,hi,safe=check(b)
  print(json.dumps(dict(type='singleton',length=len(u)+2,index=i,ctx=c,bans=b,low=str(lo),high=str(hi),safe=safe,states=len(G))),flush=True)
  (good if safe else bad).append(i)
 mask=sum(1<<i for i in good);b=scan.mk(seed,C,mask);G,lo,hi,safe=check(b)
 e=maxes['calculate'](b) if safe else None
 print(json.dumps(dict(type='max-candidate',length=len(u)+2,mask=mask,good=good,bad=bad,safe=safe,bans=b,lower=str(lo),upper=str(hi),exact=e)),flush=True)
 if len(bad)!=1 or not safe or len(b)!=13:
  print(json.dumps(dict(type='stop',reason='multiple/zero unsafe singletons or union not safe or changed number of bans',length=len(u)+2)),flush=True);break
 u=C[bad[0]];assert u in b and u[::-1]in b
