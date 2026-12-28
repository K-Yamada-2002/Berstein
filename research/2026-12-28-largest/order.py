"""The four gaps of width at least 1/100000 between 4.52 and 4.528."""
from fractions import Fraction as F
import json
import sys

from largest import HERE, UNIT, heights, periodic, survivors
from ends import LEFT, RIGHT, BANS, algebraic, bracket, same, verify_right
import ends

ADDITIONAL = {
    2: (("4.52133826","4.52137412"),
        [2,2,1,2,3,3,3,2,4,3],
        ("1213443113","131213131113","1312311313","121313111313"),
        ("1213313121","313111313121","1312313121","313111313121")),
    3: (("4.52171540","4.5217317"),
        [2,2,1,1,4,6,6,2],
        ("12133313","121313111313","13123313","121313111313"),
        ("12132131312133313","121313111313","13123131","213131113131")),
    4: (("4.5212947429","4.5213105134"),
        [2,1,1,2,2,1,4,4,4,7],
        ("1213443113","131213131113","1312312313","121313111313"),
        ("1213444311","313121313111","1312311131","312131311131")),
}
THIRD = {
    "1312131312","14","2131312131","213213131213213","24","31313",
    "3213131213211","3213131213212","321313121322","321313121323",
    "33443","33444","343","41","42",
}


def automaton(bans,hi):
    # The forbidden factors hold in both reading directions by reflection.
    for w in bans:
        assert max(heights(w,j)[0] for j in range(len(w)))>hi
    states = {w[:j] for w in bans for j in range(len(w))}

    def label(w):
        return max((p for p in states if w.endswith(p)),key=len)

    adj = {s:[(e,label(s+e)) for e in "1234"
              if not any((s+e).endswith(w) for w in bans)] for s in states}
    while any(not edges for edges in adj.values()):
        adj = {s:[(e,u) for e,u in edges if adj[u]] for s,edges in adj.items() if edges}

    def greedy(w,high):
        assert not any(z in w for z in bans)
        seen = {}
        state = label(w)
        while (state,len(w)%2) not in seen:
            seen[state,len(w)%2] = len(w)
            e,state = (min if high==(len(w)%2==0) else max)(adj[state])
            w+=e
        n = seen[state,len(w)%2]
        return w[:n],w[n:]

    return greedy,len(states)-len(adj)


def verify(rank):
    window,steps,a,b = ADDITIONAL[rank]
    lo,hi = map(F,window)
    left,right = (a[:2],a[2:]),(b[:2],b[2:])
    l0,l1 = bracket(left)
    r0,r1 = bracket(right)
    assert lo < l0 < l1 < r0 < r1 < hi
    n = len(steps)
    rows,counts = survivors(lo,hi,n)
    assert counts==steps and all(w[n]=="3" for w in rows)
    greedy,pruned = automaton(THIRD if rank==3 else BANS,hi)
    mid = (lo+hi)/2
    attained = set()
    for w in rows:
        # Either one of these two bounding directions suffices.
        high = heights(w,n)[0] < mid
        pair = tuple(greedy(v,high) for v in (w[:n][::-1],w[n+1:]))
        test = left if high else right
        if all(same(x,y) for x,y in zip(pair,test)):
            attained.add(high)
        elif high:
            assert bracket(pair)[1]<l0
        else:
            assert bracket(pair)[0]>r1
    assert attained=={True,False}
    checks = [verify_right(p,reference=lo) for p in (left,right)]
    return (left,right),dict(pruned=pruned,counts=counts,competitors=list(map(str,checks)))


def decimal(x):
    s = x*10**25//1
    return str(s//10**25)+"."+str(s%10**25).zfill(25)


def check():
    results = []
    last = 1
    intervals = []
    for rank in range(1,5):
        if rank==1:
            pair,detail = (LEFT,RIGHT),ends.main(False)
        else:
            pair,detail = verify(rank)
        (a,b),(c,d) = map(bracket,pair)
        assert decimal(a)==decimal(b) and decimal(c)==decimal(d)
        assert last>d-a>=c-b>F(1,100000)
        last = c-b
        radicals = []
        for end in pair:
            r,k = (103037,1) if end==LEFT else (49321,24)
            p,q = algebraic(end,r,k)
            radicals.append([str(p),str(q),r])
        results.append(dict(rank=rank,left=decimal(a),right=decimal(c),width=decimal(c-b),
                            radicals=radicals,**detail))
        assert decimal(c-b)==decimal(d-a)
        intervals.append((a,b,c,d))

    # Remove the gaps and bound the mesh on each remaining segment.
    periods = (HERE/"chain.txt").read_text().split()
    assert len(periods)==847 and max(map(len,periods))==19
    points = [(F(q,UNIT),F(q+1,UNIT)) for q in map(periodic,periods)]
    slots = sorted(intervals)
    assert all(u[3]<v[0] for u,v in zip(slots,slots[1:]))
    blocks = []
    j = 0
    start = F("4.52"),F("4.52")
    for a,b,c,d in slots+[(F("4.528"),)*4]:
        count,m = 0,F(0)
        prev = start
        while j<len(points) and points[j][1]<a:
            low,high = points[j]
            assert prev[1]<low
            m = max(m,high-prev[0])
            prev = low,high
            j += 1
            count += 1
        assert prev[1]<a
        m = max(m,b-prev[0])
        assert m<F(1,100000)
        blocks.append(dict(periods=count,upper_ticks=-(-m*10**10//1)))
        start=c,d
    assert j==len(points)
    return dict(gaps=results,segments=blocks,ticks_per_unit=10**10)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    result = check()
    if sys.argv[1:]==["--dump"]:
        print(json.dumps(result,indent=2))
    elif not sys.argv[1:]:
        assert result==json.loads((HERE/"order.json").read_text())
        for g in result["gaps"]:
            print(g["rank"],g["left"],g["right"],g["width"])
        print("Upper bounds in 1e-10 units", [s["upper_ticks"] for s in result["segments"]])
    else:
        raise SystemExit("usage: order.py [--dump]")
