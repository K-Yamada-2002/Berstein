"""Independent Fraction/continuant replay of the guarded point witnesses."""
import sys,json,hashlib
from math import isqrt
from fractions import Fraction as F
from guard_frontier import B,L,R
g=json.load(open(sys.argv[1]));y=json.load(open(sys.argv[2]))
a,b=map(F,g["window"]);n=g["bins"];B=B+g["bans"]
assert F(y['exact_range'][1])<a
D=10**42
s=isqrt(2*D*D)
assert s*s<2*D*D<(s+1)**2
def run(w,r): # continuants by left-to-right matrix products
    x,y,z,t=1,0,0,1
    for d in map(int,w):x,y,z,t=y,x+d*y,t,z+d*t
    return (x*r+y)/(z*r+t)
idx=set()
for i,l,r in g["witness"]:
    assert 0<=i<n and i not in idx
    idx.add(i)
    vals=[]
    for u,v in [(l,L),(r,R)]:
        assert u.startswith(v) and set(u)<={"1","2","3"}
        zz=u+'2'*max(map(len,B))
        assert all(w not in zz for w in B)
        vals.append(sorted(run(u,F(k-D,D)) for k in (s,s+1)))
    lo,hi=[3+sum(v[e] for v in vals) for e in (0,1)]
    assert a+(b-a)*i/n<lo<=hi<a+(b-a)*(i+1)/n
assert len(idx)==g["found"]
digest=hashlib.sha256(repr(g["witness"]).encode()).hexdigest()
print(json.dumps(dict(checked=len(idx),all_bins=len(idx)==n,witness_sha256=digest,window=g["window"],passed=True)))
