from audit import load
from fractions import Fraction as F
import json,sys
from functools import lru_cache
cols=load('barriers-4250.json',F(17,4))
boxes=[(q,l,h,D)for r in cols for q,l,h,D in r]
@lru_cache(None)
def cf(w,z):
    for a in reversed(w):z=1/(int(a)+z)
    return z
def denom(w):
    a,b=0,1
    for d in w:a,b=b,a+int(d)*b
    return b
@lru_cache(None)
def test(lo,hi,d):
    m=min(d*d*min(s-D*s*s for s in (3+l+lo,3+h+hi)) for q,l,h,D in boxes)
    return m>F(740,1000),m
def run(maxdepth):
    terminal=[]; leaves=[]; rejected=[]; n=0
    stack=['1','2','3']
    while stack:
        w=stack.pop();n+=1
        if w[-1]!='1':
            z=cf(w,F(0)); f,m=test(z,z,denom(w))
            if not f:terminal.append(w)
        ends=sorted(cf(w,z)for z in (F(1,4),F(5,6)))
        # any non-empty finite canonical tail digits 1..3 last >=2, so min >= 1/4, max <=5/6
        f,m=test(*ends,denom(w+'2'))
        if f:rejected.append([w,str(m)]);continue
        if len(w)==maxdepth:leaves.append(w);continue
        stack.extend(w+c for c in '123')
    return dict(depth=maxdepth,nodes=n,terminals=terminal,open=leaves,rejected=rejected)
if __name__=='__main__':
    print(json.dumps(run(int(sys.argv[1]))))
