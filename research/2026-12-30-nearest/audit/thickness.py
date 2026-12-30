"""Upper bounds on direct Newhouse thickness for entire regular outer tails.
A gap bounds thickness by either distance to whole hull endpoint / gap width.
No claim on robust intersections or sub-Cantor sets.
"""
from independent import O,S
from pathlib import Path
from fractions import Fraction as F
import json
def hull(g):
    old=[(263*S//1000,792*S//1000,263*S//1000,792*S//1000)]*len(g)
    def f(d,z):
        # Lower/upper min from upper/lower max, etc
        return S*S//(d*S+z[3]), -((-S*S)//(d*S+z[2])), S*S//(d*S+z[1]), -((-S*S)//(d*S+z[0]))
    for _ in range(70):
        rows=[[f(d+1,old[j]) for d,j in enumerate(r) if j>=0] for r in g]
        old=[(min(x[0] for x in row),min(x[1] for x in row),max(x[2] for x in row),max(x[3] for x in row)) for row in rows]
    return old,f
for o in O:
    g=json.load(open(Path(__file__).with_name(f"outer-graph-{o['n']}.json")))
    h,mob=hull(g); bounds={}; singles={}
    for i,r in enumerate(g):
        child=[(d+1,j,mob(d+1,h[j])) for d,j in enumerate(r) if j>=0][::-1]
        if len(child)==1: singles[i]=child[0][1];continue
        # child intervals sorted ascending. Gap left upper is a, right lower b.
        best=None
        for (_,_,x),(_,_,y) in zip(child,child[1:]):
            # min gap lower b_low-a_up; numerator upper to outer hull.
            lo_l,lo_u,hi_l,hi_u=h[i]
            a_l,a_u=x[2:];b_l,b_u=y[:2]
            assert b_l>a_u
            # For P_r gap ratio on left monotone increasing in r, right monotone decreasing.
            left=F(a_u-lo_l,b_l-a_u)*F(S+b_u,S+lo_l)
            right=F(hi_u-b_l,b_l-a_u)
            v=min(left,right)
            best=v if best is None or v<best else best
        bounds[i]=best
    assert bounds
    for i in singles:
        j=i;seen=set()
        while j in singles:
            assert j not in seen;seen.add(j);j=singles[j]
        bounds[i]=bounds[j]
    upper=max(bounds.values()); below=sum(v<1 for v in bounds.values())
    print(json.dumps(dict(n=o["n"],states=len(g),forced_single=len(singles),states_upper_lt_1=below,uniform_upper=str(upper),
                     rounded_upper_6=-((-upper.numerator*10**6)//upper.denominator)),ensure_ascii=False),flush=True)
