"""Independent raw-language rational exclusion of a fixed root height range.
No Chart states or rounded extremal data are used. Only the set of tails
after the two fixed finite words is excluded, not M or L.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json,sys
p=Path(sys.argv[1]);L,R=sys.argv[2:4];a,b=map(F,sys.argv[4:6]);assert a<b
B=tuple((p/'bans').read_text().split())
def legal(w):return not any(v in w for v in B)
assert legal(L)and legal(R)
def children(w):return [w+d for d in '123'if legal(w+d)]
def cf_box(w):
    # Matrix for the finite word, arbitrary exact residual in [0,1].
    p,r,q,s=0,1,1,0
    for x in w:p,r,q,s=int(x)*p+r,p,int(x)*q+s,q
    return tuple(sorted((F(p,q),F(p+r,q+s))))
@lru_cache(maxsize=50000)
def hull(w):
    ends=[]
    for low in (True,False):
        u=w
        # Even prefix length reverses the next digit's comparison;
        # next digit small => larger next tail. Finite extrema of this
        # greedy outer scheme safely bound every admissible continuation.
        for _ in range(48):
            c=children(u);assert c
            choose_max=(len(u)%2==0)==low
            u=max(c)if choose_max else min(c)
        ends.append(cf_box(u))
    return ends[0][0],ends[1][1]
stack=[(L,R)];visits=0;depth=0;left=F(0);right=F(6)
while stack:
    x,y=stack.pop();visits+=1;depth=max(depth,len(x)+len(y)-len(L)-len(R))
    l,h=hull(x);u,v=hull(y);lo,hi=3+l+u,3+h+v
    if hi<a:left=max(left,hi);continue
    if lo>b:right=min(right,lo);continue
    if visits>100000 or depth>48:
        print(json.dumps(dict(excluded=False,visits=visits,max_extra_digits=depth,root=[L,R],bans=B,target=[str(a),str(b)])));sys.exit(2)
    c=[(t,y)for t in children(x)]if h-l>=v-u else [(x,t)for t in children(y)]
    stack.extend(c)
assert left<a<b<right
print(json.dumps(dict(excluded=True,visits=visits,max_extra_digits=depth,root=[L,R],bans=B,target=[str(a),str(b)],gap=[str(left),str(right)]),indent=2))
