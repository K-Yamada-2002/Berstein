"""Physical bands and guards. Last symbols of the two input words may change."""
from fractions import Fraction as F
import sys
from return_map import HERE, Return, adj, forms, multiply, orient, raw

sys.path.insert(0, str(HERE.parent / "2026-12-28-projective"))
from cover import height, lc
from roots import BASE, background, competitors
sys.path.pop(0)


def valid(t,x):
    i = t.state(x)
    if i < 0:
        return False
    _,_,r,s = raw(x)
    u,v = t.shapes[i]
    return u < F(r,s) < v


def intervals(t,x,y,lo=F(4),hi=F(5)):
    i,j = t.state(x),t.state(y)
    a,b = x[:-t.memory],y[:-t.memory]
    if not a or not b or not valid(t,a) or not valid(t,b):
        return
    if min(i,j)<0:
        return
    u,v = (-1)**len(x),(-1)**len(y)
    r = multiply(raw(x),adj(t.charts[i]))
    s = orient(multiply(raw(y),adj(t.charts[j])),1,u*v)
    assert min(2*r[3]-abs(r[2]),2*s[3]-abs(s[2]))>0
    p,q,g,z = forms(r,s,u)
    total = lc(1,p,1,q)
    d = t.grid

    def bound(low,high,*fs):
        for a,b,_,c in fs:
            const = a+b-3*c
            if c > 0:
                low = max(low, F(-const,c))
            elif c < 0:
                high = min(high, F(-const,c))
            elif const < 0:
                return 1,0
            if low>=high:
                break
        return low,high

    for k in range(t.width):
        l,h = bound(lo,hi,lc(t.unit,q,-t.cuts[k],total),lc(t.cuts[k+1],total,-t.unit,q))
        if l>=h:
            continue
        row = t.address(i,j,int(u!=v),k)
        for a,b in t.rows[row]:
            lower = height(total,g,z,2*a-d,2*d)
            higher = height(total,g,z,2*b-d,2*d)
            low,high = bound(l,h,lower,tuple(-e for e in higher))
            if low<high:
                yield low,high,row,a,b
