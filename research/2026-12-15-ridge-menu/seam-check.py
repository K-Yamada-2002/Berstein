"""Verify two exclusions inside the corresponding scheduled branch, not in M or L."""
from fractions import Fraction as Q
from pathlib import Path
import json
import runpy

here = Path(__file__).resolve().parent
a = runpy.run_path(str(here/"ridge-menu.py"))
schedule=json.loads((here/"receipt.json").read_text())["outer_seed_schedule"]
grid=2**59
cases=((2503848877766765371,2503848877768989491),
       (2503976633488554596,2503976634536989101))

def raw(w):
    lo,hi=Q(1,4),Q(4,5)
    for d in reversed(w):lo,hi=1/(int(d)+hi),1/(int(d)+lo)
    return lo,hi

def count(pair,window,cutoff=17):
    pending=[tuple(pair)]; visited=0; survivors=0
    while pending:
        u,v=pending.pop()
        visited+=1
        x=a['hull'](u) if len(u)==cutoff else raw(u)
        y=a['hull'](v) if len(v)==cutoff else raw(v)
        if 3+x[0]+y[0]>window[1] or 3+x[1]+y[1]<window[0]:continue
        if len(u)==len(v)==cutoff:
            survivors+=1
            continue
        left=len(v)==cutoff or (len(u)<cutoff and x[1]-x[0]>=y[1]-y[0])
        for d in "123":
            e,f=(u+d,v) if left else (u,v+d)
            if a['legal'](e) and a['legal'](f):pending.append((e,f))
    return visited,survivors
def main():
    a['verify_language']()
    out=[]
    for i,(l,h) in enumerate(cases):
        o=schedule[i];p=o['pair'];w=Q(l+1,grid),Q(h-1,grid)
        assert Q(o['lo'])<w[0]<w[1]<Q(o['hi'])
        visits,leaves=count(p,w)
        assert leaves==0
        out.append(dict(pair=p,strictly_inside_schedule=True,
                        closed_excluded_interval=list(map(str,w)),
                        visits=visits,surviving_rectangles=leaves))
    print(json.dumps(out,indent=2))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
