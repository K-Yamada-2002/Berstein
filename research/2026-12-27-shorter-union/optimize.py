"""Find minimal symmetric extensions of L10 using exact compact DP.
Never infer cap from a maximizer alone; independent literal replay required."""
from pathlib import Path
import json,sys,itertools
from fractions import Fraction as F
src=Path(sys.argv[1]).resolve();sys.path.insert(0,str(src/'2026-12-26-low-union-guards'))
from grow import build,bound,reduce,Q,hub_ok,length_words
here=Path(__file__).parent
base=tuple(json.load(open(here/'L10.json'))['bans'])
full=tuple(json.load(open(src/'2026-12-26-hazel-union-r11/union.json'))['bans'])
assert set(base)<=set(full)
extra=sorted(set(full)-set(base)); groups=[tuple(sorted({w,w[::-1]}))for w in extra if w<=w[::-1]]
print('base',len(base),'extras',len(extra),'reversal groups',len(groups),flush=True)
cache={}
def T(mask):
 if mask not in cache:
  b=reduce(base+tuple(w for i,g in enumerate(groups)if mask>>i&1 for w in g))
  S,E,G=build(b);val=bound(E,G);cache[mask]=(val,len(S),hub_ok(S,E,G),b)
 return cache[mask]
targets=[F('4.31170'),F('4.31175'),F('4.31179'),F('4.31180')]
out=[]
for cap in targets:
 good=lambda m:T(m)[0]*cap.denominator<Q*cap.numerator and T(m)[2]
 whole=(1<<len(groups))-1;assert good(whole)
 m=whole
 # Best removal path (largest estimated state improvement, then cap),
 # followed by exhaustive all smaller cardinalities if affordable.
 while True:
  p=[m^(1<<i) for i in range(len(groups))if m>>i&1 and good(m^(1<<i))]
  if not p:break
  m=min(p,key=lambda x:(T(x)[1],T(x)[0],x))
 # Exact enumeration of all masks of cardinality <= greedy optimum.
 k=m.bit_count();valid=[]
 for size in range(k+1):
  for inds in itertools.combinations(range(len(groups)),size):
   z=sum(1<<i for i in inds)
   if good(z):valid.append(z)
  if valid:break
 m=min(valid,key=lambda z:(T(z)[1],T(z)[0],z))
 val,n,hub,b=T(m);r=dict(cap=str(cap),mask=m,groups=[groups[i]for i in range(len(groups))if m>>i&1],bans=b,upper=str(F(val,Q)),states=n,min_group_count=m.bit_count(),same_cardinality=len(valid),tested=len(cache),hub=hub)
 out.append(r);(here/'optimized.json').write_text(json.dumps(out,indent=2)+'\n')
 print('target',cap,'mask',m,'groups',m.bit_count(),'states',n,'bound',float(F(val,Q)),'tested',len(cache),flush=True)
