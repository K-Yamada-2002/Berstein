"""Compare smaller local envelopes of the same four live source languages."""
from pathlib import Path
from itertools import product
import sys,json
from fractions import Fraction as F
src=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(src/'2026-12-26-low-union-guards'))
from audit_literal import graph,distances,integer_cap
r=json.load(open(src/'2026-12-26-hazel-union-r11/union.json'));B=r['sources']
def words(B,L):
 W,E,G=graph(B);s=len(W[0])
 if L<=s:return {w[-L:]for w in W}
 paths={(i,w)for i,w in enumerate(W)}
 for _ in range(L-s):paths={(j,w+str(d))for i,w in paths for d,j in E[i]}
 return {w for _,w in paths}
U=set.union(*(words(b,10)for b in B))
result=[]
for L in range(6,11):
 live={w[:L]for w in U};prev={w[:-1]for w in live};B0=[]
 for k in range(1,L+1):
  v={w[:k]for w in live}
  for w in (''.join(p)for p in product('123',repeat=k)):
   if w not in v and not any(b in w for b in B0):B0.append(w)
 assert set(B0)=={w[::-1]for w in B0}
 for s in B:
  assert all(not any(b in w for b in B0)for w in live)
 W,E,G=graph(B0);hub=W.index('2'*len(W[0]));a,_=distances(E,hub);b,_=distances(G,hub)
 cap=integer_cap(W,E,G);p=dict(L=L,bans=B0,actual_words=len(live),states=len(W),out=len(a),back=len(b),cap=cap)
 result.append(p)
 (Path(__file__).parent/f'L{L}.json').write_text(json.dumps(p,indent=2)+'\n')
 print(L,len(B0),len(W),cap['upper_float'],len(a),len(b),flush=True)
