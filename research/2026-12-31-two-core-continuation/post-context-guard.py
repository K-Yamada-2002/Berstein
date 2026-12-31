"""Test whether an H2 guard needs each next digit after the two cores.
Each candidate is a finite rooted safety language. Guard only: no
central-cover conclusion and no transfer of full-language receipts."""
from pathlib import Path
from hashlib import sha256
import json,time
# Reuse the separately checked guard evaluator, changing only the input
# to allow a supplied per-state list of complete rejecting patterns.
src=Path('source-context-guard.py').read_text()
src=src[:src.index('R=[];start=time.monotonic()')]
a=src.index('def guard(mask):')
b=src.index(' G=[(1,()),(32,())]',a)
src=src[:a]+'def guard(trig):\n'+src[b:]
exec(src)
S=[8,11,13,22,27,33];T=[7,18,19,20]
base=[(i,'211312112')for i in S]+[(i,'121311231')for i in T]
options=[(i,w,d)for i,w in base for d in '123']
def make(omitted):
    trig=defaultdict(set)
    for i,w,d in options:
        if (i,w,d)not in omitted:trig[i].add(w+d)
    return trig
def run(omitted):
    lo,hi,n,e,best=guard(make(omitted))
    return dict(omitted=[list(x)for x in sorted(omitted)],lo=str(lo),hi=str(hi),
                H2=cmp(lo,hi,Hlo,Hhi),E11=cmp(lo,hi,Elo,Ehi),states=n,edges=e,
                best=[{'edge':[i,j],'left':p,'right':q}for _,_,i,j,p,q in best])
R=[run(set())]
assert R[0]['H2']==0
for o in options:R.append(run({o}))
ok=[o for o,r in zip(options,R[1:])if r['H2']<=0]
# Exhaust all combinations when small; monotonicity rules out any
# combination containing a single unsafe omission.
assert len(ok)<=15,('too many safe omissions',len(ok))
C=[]
for mask in range(1<<len(ok)):
    o={x for k,x in enumerate(ok)if mask>>k&1}
    C.append(run(o))
good=[r for r in C if r['H2']<=0]
sets=[frozenset(tuple(x)for x in r['omitted'])for r in good]
maximal=[r for r,o in zip(good,sets)if not any(o<p for p in sets)]
print(json.dumps(dict(base_patterns=base,elementary_tests=R,single_safe_omissions=ok,
                      combined_tests=len(C),maximal_safe_omissions=maximal,
                      scope='noncentral guard only; exact ties need algebraic evaluation'),indent=2))
