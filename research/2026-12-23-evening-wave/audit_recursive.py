"""Independent proof check for exhaustive recurrent 7-word extensions.
Read only raw word graphs and fixed receipts. Enumerate excursions backward;
verify that every possible child is either recorded or contains a verified
negative witness. All arithmetic is exact rational; no discovery imported.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import sys,json
from pathlib import Path
p=Path(sys.argv[1]);base=json.loads((p.parent/'classify-wave7.json').read_text());r=json.loads(p.read_text());assert r['complete'];assert r['base']==base['base'] and F(r['target'])==F(base['target']);T=F(r['target']);k=7;n=k-1
W=set(map(''.join,product('123',repeat=k)))
E0={w for w in W if not any(b in w for b in base['base'])};assert len(E0)==1959
extra=sorted(W-E0);index={w:i for i,w in enumerate(extra)}
def mask(v):return sum(1<<index[w] for w in set(v))
def edge_set(z):return E0|{w for i,w in enumerate(extra)if z>>i&1}
seen={mask(v)for v in r['seen']};done={mask(v)for v in r['done']};assert seen==done and 0 in done and not r['queue']
neg=base['rejections']+r['additional_negative'];witnesses={mask(v['add']):v['witness']for v in neg};assert len(neg)==len(witnesses)
@lru_cache(None)
def cf(w):
 lo,hi=F(0),F(1)
 for d in map(int,w[::-1]):lo,hi=1/(d+hi),1/(d+lo)
 return lo,hi

def extend(w,C):
 for i in range(65):
  order='123' if len(w)%2==0 else '321'
  d=next(d for d in order if w[-n:]+d in C);w+=d
 return w
no_index={};minimum=F(5)
for z,(l,r0) in witnesses.items():
 C=edge_set(z);L,R=extend(l,C),extend(r0,C);w=L[::-1]+'3'+R
 assert all(w[i:i+k]in C for i in range(len(w)-k+1))
 lower=3+cf(L)[0]+cf(R)[0];assert lower>T;minimum=min(minimum,lower)
 key=(z&-z).bit_length()-1;no_index.setdefault(key,[]).append(z)
def rejected(z):
 u=z
 while u:
  key=(u&-u).bit_length()-1;u&=u-1
  if any(x&z==x for x in no_index.get(key,())):return True
 return False
# Independently enumerate backward paths in the complement of the current
# raw edge set. Interior vertices can be removed from repeated paths.
leaves=set();total=0
for ni,z in enumerate(sorted(done)):
 E=edge_set(z);assert all(w[::-1]in E for w in E);V={w[:-1]for w in E};assert V=={w[1:]for w in E}
 reverse=defaultdict(list)
 for w in W-E:reverse[w[1:]].append(w)
 paths=set()
 for v in V:
  Q=[(v,(),frozenset())]
  while Q:
   a,path,P=Q.pop()
   for w in reverse[a]:
    b=w[:-1];q=path+(w,)
    if b in V:paths.add(mask(q+tuple(w[::-1]for w in q)))
    elif b not in P:Q.append((b,q,P|{b}))
 nexts=0
 for a in paths:
  y=z|a;assert y!=z
  if y in seen:nexts+=1
  else:assert rejected(y),(z,a)
 total+=len(paths)
 if not nexts:leaves.add(z)
 if ni%100==0:print('verified states',ni,'total paths',total,file=sys.stderr,flush=True)
assert leaves=={mask(v['extra'])for v in r['leaves']}
# Prove positive safety for each leaf by complete enumeration of admissible
# windows of radius six with a central 3. Central 1/2 heights <=3.6.
safe=[]
for z in sorted(leaves):
 E=edge_set(z);V={w[:-1]for w in E};
 for reverse in (False,True):
  reach={'2'*n}
  while True:
   more=reach|{(w[:-1]if reverse else w[1:])for w in E if (w[1:]if reverse else w[:-1])in reach}
   if more==reach:break
   reach=more
  assert reach==V
 lang=next(v['bans'] for v in r['leaves'] if mask(v['extra'])==z);assert E=={w for w in W if not any(b in w for b in lang)}
 argmax=None;upper=F(18,5);lower=F(18,5);windows=0
 @lru_cache(None)
 def tail(w):return cf(extend(w,E))
 for l in sorted(V):
  if l+'3' not in E:continue
  x=tail(l[::-1]);todo=[(l+'3','')]
  while todo:
   s,q=todo.pop()
   if len(q)==n:
    y=tail(q);a=3+x[0]+y[0];b=3+x[1]+y[1];lower=max(lower,a)
    if b>upper:upper=b;argmax=(l[::-1],q)
    windows+=1
   else:
    for d in '123':
     if s[-n:]+d in E:todo.append((s+d,q+d))
 assert lower<=upper<T
 safe.append(dict(edges=len(E),windows=windows,upper=str(upper),upper_decimal=float(upper),lower=str(lower),argmax=argmax))
print(json.dumps(dict(states=len(done),negative_witnesses=len(witnesses),minimum_negative_lower=str(minimum),all_excursions=total,leaf_count=len(leaves),leaves=safe),indent=2))
