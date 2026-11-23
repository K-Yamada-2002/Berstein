#!/usr/bin/env python3
"""Independent transfer-matrix audit with outward integer rounding."""
from functools import lru_cache
from itertools import product
import json

D = 10**18
TARGETS = (
    ("3.94529455478969","3.94530789355693"),
    ("3.95154841984035","3.95155075743256"),
    ("3.96335649326316","3.96336143131718"),
    ("3.97038827074737","3.97040439029243"),
    ("4.06009362498763","4.06011737687346"),
    ("4.08049296860160","4.08049996235845"),
    ("4.08053081193175","4.08053081218874"),
    ("4.08062963332209","4.08062974594968"),
    ("4.08062974642648","4.08062974668443"),
)
CONTROLS = (
    ("1113311213213213211","4.08051136239518","4.08051136239521",5),
    ("2311213213211221331","4.08057606856241","4.08057606856244",6),
    ("1233122111323111"[::-1]+"3"+"2111132132111132",
     "4.08062974601945","4.08062974601947",7),
)

def require(ok, error):
    if not ok:
        raise RuntimeError(error)

def grid(s):
    a,b=s.split(".")
    require(len(b)==14 and a.isdecimal() and b.isdecimal(),"decimal grid")
    return int(a+b)*10**4

@lru_cache(maxsize=None)
def box(word):
    a,b,c,d=1,0,0,1
    for e in map(int,word):
        a,b,c,d=b,a+e*b,d,c+e*d
    ratios=((a+4*b,c+4*d),(4*a+5*b,4*c+5*d))
    return (min(D*n//m for n,m in ratios),
            max(-(-D*n//m) for n,m in ratios))

def local(word,i):
    left=box(word[:i][::-1])
    right=box(word[i+1:])
    return int(word[i])*D+left[0]+right[0],int(word[i])*D+left[1]+right[1]

def exclude(lo,hi):
    a,b=grid(lo),grid(hi)
    require(18*D//5<a<b<22*D//5,"target outside ternary reduction")
    layer={"3"}
    widths=[]
    # Canonicalize by reflection; predecessor layers remain complete
    # up to reflection since all left/right digit pairs are tested.
    for radius in range(1,23):
        nxt=set()
        for core in layer:
            for x,y in product("123",repeat=2):
                w=x+core+y
                mn,mx=local(w,radius)
                ceiling=min(b,mx)
                if max(a,mn)>ceiling:
                    continue
                if any(local(w,i)[0]>ceiling for i,n in enumerate(w)
                       if n=="3" and i!=radius):
                    continue
                nxt.add(min(w,w[::-1]))
        widths.append(len(nxt))
        if not nxt:
            return dict(lo=lo,hi=hi,depth=radius,reflection_representatives=widths)
        layer=nxt
    raise RuntimeError("survivors for "+lo)

def check_control(core,lo,hi,i):
    w="1"*45+core+"1"*45
    bounds=[local(w,j) for j,n in enumerate(w) if n=="3"]
    require(grid(lo)<max(b[0] for b in bounds) and
            max(b[1] for b in bounds)<grid(hi),"control bracket")
    require(grid(TARGETS[i][1])<grid(lo)<grid(hi)<grid(TARGETS[i+1][0]),
            "control does not separate")
    return (lo,hi)

if __name__=="__main__":
    print(json.dumps(dict(exclusions=[exclude(*t) for t in TARGETS],
                          controls=[check_control(*w) for w in CONTROLS]),indent=2))
