import sys,json,itertools,time
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
src=Path(sys.argv[1]).resolve();sys.path.insert(0,str(src/'2026-12-26-low-union-guards'))
from grow import build,bound,reduce,Q,hub_ok,length_words
base=tuple(json.load(open(Path(sys.argv[2])))['bans'])
target=F('4.31178');out=Path(__file__).parent
@lru_cache(None)
def T(bans):
 S,R,G=build(bans)
 val=bound(R,G)
 hub=hub_ok(S,R,G)
 return val,len(S),length_words(R,10),hub
def good(t):return t[0]*target.denominator<Q*target.numerator and t[3]
def groups(bs):return [set([w,w[::-1]])for w in bs if w<=w[::-1]]
def descent(bs):
 bs=reduce(bs);t=T(bs);assert good(t)
 log=[]
 while True:
  pool=[]
  for g in groups(bs):
   if '2222' in g:continue
   b=reduce(set(bs)-g);v=T(b)
   if good(v):pool.append((v[2],-v[1],-len(b),-v[0],b,sorted(g),v))
  if not pool:break
  z=max(pool);bs=z[4];log.append(z[5])
 return dict(bans=bs,cap=str(F(T(bs)[0],Q)),states=T(bs)[1],words10=T(bs)[2],removed=log)
# Original maximality. Shorter constraints reduce many existing bans,
# but we allow compensating removal of now-redundant old groups.
candidates=[]
for k in range(3,7):
 for w in map(''.join,itertools.product('123',repeat=k)):
  if w>w[::-1]or '3'not in w or any(b in w for b in base):continue
  z=reduce(base+(w,w[::-1]))
  drop=len(base)+len({w,w[::-1]})-len(z)
  if drop<1:continue
  v=T(z)
  if good(v):candidates.append((drop,v[2],-v[1],-len(w),w,z))
# Distinct top candidates by length and compression score.
chosen=[]
for k in range(3,7):
 chosen+=sorted([x for x in candidates if len(x[4])==k],reverse=True)[:8]
records=[];start=time.monotonic()
for i,(w,bs) in enumerate([('none',base)]+[(x[4],x[5])for x in chosen]):
 r=descent(bs);r['added']=w;records.append(r)
 (out/'results.json').write_text(json.dumps(records,indent=2)+'\n')
 print(i,w,len(r['bans']),r['states'],r['words10'],float(F(r['cap'])),len(r['removed']),'cache',T.cache_info().currsize,'s',time.monotonic()-start,flush=True)
