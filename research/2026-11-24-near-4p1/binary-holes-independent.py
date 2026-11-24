"""Full alphabet {1,2} and one marked 3; no reflection or forced-root filters."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from json import dumps

@lru_cache(maxsize=12000)
def box(w):
    a,b=Q(1,3),Q(3,4)
    for x in reversed(w):
        a,b=1/(int(x)+b),1/(int(x)+a)
    return a,b

certificates=[
("4.100000039451074900","4.100000039451147224",24),
("4.100000002763823805","4.100000002763830083",26),
("4.100000003942200000","4.100000003942910000",26),
]
for a,b,d in certificates:
    front=[("","")]
    lo,hi=Q(a)-3,Q(b)-3
    counts=[]
    for i in range(d):
        out=[]
        for l,r in front:
            for x,y in product('12',repeat=2):
                L,R=box(l+x),box(r+y)
                if L[0]+R[0]<=hi and L[1]+R[1]>=lo:
                    out.append((l+x,r+y))
        front=out
        counts.append(len(front))
        if not front: break
    if front: raise SystemExit("failed exhaustion")
    print(dumps(dict(target=[a,b],depth=len(counts),counts=counts)))
