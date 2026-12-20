"""Direct CF bounds for a real prefix where a conditional row shortens the move."""
from bisect import bisect_right
from fractions import Fraction as F
from functools import lru_cache

from chart import UNIT, digits
from span import guard
from verify import inward

PAIR = ["12132", "121133"]
LOW, HIGH = F("4.45450018507"), F("4.45450018714")


def masks(row, slots):
    numbers = list(map(int,row.split()))
    pos = 0
    result = []
    while pos < len(numbers):
        end,n = numbers[pos:pos+2]
        assert len(result)<end<=slots and 0<=n<=64
        pos += 2
        mask = 0
        for _ in range(n):
            a,b = numbers[pos:pos+2]
            assert 0<=a<b<=64
            mask |= (1<<b)-(1<<a)
            pos += 2
        result.extend([mask]*(end-len(result)))
    assert len(result)==slots
    return result


def witness(bind):
    c = bind.chart
    assert c.grid==64 and bind.slots==4
    assert LOW<F(35783,8033)<HIGH
    tests = guard(c, PAIR, LOW, 24)
    root = bind.chain([PAIR],LOW,HIGH)
    assert root[0]["cell"]==21195 and root[0]["bin"]==[-85,0,4]

    @lru_cache(None)
    def arm(w):
        if c.lg.scan(digits(w)) is not None:
            return bind.side(w)

    # For a fixed physical pair the actual ratio is enclosed strictly in
    # one slot or outside the whole table. No uncertain case is discarded.
    pairs, usable = [0]*9, [0]*9
    touching = []
    queue = [("","")]
    while queue:
        u,v = queue.pop()
        x,y = arm(PAIR[0]+u),arm(PAIR[1]+v)
        if x is None or y is None:
            continue
        if 3+x[2][0]+y[2][0]>HIGH or 3+x[3][1]+y[3][1]<LOW:
            continue
        depth = len(u)+len(v)
        pairs[depth] += 1
        if depth<8:
            if not v:
                queue.extend((u+d,v) for d in "123")
            queue.extend((u,v+d) for d in "123")
        if x[4][0]<y[4][0]:
            x,y = y,x
        assert x[4][0]>y[4][1]
        a,b = UNIT*y[4][0]/x[4][1],UNIT*y[4][1]/x[4][0]
        if b<bind.cuts[0]:
            continue
        k = bisect_right(bind.cuts,a)-1
        assert 0<=k<len(bind.cuts)-1 and bind.cuts[k]<a<=b<bind.cuts[k+1]
        usable[depth] += 1
        idx = (2*(x[0]*c.n+y[0])+(x[1]^y[1]))*c.width+k//4
        parts = masks(bind.rows[idx],4)

        def height(t,up):
            m = 3+x[2][up]+y[2][up]
            M = 3+x[3][up]+y[3][up]
            if x[1]:
                t = c.grid-t
            return ((c.grid-t)*m+t*M)/c.grid

        for t in range(c.grid):
            if not (parts[k%4]>>t)&1:
                continue
            l,h = t+x[1],t+1-x[1]
            if height(l,False)>HIGH or height(h,True)<LOW:
                continue
            # Even an interval touching just one end was included above.
            # In this example every remaining interval contains the whole target.
            lo,hi = height(l,True),height(h,False)
            assert lo<LOW and HIGH<hi
            common = all((mask>>t)&1 for mask in parts)
            touching.append(dict(depth=depth,words=[u,v],cell=idx,slot=k%4,atom=t,
                                 common=common,inside=[inward(lo,True),inward(hi,False)]))

    touching.sort(key=lambda t:t["depth"])
    assert [(r["depth"],r["common"]) for r in touching]==[
        (0,True),(5,False),(6,False),(7,False),(8,True)]
    return dict(pair=PAIR,levels=[str(LOW),str(HIGH)],near_and_bulk_visits=tests,
                relevant_pairs=pairs,inside_chart=usable,all_hits=touching)
