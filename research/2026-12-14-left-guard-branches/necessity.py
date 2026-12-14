"""Witness guard failure after removing one reversal group from a fixed list."""
import argparse
from fractions import Fraction as Q
from collections import deque
import json
from importlib.machinery import SourceFileLoader
g=SourceFileLoader("g","front-guard.py").load_module()

def witness(bans, ceiling, radius):
    legal=lambda w:not any(b in w for b in bans)
    prefixes={w[:i] for w in bans for i in range(len(w))}
    def pad(w):
        depth=max(map(len,bans),default=1)
        tail="2"*depth
        q=deque([(w,'')]);seen=set()
        while q:
            a,h=q.popleft()
            state=max((t for t in prefixes|{''} if a.endswith(t)),key=len)
            if state in seen:continue
            seen.add(state)
            if legal(a+tail):return h
            for d in "123":
                if legal(a+d):q.append((a+d,h+d))
        return None
    g.COMMON=sorted(bans)
    g.box.cache_clear()
    # Duplicate a current ban as the optional extra; it is only a set member.
    if not bans: raise ValueError("need at least one ban")
    r=g.calc(next(iter(sorted(bans))),radius,ceiling)
    assert r["ordinary"]["leading_leaf_found"]
    u,v=r["ordinary"]["max_window"]
    assert legal(u[::-1]+"3"+v)
    a,b=pad(u),pad(v)
    assert a is not None and b is not None
    assert legal((u+a+"2"*25)[::-1]+"3"+v+b+"2"*25)
    lo=3+g.box(u)[0]+g.box(v)[0]
    assert lo>ceiling,(lo,ceiling)
    return {"u":u,"v":v,"left_pad":a,"right_pad":b,"height_lower":str(lo),
            "height_lower_approx":float(lo)}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("bans")
    p.add_argument("ceiling",type=Q)
    p.add_argument("--radius",default=18,type=int)
    o=p.parse_args()
    B=set(o.bans.split(","))
    for w in sorted({min(w,w[::-1]) for w in B}):
        cut={w,w[::-1]}
        print(json.dumps({"deleted":sorted(cut),**witness(B-cut,o.ceiling,o.radius)}))
