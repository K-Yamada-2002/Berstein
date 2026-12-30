"""Independent rational test of the residual band at the first long third-root core."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
import json
J=(F(2637,10000),F(3957,5000))
L,U=map(F,["4.0999999998206449862","4.09999999982064518"])
A,B="12123121231211","2123313312111"
AN,BN="1212312123122","2123313312121"
X,Y="12123121231223211111111","21233133121212311112"
def eval(w,t):
    for d in w[::-1]:
        t=1/(int(d)+t)
    return t
@lru_cache(None)
def hull(w):
    return sorted(eval(w,t) for t in J)
def competitors(a,b):
    z=a[::-1]+"3"+b
    return [(z[:i][::-1],z[i+1:]) for i,d in enumerate(z) if d=="3" and i!=len(a)]
def h(a,b,k):
    return 3+hull(a)[k]+hull(b)[k]
def reject(n,high=U):
    pairs=[(A,B)]
    counts=[]
    for i in range(n):
        children=[]
        for a,b in pairs:
            x,y=hull(a),hull(b)
            children += [(a+d,b) for d in "123"] if x[1]-x[0]>=y[1]-y[0] else [(a,b+d) for d in "123"]
        pairs=[(a,b) for a,b in children if h(a,b,0)<=high and h(a,b,1)>=L
               and all(h(x,y,0)<=high for x,y in competitors(a,b))]
        counts.append(len(pairs))
    return counts
counts=reject(31)
assert counts[-1]==0 and counts[-2]==2
assert reject(31,F("4.09999999982064520"))[-1]>0, "widening negative control"
assert X.startswith(AN) and Y.startswith(BN)
assert (AN,BN)!=(A,B) and not X.startswith(A)
q=10**38; p=41421356237309504880168872420969807856
assert (p+q)**2<2*q*q<(p+q+1)**2
J2=(F(p,q),F(p+1,q))
def b2(a,b):
    [v,w],[x,y]=[sorted(eval(s,t) for t in J2) for s in (a,b)]
    return 3+v+x,3+w+y
v,w=b2(X,Y)
assert L<v<w<U and all(b2(a,b)[1]<v for a,b in competitors(X,Y))
bans=["131","2313","3132","23121","12132","22312","21322","21323","32312"]
assert not any(t in s[-5:] for s in (AN,BN) for t in bans)
assert not any(t in s[len(g)-4:]+"22222" for g,s in ((AN,X),(BN,Y)) for t in bans)
assert all(h(a,b,1)<F("4.095") for a,b in competitors(AN,BN))
print(json.dumps(dict(unrestricted_fixed_root_counts=counts,alternate_point=str(float(v)),
    point_exact_enclosure=[str(v),str(w)],full_core_peak_upper=max(float(h(a,b,1)) for a,b in competitors(AN,BN)))))
