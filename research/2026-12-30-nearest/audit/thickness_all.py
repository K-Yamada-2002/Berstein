"""Direct intact-tail thickness upper bounds in both encodings and ordinary
outer shifts. Exact arithmetic and graph construction independent of owner.
"""
from independent import blockgraph,ordinary,W,O,S
from pathlib import Path
from fractions import Fraction as F
import json
def assess(g,signed):
    letters=[(2,1),(3,1),(3,-1),(4,1),(4,-1)] if signed else [(1,1),(2,1),(3,1)]
    l,h=(224*S//1000,450*S//1000) if signed else (263*S//1000,792*S//1000)
    old=[(l,h,l,h)]*len(g)
    def f(c,z):
        d,e=letters[c]
        order=(0,1,2,3) if e==-1 else (3,2,1,0)
        r=[]
        for ix,k in enumerate(order):
            den=d*S+e*z[k]
            r.append(S*S//den if ix%2==0 else -((-S*S)//den))
        return tuple(r)
    for _ in range(70):
        rows=[[f(c,old[j]) for c,j in enumerate(r) if j>=0] for r in g]
        old=[(min(x[0] for x in row),min(x[1] for x in row),max(x[2] for x in row),max(x[3] for x in row)) for row in rows]
    bounds={}; singles={}
    rmin=F(-382,1000) if signed else F(0)
    for i,r in enumerate(g):
        child=sorted((f(c,old[j]),c,j) for c,j in enumerate(r) if j>=0)
        if len(child)==1: singles[i]=child[0][2];continue
        # A first-level gap is actual; the global hull bounds each bridge.
        best=None
        for (x,_,_),(y,_,_) in zip(child,child[1:]):
            lo_l,lo_u,hi_l,hi_u=old[i]
            a_l,a_u=x[2:];b_l,b_u=y[:2]
            assert b_l>a_u
            # P_r bridge ratios monotone in r, choose opposite endpoints.
            left=F(a_u-lo_l,b_l-a_u)*F(S+b_u,S+lo_l)
            right=F(hi_u-b_l,b_l-a_u)*(S+rmin*a_l)/(S+rmin*hi_u)
            v=min(left,right)
            best=v if best is None or v<best else best
        bounds[i]=best
    for i in singles:
        j=i;seen=set()
        while j in singles:
            assert j not in seen;seen.add(j);j=singles[j]
        bounds[i]=bounds[j]
    upper=max(bounds.values())
    return dict(states=len(g),forced_single=len(singles),states_upper_lt_1=sum(v<1 for v in bounds.values()),
                uniform_upper=str(upper),rounded_upper_6=-((-upper.numerator*10**6)//upper.denominator))
for w,o in zip(W,O):
    n=w["n"]; g=blockgraph(w["forbidden"],"ABCDE")
    for mode,graph,signed in [
        ("signed",g,True),("ordinary_image",ordinary(g),False),
        ("ordinary_outer",json.load(open(Path(__file__).with_name(f"outer-graph-{n}.json"))),False)
    ]:
        print(json.dumps(dict(n=n,mode=mode,**assess(graph,signed))),flush=True)
