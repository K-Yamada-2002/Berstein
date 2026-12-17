"""A higher-resolution literal-q annulus probe."""
from functools import lru_cache
from fractions import Fraction as F
import json
import sys
import repair as r
from inner import Chart, G, cf, ctx, enclosed, end, legal, mul, physical, shift

Q = F('1.1458655349676919'), F('1.1458655349676920')
D = 50_000_000  # radius 2e-8

def main():
    assert enclosed(Chart(physical()[0]).golden()[1], Q)
    lo,hi = 229*r.UNIT//100000, 6*r.UNIT//1000
    assert lo < G[0]**2*hi
    @lru_cache(60000)
    def side(i,w):
        assert w.startswith('111') and legal(w)
        low = len(w[3:])%2==0
        out=[]
        for small in (low,not low):
            x=cf(w[3:],end(ctx(w),small))
            y=shift(G,x,G)
            a,b=mul(Q,y) if i else y
            out.append((a*r.UNIT//1,-(-b*r.UNIT//1)))
        return out
    def spans(p):
        return side(0,p[0]),side(1,p[1])
    near=r.near
    with open(sys.argv[1],'x') as f:
        def emit(t,root,spans,e):
            try:
                w,v=near(t,root,spans,e)
            except RuntimeError as exc:
                raise RuntimeError(f'No witness in cap at target {F(t,r.UNIT)}') from exc
            f.write(f't\t{w}\t{v}\n')
            return w,v
        r.near=emit
        for x,y in ((-hi,-lo),(lo,hi)):
            print(json.dumps(r.cover(x,y,('111','111'),spans,r.UNIT//D)),flush=True)
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    main()
