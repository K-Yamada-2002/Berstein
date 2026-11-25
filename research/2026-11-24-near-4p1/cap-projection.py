"""Rational safe-background SCC for exact 4.1 tail splices."""
import json
import sys
from collections import defaultdict,deque
from fractions import Fraction as F
from functools import lru_cache
import importlib.util
spec=importlib.util.spec_from_file_location('vf','verify-fiber.py')
vf=importlib.util.module_from_spec(spec);spec.loader.exec_module(vf)
R=json.load(open('necessary-complete.json'))
assert set(R)=={r[::-1] for r in R} and max(map(len,R))<=15
rad=7
U=F(40999,10000)
assert F(4099131,1000000)<U<F(41,10)

def height(w):
 assert len(w)==2*rad+1
 if w[rad]!='3':return F(int(w[rad]))+2*vf.J[1]
 return 3+vf.edge_extreme(w[:rad][::-1],False)+vf.edge_extreme(w[rad+1:],False)
@lru_cache(None)
def legal(w):
 return not any(r in w for r in R) and height(w)<U
def reachable():
 # Reversal invariance makes reverse(reach) exactly the states that
 # can reach the all-2 state.
 seed='2'*(2*rad);T={seed:None};Q=deque([seed])
 while Q:
  w=Q.popleft()
  for c in vf.D:
   v=w[1:]+c
   if v not in T and legal(w+c):T[v]=w;Q.append(v)
 return T

def projected(G):
 W=[]
 for side in (0,1):
  @lru_cache(None)
  def eps(v):
   seen={v};q=deque([v])
   while q:
    for j,d,s in G[q.popleft()]:
     if s!=side and j not in seen:seen.add(j);q.append(j)
   return seen
  @lru_cache(None)
  def emit(S):
   Z=defaultdict(set)
   for v in S:
    for j,d,s in G[v]:
     if s==side:Z[d].update(eps(j))
   return {k:frozenset(v) for k,v in Z.items()}
  X={'':frozenset(G)}
  for _ in range(2*rad):
   X={w+d:S for w,U in X.items() for d,S in emit(U).items()}
  W.append(set(X))
 return W

def main():
 assert len(sys.argv)<=2
 T=reachable()
 G=vf.chart(R)
 Z=projected(G)
 def hops(w):
  n=0
  while T[w] is not None:w=T[w];n+=1
  return n
 print('forward reachable',len(T),'reversible',sum(w[::-1] in T for w in T))
 paths={}
 expect={'21112312112111','21112312112112'}
 for X in Z:
  B={w for w in X if w[::-1] not in T or w not in T}
  print('projection',len(X),'noncap',len(B),'examples',sorted(B),
        'no_incoming',sorted(w for w in B if w not in T),'no_outgoing',sorted(w for w in B if w[::-1] not in T))
  assert len(X)==7926 and B==expect
  assert all(w[::-1] in T for w in X)
  for w in X:
   g=w[::-1];p=''
   while T[g] is not None:
    g=T[g];p+=g[0]
   assert g=='2'*14
   paths[w]=p
  print('outward cap length over every collar:',max(hops(w[::-1]) for w in X))

 if len(sys.argv)==2:
  from pathlib import Path
  Path(sys.argv[1]).write_text(json.dumps(paths,sort_keys=True))
if __name__=='__main__':main()
