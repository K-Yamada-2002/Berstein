"""Independent full-word binary-rational cylinder replay.
No automaton, chart, endpoint iteration, ratio or rank data. The full
continued-fraction cylinder [w+[1/4,4/5]] contains every legal infinite
continuation. At each step test literal forbidden substrings directly."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import json
root=Path(__file__).resolve().parent
data=json.load(open(root/'language.json'))
bans=tuple(sorted(set(data['bans']+data['extra'])))
assert len(bans)==33
left_root='1231';left_parent='123122113331321';right='111111231222312113'
I=F('4.31161631615486877496')-3,F('4.31161631615486877504')-3
def legal(w):return not any(u in w for u in bans)
@lru_cache(None)
def hull(w):
    a,b=F(1,4),F(4,5)
    for d in map(int,w[::-1]):
        a,b=1/(d+b),1/(d+a)
    return a,b
def exclude(left):
    assert legal(left) and legal(right)
    stack=[(left,right,0)];nodes=pruned=depth=0;gap=None;trace=sha256()
    while stack:
        x,y,k=stack.pop();nodes+=1;depth=max(depth,k)
        assert nodes<=300000 and k<=150
        a,b=hull(x);c,d=hull(y)
        # Cartesian sum of outer closed hulls encloses the entire rectangle.
        L,H=a+c,b+d
        trace.update(repr((x,y,k,L,H)).encode())
        if H<I[0] or I[1]<L:
            pruned+=1;m=max(I[0]-H,L-I[1]);gap=m if gap is None else min(gap,m)
            continue
        # Compare exact continuant denominators (not hull widths, which
        # the primary monitor algorithm uses). Split the less-shrunk arm.
        def denominator(w):
            p,q=0,1
            for d in map(int,w):p,q=q,d*q+p
            return q
        swap=denominator(x)>denominator(y)
        for z in '123':
            if swap:
                w=y+z
                if legal(w):stack.append((x,w,k+1))
            else:
                w=x+z
                if legal(w):stack.append((w,y,k+1))
    assert gap is not None and gap>0
    return dict(left=left,right=right,nodes=nodes,pruned=pruned,max_depth=depth,absolute_margin=str(gap),trace_sha256=trace.hexdigest())
print(json.dumps(dict(target_interval=['4.31161631615486877496','4.31161631615486877504'],
 fixed_parent=exclude(left_parent),free_left_root=exclude(left_root)),indent=2))
