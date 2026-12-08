"""Enumerate short symmetric alphabets; root hull is not closure."""
import runpy,sys,json,itertools
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent.parent
candidates=[root/'numeric_20261207_2200/exact-bulk-dfa.py',root/'2026-12-07-2200/frontier-bulk/exact-bulk-dfa.py']
D=runpy.run_path(str(next(p for p in candidates if p.is_file())))
mk,ray,box=D['mk'],D['ray'],D['box']
def qs(a):
 return tuple(sorted(set(a)))
@cache
def graph(b): return mk(b)
def past(g,S):
 return {d:t for d in '123' if (t:=frozenset(p for p,e in g.items() if e.get(d) in S))}
@cache
def cap(B):
 g=graph(B)
 v=[tuple(3+x+y for x,y in zip(box(ray(lambda S:past(g,S),frozenset([s])),26),box(ray(g.get,t),26))) for s,e in g.items() if(t:=e.get('3')) is not None]
 return tuple(map(max,zip(*v))) if v else (F(0),F(0))
@cache
def entropy(B):
 g=graph(B);names=list(g);A=np.zeros((len(g),len(g)))
 for i,s in enumerate(names):
  for t in g[s].values():A[i,names.index(t)]+=1
 return max(abs(np.linalg.eigvals(A)),default=0.)
@cache
def roots(B,target):
 G=graph(B);F0=mk(B,False);C=[]
 for a in map(''.join,itertools.product('123',repeat=3)):
  t=''
  for x in a:
   t=F0.get(t,{}).get(x)
   if t is None: break
  if t not in G:continue
  p=[]
  for upper in (False,True):
   u,v=ray(G.get,t,not upper)
   p.append(box((a+u,v),30)[int(upper)])
  C.append((a,*p))
 return [[a,b,float(l+l2+3),float(u+u2+3)]for i,(a,l,u) in enumerate(C)for b,l2,u2 in C[i:]if l+l2+3<target<u+u2+3]
orbits=sorted({qs((w,w[::-1])) for ln in (2,3) for w in map(''.join,itertools.product('123',repeat=ln)) if '3'in w})
options=set()
for m in (1,2,3):
 for c in itertools.combinations(orbits,m):
  B=qs(itertools.chain(*c))
  if len(B)>4 or any(x!=y and x in y for x,y in itertools.product(B,repeat=2)):continue
  options.add(B)
for p in sys.argv[1:]:
 q=F(p);R=[]
 for b in sorted(options):
  lo,hi=cap(b)
  if F(3)<hi<q:
   Q=roots(b,q)
   if Q:R.append(dict(bans=b,bound=[str(lo),str(hi)],rho=float(entropy(b)),root_hulls=Q))
 R.sort(key=lambda r:(-r['rho'],len(r['bans']),r['bans']))
 print(json.dumps(dict(target=p,sets=len(options),candidates=len(R),ranked=R)),flush=True)
