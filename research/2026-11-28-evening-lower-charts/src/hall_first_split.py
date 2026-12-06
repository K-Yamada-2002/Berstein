"""Exact test for a Hall-style cylinder split obstruction in these tail languages.

For a legal cylinder, enclose its exact consecutive digit subcylinders.
If a selected separating gap is larger than the entire hull on either
side within that cylinder, it fails the standard sufficient Hall split
condition at this subdivision. A different dissection is not excluded.
"""
import json,runpy,sys
from fractions import Fraction as Q
from pathlib import Path
old=sys.argv[:]
sys.argv=sys.argv[:2]
g=runpy.run_path(str(Path(__file__).with_name('guard-bellman.py')))
rounds=int(old[2]) if len(old)>2 else 4
live=g['live']; box=g['boxed']; mat=g['mat']; s=g['suffix']; step=g['step']; true_minmax=g['tail']
def tr(w,x):
 a,b,c,d=mat(w);return (a*x+b)/(c*x+d)
def lr(w,d,t):
    prefix=w+d
    bot,top=true_minmax(t,len(prefix)%2==1),true_minmax(t,len(prefix)%2==0)
    # True physical endpoint enclosures for these legal cylinders.
    return [sorted(tr(prefix,x) for x in box(v)) for v in [bot,top]]
def cuts(w):
   ds=[(d,t)for d in '123' if (t:=step(s(w),d)) is not None]
   children=sorted((lr(w,d,t),d,t)for d,t in ds)
   for i,((a,u,t),(b,v,z)) in enumerate(zip(children,children[1:])):
        gl,gh=b[0][0]-a[1][1],b[0][1]-a[1][0]
        if gl<=0:continue
        (al,ah),(bl,bh)=(a[1][0]-children[0][0][0][1],a[1][1]-children[0][0][0][0]),(children[-1][0][1][0]-b[0][1],children[-1][0][1][1]-b[0][0])
        r=min(ah,bh)/gl
        yield (r,w,u,v,(gl,gh),(al,ah),(bl,bh),len(children))
W=[''];out=[]
for i in range(rounds+1):
  for w in W:out+=list(cuts(w))
  W=[w+d for w in W for d in '123' if step(s(w),d) is not None]
for r,w,u,v,gap,lu,ru,children in sorted(out)[:12]:
 print(json.dumps(dict(parent=w,children=[u,v],small_group_to_gap_upper_report=float(r),rigorously_violates=r<1,digits=children,
   gap=[str(x)for x in gap],widths=[[str(x)for x in lu],[str(x)for x in ru]])))
