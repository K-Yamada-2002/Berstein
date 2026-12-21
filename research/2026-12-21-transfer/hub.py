"""A uniform outer exclusion and a finite inner hull test at the all-2 past."""
from bisect import bisect_left
from fractions import Fraction as F
from itertools import product
import json

from check import levels, hazel
from chart import cf_outer, digits, ratio_cuts

Q = 10**14
CENTER = F("0.414213562373095")
BAND = (F(25,208), F(189,208))


def axis(bans, depth, shapes, cutoff=None, select=()):
    lang = levels.Language([1,2,3], map(digits,bans))
    hub = lang.scan([2]*max(map(len,bans)))
    assert lang.step(hub,2) == hub

    def endpoint(w, s, low):
        tail = lang.extremal_tail(s, low ^ bool(len(w)%2))
        return cf_outer(w + tail.digits(50))

    m, M = [endpoint((),hub,b) for b in (True,False)]
    assert m[1] < M[0]

    def bound(x):
        # Separately fractional-linear, with positive denominators.
        values = [(z-a)*(1+r*b)/((b-a)*(1+r*z))
                  for z,a,b,r in product(x,m,M,shapes)]
        return min(values)*Q//1, -(-max(values)*Q//1)

    if cutoff:
        todo = [((),hub)]
        result = []
        while todo:
            w,s = todo.pop()
            a,b = [bound(endpoint(w,s,k)) for k in (True,False)]
            if b[1]-a[0] <= Q//cutoff:
                result.append((a,b))
            else:
                assert len(w)<20
                todo.extend((w+(d,),lang.step(s,d)) for d in lang.allowed_digits(s))
        return sorted(result)

    layer = [((),hub)]
    for _ in range(depth):
        layer = [(w+(d,),lang.step(s,d)) for w,s in layer for d in lang.allowed_digits(s)]
    if select:
        layer = [(digits(w),dict(layer)[digits(w)]) for w in select]
    return [(bound(endpoint(w,s,True)),bound(endpoint(w,s,False))) for w,s in layer]


def boxes(axis, p, inner, region=None):
    # t ranges from 1-1/p to 1+1/p. Integer units 1/Q.
    def lower(x,y):
        return min((p*x+(p+e)*y)//(2*p+e) for e in (-1,1))

    def candidates():
        if region is None:
            yield from product(axis,repeat=2)
            return
        low, high = region
        # A common interval must work at t=1. Count only one orientation.
        starts = [a[0][0] for a in axis]
        ends = [a[1][1] for a in axis]
        assert ends==sorted(ends)
        for i,a in enumerate(axis):
            j = bisect_left(ends,2*low-ends[i],i)
            while j<len(axis) and starts[i]+starts[j]<=2*high:
                yield a,axis[j]
                j += 1

    for a,b in candidates():
        if inner:
            lo = -lower(-a[0][1],-b[0][1])
            hi = lower(a[1][0],b[1][0])
        else:
            lo = lower(a[0][0],b[0][0])
            hi = -lower(-a[1][1],-b[1][1])
        if lo < hi or (lo == hi and not inner):
            yield lo,hi


def compare():
    bans = levels.words("cp35")
    shapes = F("0.41421"),F("0.41422")
    p = 100000
    a,b,u = hazel()["shape"]
    assert F(a,u)<shapes[0]<shapes[1]<F(b,u)
    assert (1+shapes[0])**2 < 2 < (1+shapes[1])**2
    assert F(ratio_cuts(419,1,"2.42")[-2],u) < 1-F(1,p)
    outer = axis(bans,4,shapes)
    gaps = [(F(x),F(y)) for x,y in (("0.17666","0.17668"),("0.40471","0.40530"),
                                      ("0.84832","0.84909"))]
    for l,r in gaps:
        assert BAND[0]<l<r<BAND[1]
        assert all(hi<l*Q or lo>r*Q for lo,hi in boxes(outer,p,False))
    assert len(outer)==66
    target = axis(bans,3,shapes,select=("222","112"))
    left, right = list(boxes(target,p,False))[1]
    assert 474*Q < 1000*left < 1000*right < 502*Q
    return dict(cylinders=len(outer), target=[left,right,Q], excluded=[[str(x),str(y)] for x,y in gaps])


def finite(cutoff=None):
    p = 10**9
    shapes = CENTER-F(1,p),CENTER+F(1,p)
    assert (1+shapes[0])**2 < 2 < (1+shapes[1])**2
    sides = axis(levels.words("cp35"),6,shapes,cutoff)
    region = (474*Q//1000,502*Q//1000) if cutoff else None
    events = {}
    for a,b in boxes(sides,p,True,region):
        events[a] = events.get(a,0)+1
        events[b] = events.get(b,0)-1
    count = 0
    start,stop = region or (43*Q//100,63*Q//100)
    events.setdefault(start,0)
    events.setdefault(stop,0)
    active,best = {},{}
    thresholds = (1,2,4,8,16,32)
    minimum = len(sides)**2
    for z,delta in sorted(events.items()):
        count += delta
        if start<=z<stop:
            minimum = min(minimum,count)
        for k in thresholds:
            if start<=z<stop and count>=k:
                active.setdefault(k,z)
            elif k in active:
                left = active.pop(k)
                best[k] = max(best.get(k,(0,0,0)), (z-left,left,z))
    assert count == 0
    if not cutoff:
        assert len(sides)==507 and minimum==2
        _,left,right = best[32]
        assert 1000*left <= 474*Q < 502*Q <= 1000*right
    else:
        assert min(b[0]-a[1] for a,b in sides)>0
        assert (len(sides),minimum) == {1000:(176,9),10000:(839,14),30000:(1679,17)}[cutoff]
    return dict(cylinders=len(sides), parts=p, minimum=minimum, unit=Q,
                longest={k:v[1:] for k,v in sorted(best.items())})


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    balanced = {str(k):finite(k) for k in (1000,10000,30000)}
    print(json.dumps(dict(outer=compare(), hulls=finite(), balanced=balanced),indent=2))
