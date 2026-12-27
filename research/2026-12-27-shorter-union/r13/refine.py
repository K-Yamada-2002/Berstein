"""Refine the two long bans or replace them by symmetric selective extensions,
while keeping the original eleven Hazel bans. Candidate discovery only."""
import sys,json,itertools
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
src=Path(sys.argv[1]).resolve();sys.path.insert(0,str(src/'2026-12-26-low-union-guards'))
from grow import build,bound,reduce,Q,hub_ok,length_words
here=Path(__file__).parent
r=json.load(open(here/'union13.json'));bs=tuple(r['bans']);long=tuple(w for w in bs if len(w)==11);base=tuple(w for w in bs if len(w)!=11)
assert len(long)==2 and long[0]==long[1][::-1] and len(base)==11
@lru_cache(None)
def T(b):
 S,E,G=build(b);v=bound(E,G);return v,len(S),length_words(E,14),hub_ok(S,E,G)
targets=[F('4.31170'),F('4.31174'),F('4.311765')]
def variants(b):
 for w in b:
  if len(w)<11 or len(w)>=13:continue
  for n in range(3):
   for ds in itertools.combinations('123',n):
    add={w+d for d in ds};add|={v[::-1]for v in add}
    yield reduce((set(b)-{w,w[::-1]})|add)
out=[]
for cap in targets:
 def good(b):
  v=T(b);return v[0]*cap.denominator<Q*cap.numerator and v[3]
 b=reduce(bs);assert good(b)
 for k in range(4):
  candidates=[a for a in set(variants(b))if good(a)and T(a)[2]>=T(b)[2]]
  if not candidates:break
  c=max(candidates,key=lambda a:(T(a)[2],-T(a)[1],-len(a),-T(a)[0],a))
  if T(c)[2]<=T(b)[2]and len(c)>=len(b):break
  b=c
 v=T(b);rec=dict(target=str(cap),bans=b,cap=str(F(v[0],Q)),states=v[1],words14=v[2],base_words14=T(bs)[2],tests=T.cache_info().currsize)
 out.append(rec);print(rec,flush=True)
 (here/'refined.json').write_text(json.dumps(out,indent=2)+'\n')
