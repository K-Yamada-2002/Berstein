"""Exact outer atlas. Run with Python 3; uses no earlier masks or checker."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import json

here = Path(__file__).resolve().parent
ridge = json.loads((here.parent / "2026-12-15-wide-step/ridge.json").read_text())
bans = set(ridge["bans"])
root = ridge["entry"]["root"]
window = (Q("4.343461952988399153"), Q("4.343891464532065090"))
checks = ("4.343690085488828", "4.343711866969697",
          "4.343462880642209", "4.343889696085313")

def legal(w):
    return all(b not in w for b in bans)

def verify_language():
    states = {b[:k] for b in bans for k in range(len(b))}
    assert all(any(legal(s+d) for d in "123") for s in states)
    # T_d(x)=1/(d+x), d=1,2,3, maps this interval into itself.
    boxes = [(1/(d+Q(4,5)), 1/(d+Q(1,4))) for d in range(1,4)]
    assert all(Q(1,4) <= lo <= hi <= Q(4,5) for lo,hi in boxes)
    assert all(a[0] > b[1] for a,b in zip(boxes,boxes[1:]))

def hull(w):
    out = []
    for minimum in (True, False):
        v = w
        for _ in range(36):
            order = "321" if (len(v) % 2 == 0) == minimum else "123"
            v += next(d for d in order if legal(v+d))
        lo, hi = Q(1,4), Q(4,5)
        for d in reversed(v):
            lo, hi = 1/(int(d)+hi), 1/(int(d)+lo)
        out.append(lo if minimum else hi)
    return tuple(out)

def atlas(depth):
    arms = []
    for r in root:
        words = (r + "".join(s) for s in product("123", repeat=depth))
        arms.append([(w, hull(w)) for w in words if legal(w)])
    out = []
    for (a,(l,h)),(b,(m,n)) in product(*arms):
        lo, hi = max(window[0], 3+l+m), min(window[1], 3+h+n)
        if lo <= hi:
            out.append((lo,hi,(a[:7],b[:7])))
    return out

def clauses(rows):
    events = {w:[] for w in window}
    for lo,hi,k in rows:
        if lo == hi:
            continue
        events.setdefault(lo,[]).append((k,1))
        events.setdefault(hi,[]).append((k,-1))
    counts = {}
    found = set()
    for x in sorted(events)[:-1]:
        for k,d in events[x]:
            counts[k] = counts.get(k,0)+d
        found.add(frozenset(k for k,v in counts.items() if v))
    needed = []
    for c in sorted(found,key=lambda s:(len(s),sorted(s))):
        if not any(x <= c for x in needed):
            needed.append(c)
    return needed

def first_menus(needed):
    candidates = sorted(set().union(*needed))
    assert all(needed), "The full outer atlas has a hole."
    for n in range(len(candidates)+1):
        ans = [p for p in combinations(candidates,n)
               if all(c.intersection(p) for c in needed)]
        if ans:
            return ans

def check_cover(rows, menu):
    # Independent of event clauses and of deleting supersets.
    at = window[0]
    for lo,hi in sorted((lo,hi) for lo,hi,k in rows if k in menu):
        assert lo <= at
        at = max(at,hi)
    assert at == window[1]

def greedy_schedule(rows,menu):
    # Compact finite outer window chart: merge each pair's upper intervals
    # then minimize the number of consecutive segments in the union.
    merged=[]
    for k in menu:
        seg=[]
        for lo,hi in sorted((lo,hi) for lo,hi,j in rows if j==k):
            if seg and lo<=seg[-1][1]:
                seg[-1]=(seg[-1][0],max(seg[-1][1],hi))
            else:
                seg.append((lo,hi))
        merged.extend((lo,hi,k) for lo,hi in seg)
    at=window[0]
    schedule=[]
    while at<window[1]:
        hi,k=max((hi,k) for lo,hi,k in merged if lo<=at<hi)
        schedule.append(dict(pair=k,lo=str(at),hi=str(hi)))
        at=hi
    assert len({tuple(t["pair"]) for t in schedule})==len(menu)
    return schedule

def main():
    verify_language()
    profile = []
    for depth in (2,4,6):
        rows = atlas(depth)
        needed = clauses(rows)
        menus = first_menus(needed)
        profile.append(dict(depth=depth, rows=len(rows), clauses=len(needed),
                            minimum=len(menus[0]), menus=len(menus)))
    d = []
    for q in checks:
        r = Q(q)
        assert window[0] < r < window[1]
        d.append({k for lo,hi,k in rows if lo <= r <= hi})
    assert all(d) and all(not x.intersection(y) for x,y in combinations(d,2))
    assert len(menus[0]) == len(d) == 4
    for p in menus:
        check_cover(rows, p)
    print(json.dumps(dict(profile=profile,
                          disjoint_controls=dict(zip(checks,map(sorted,d))),
                          surviving_menus=menus, outer_seed_schedule=greedy_schedule(rows,menus[0])), indent=2))
if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
