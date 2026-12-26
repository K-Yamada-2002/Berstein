"""Independent literal de Bruijn replay of the symmetric L11 envelope."""
from pathlib import Path
import sys,json
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-26-low-union-guards'))
from audit_literal import graph,distances,integer_cap,compare
r=json.load(open(Path(__file__).resolve().parent/'union.json'));B=r['sources'];C=r['bans'];L=11
# Literal words on live paths, not compact generator's state subsets.
def words(b,L):
 W,E,G=graph(b)
 if L<=len(W[0]):return {w[-L:]for w in W}
 paths={(i,w)for i,w in enumerate(W)}
 for _ in range(L-len(W[0])):paths={(j,w+str(d))for i,w in paths for d,j in E[i]}
 return {w for _,w in paths}
U=set.union(*(words(b,L)for b in B));Z=['']
for _ in range(L):Z=[w+d for w in Z for d in '123' if not any((w+d).endswith(c)for c in C)]
assert set(Z)==U
W,E,G=graph(C);hub=W.index('2'*len(W[0]));out,_=distances(E,hub);back,_=distances(G,hub);assert len(out)==len(back)==len(W)
cap=integer_cap(W,E,G);assert F(cap['upper'])<F('4.311667731')
rec=[]
for i,b in enumerate(B):
 a=compare(b,C,'source'+str(i),'union');z=compare(C,b,'union','source'+str(i));assert a['included']and not z['included'];rec.extend((a,z))
print(json.dumps(dict(bans=C,words=L,distinct=len(U),literal_states=len(W),max_out=max(out.values()),max_back=max(back.values()),cap=cap,inclusions=rec),indent=2))
