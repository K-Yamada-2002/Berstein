"""Independent interval exclusion from audited necessary windows + prefix hulls."""
from pathlib import Path
from functools import cache
from fractions import Fraction as Q
from time import monotonic
import sys,json
from point_guard import hull
from audit_rational_lasso import mat
lo,hi=map(Q,sys.argv[1:3]);R=int(sys.argv[4])if len(sys.argv)>4 else 250000
assert Q(43,12)<lo<=hi<Q(22,5)
bad=[]
for w in Path(sys.argv[3]).read_text().split():
    if any(d=='3' and 3+hull(w[:i][::-1])[0]+hull(w[i+1:])[0]>hi for i,d in enumerate(w)):bad.append(w)
B={k:{w for w in bad if len(w)==k} for k in {len(w) for w in bad}}
assert set(bad)=={w[::-1]for w in bad}
N=max(B)
def legal(s):
    return all(not any(s[i:i+k]in v for i in range(len(s)-k+1))for k,v in B.items())
@cache
def Qlast(w):return mat(w)[3]
@cache
def ok(p,q):
    # Existing branches already legal. Later extension requires only one final
    # suffix check, but this length-capped full check also works for the root.
    return legal(p[:N][::-1]+'3'+q[:N])
@cache
def side(w):
    return all(w[-k:]not in v for k,v in B.items())
l,h=lo-3,hi-3
stack=[('','')];visits=discard=depth=0
timer=monotonic()
while stack:
    p,q=stack.pop();visits+=1;depth=max(depth,len(p)+len(q))
    a,b=hull(p);c,d=hull(q)
    if b+d<l or a+c>h:discard+=1;continue
    if visits>=R or len(p)+len(q)>=200:
        print(json.dumps(dict(status='capped-no-conclusion',kept_bans=len(bad),visits=visits,maxdepth=depth,seconds=monotonic()-timer)));break
    if Qlast(p)<=Qlast(q):
        for z in '123':
            if side(p+z)and ok((p+z)[:N],q[:N]):stack.append((p+z,q))
    else:
        for z in '123':
            if side(q+z)and ok(p[:N],(q+z)[:N]):stack.append((p,q+z))
else:
    print(json.dumps(dict(status='classical-exclusion',interval=[str(lo),str(hi)],kept_bans=len(bad),visits=visits,hull_rejects=discard,maxdepth=depth,seconds=monotonic()-timer)))
