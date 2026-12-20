"""Independent exact exclusion for the six named wave entrances, not for L or M."""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
import sys,json
sys.path.insert(0,str(Path("research/2026-12-19-kf-obstructions").resolve()))
from language import Language
BANS='111312 12131 13121 1313 213111 21312 3131'.split()
NAMES='11211/12113 11211/12112 11211/1211111 1231/11112 1233/11112 11211/12121'.split()
lo,hi=map(F,('4.300010','4.3000118'))
lg=Language((1,2,3),[tuple(map(int,w)) for w in BANS])
@cache
def arm(w):
    return lg.hull_outer(w,26)

def root(a,b,dir):
    tovisit=[(a,b)];tested=leaves=depth=0
    while tovisit:
        u,v=tovisit.pop()
        tested+=1
        A,B=arm(u),arm(v)
        if A is None or B is None:continue
        a,b=3+A[0]+B[0],3+A[1]+B[1]
        depth=max(depth,len(u)+len(v))
        if b<lo or hi<a:
            leaves+=1
            continue
        assert len(u)+len(v)<44 and tested<200000, (u,v,a,b)
        # Compare two independent split schedules.
        left=((A[1]-A[0])>(B[1]-B[0])) if dir!=0 else len(u)<=len(v)
        if left:tovisit.extend((u+(d,),v) for d in (1,2,3))
        else:tovisit.extend((u,v+(d,)) for d in (1,2,3))
    return [tested,leaves,depth]
res={s:[root(*(tuple(map(int,t)) for t in s.split('/')),d) for d in (0,1)] for s in NAMES}
print(json.dumps(dict(window=[str(lo),str(hi)],orders=['shorter-first','strictly-wider-first'],
                      roots=res,excluded_from_six_central_sum_sets=True,
                      spectrum_gap=False),indent=2))
