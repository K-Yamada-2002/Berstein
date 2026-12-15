"""Derive rigorous physical ratio ranges for the smallest finite test menu."""
from bisect import bisect_left, bisect_right
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import runpy

from types import SimpleNamespace
A = SimpleNamespace(**runpy.run_path(str(Path(__file__).with_name("ridge-menu.py"))))
receipt = json.loads(Path(__file__).with_name("receipt.json").read_text())
pitch = Q(509,500)
span = 512
powers = [pitch**k for k in range(-span,span+1)]

def top_left(w):
    a,b,c,d = 1,0,0,1
    for t in map(int,w):
        a,b,c,d = b,a+t*b,d,c+t*d
    return a,c

def ratio(p,x,y):
    (a,c),(b,d) = map(top_left,p)
    assert a != c*x and b != d*y
    return ((b-d*y)/(a-c*x))**2

def bins(lo,hi):
    assert powers[0]<lo<=hi<powers[-1]
    return bisect_left(powers,lo)-1-span,bisect_right(powers,hi)-1-span

def support(p,left,right,w):
    l,u=left; m,v=right; z,t=(a-3 for a in w)
    a=max(l,z-v); b=min(u,t-m)
    if a>b:return None
    # For these fixed odd prefixes ratio increases in y, decreases in x.
    # First corner is (largest x, smallest allowed y at that x).
    return ratio(p,b,max(m,z-b)),ratio(p,a,min(v,t-a))

def main():
    menu = [tuple(p) for p in receipt["surviving_menus"][0]]
    ans = []
    for p in menu:
        left,right=map(A.hull,p)
        assert tuple(map(len,p))==(7,7)
        raw = bins(ratio(p,left[1],right[0]),ratio(p,left[0],right[1]))
        pair = []
        for w in A.checks:
            q=Q(w); out=support(p,left,right,(q,q))
            if out:
                pair.append((w,bins(*out)))
        # Refine each arm four further digits beyond the selected 7-digit
        # entry. These are the same total depths as the depth-six atlas.
        boxes=[]
        for r in p:
            words=(r+''.join(s) for s in product('123',repeat=4))
            boxes.append([A.hull(w) for w in words if A.legal(w)])
        fine=[]
        for w in A.checks:
            q=Q(w); options=set()
            for l,r in product(*boxes):
                out=support(p,l,r,(q,q))
                if out:
                    i,j=bins(*out)
                    options.update(range(i,j+1))
            chart={w:b for w,b in pair}
            if options:
                i,j=chart[w]
                assert set(range(i,j+1))>=options
            allowed = p in list(map(tuple,receipt['disjoint_controls'][w]))
            assert bool(options)==allowed
            fine.append(dict(target=w,bins=sorted(options)))
        ans.append(dict(pair=p,unconditioned=raw,coarse=pair,conditioned=fine))
    print(json.dumps(ans,indent=2))
if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
