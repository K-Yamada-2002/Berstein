"""Verify soundness using explicit fractional-linear matrix products, rather than owner hull recursion."""
from fractions import Fraction as F
import json
from pathlib import Path
w=json.load(open(Path(__file__).with_name("conflicts.json")))
letters=dict(A=(2,1),B=(3,1),C=(3,-1),D=(4,1),E=(4,-1))
def wing(w,past):
    a,b,c,d=1,0,0,1
    for x in w:
        u,e=letters[x]
        # right-composition by g(x)=e/(u+x) or f(x)=1/(u+e*x)
        aa,bb,cc,dd=(0,e,1,u) if past else (0,1,e,u)
        a,b,c,d=a*aa+b*cc,a*bb+b*dd,c*aa+d*cc,c*bb+d*dd
    interval=(F(-382,1000),F(619,1000)) if past else (F(224,1000),F(45,100))
    z=[(a*x+b)/(c*x+d) for x in interval]
    return min(z),max(z)
def lower(s,i):
    d,e=letters[s[i]]
    l=wing(s[:i][::-1],True)[0]
    r=wing(s[i+1:],False)
    return d+l+(r[0] if e>0 else -r[1])
assert len(w)==len(set(w))==503
margins=[max(lower(s,i) for i in range(len(s)))-F(41,10) for s in w]
assert min(margins)>0
print("n",len(w),"minimum excess",min(margins))
# independent conflict clauses from all unique n factors; test winner hitting condition
wins=json.load(open(Path(__file__).resolve().parents[1]/"winners.json"))
for rec in wins:
    n=rec["n"]; bans=set(rec["forbidden"])
    assert all(any(b in s for b in bans) for s in w)
    initial={s for s in w if len(s)<=n}
    clauses={frozenset(s[i:i+n] for i in range(len(s)-n+1)) for s in w if len(s)>n}
    minimal=[c for c in clauses if not any(d<c for d in clauses)]
    print(n,len(initial),len(minimal))
