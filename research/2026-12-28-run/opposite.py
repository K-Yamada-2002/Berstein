"""A second marking test by joining both parts of the activating word."""
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
import json
from pathlib import Path
import sys

from marks import d, RULES, DELETE
from forbidden import width
from active import N, D, W, Q

U = 2**120


def ratios(c, paths):
    # For s>=3 the marked arm has read >=4 digits. The other
    # can thus have read at most 4. This includes the empty hand.
    a = [[F(2)]*5 for _ in range(N)]
    least = [[F(2)]*5 for _ in range(N)]
    choices = 0
    for i in range(N):
        for length in range(5):
            for w, j in c.words(i, length, False):
                for t in (j, c.part[j]):
                    if t >= 0:
                        choices += 1
                        a[t][length] = min(a[t][length], width(c,i,w,t)[0])
    for t in range(N):
        for h in range(5):
            least[t][h] = min(a[t][:h+1])

    limits = defaultdict(F)
    cut = F(c.cuts[0], Q)
    used = 0
    for n, ((src, start, core, _), path) in enumerate(zip(RULES, paths)):
        for s in range(3,8):
            count = s+len(start)
            target = tuple(map(int,start+core[:s]))
            valid = set(src)
            if start:
                valid.update(c.part[j] for j in src if c.part[j] >= 0)
            # Only paths with an internal cut count when there is no trigger.
            for k in range(0 if start else 1, 9-count):
                high = defaultdict(F)
                for i in range(N):
                    for w, j in c.words(i,k,False):
                        if j not in valid:
                            continue
                        if start and c.adj[j][int(start)-1] < 0:
                            continue
                        pos = j
                        for digit in target:
                            pos = c.adj[pos][digit-1]
                            assert pos >= 0
                        assert pos == path[s]
                        for t in (pos, c.part[pos]):
                            if t >= 0:
                                used += 1
                                high[t] = max(high[t], width(c,i,w+target,t)[1])
                for t, u in high.items():
                    for other in range(N):
                        v = least[other][8-count-k]
                        if v == 2:
                            continue
                        r = u/(v*cut)
                        if r >= cut:
                            key = n,s,t,other
                            limits[key] = max(limits[key], r)
    assert min(len(RULES[n][2])-s for n,s,t,b in limits) >= 3
    return limits, choices, used


def audit(folder, plan):
    c = d.plan.chart(folder)
    with plan.open() as src:
        assert list(map(int, next(src).split())) == c.active
        assert int(next(src)) == len(RULES)
        for a, x, y, z in RULES:
            assert next(src).split() == list(map(str,(len(a),*a,x or '-',y,z or '-')))
        total = int(next(src))
        marks = {tuple(map(int,row.split())) for row in src}
        assert len(marks) == total and all(i != 62405 for i,*_ in marks)
        assert {(i,z,0,0,-1) for i,z in DELETE} <= marks
    paths = []
    for src,trigger,core,post in RULES:
        first, = set(c.adj[i][int(trigger)-1] if trigger else i for i in src)
        assert first >= 0
        paths.append(d.plan.core(c, ((first,), "", core, post)))
    bounds, choices, used = ratios(c, paths)

    @lru_cache(None)
    def position(i, w, j):
        # x |-> (a+b*x)/(h+m*x). Normalize directly by the two
        # endpoints of the parent, with parameter r in its shape box.
        a, b, h, m = 0, 1, 1, 0
        for digit in w:
            a,b,h,m = digit*a+b, a, digit*h+m, h
        def image(p):
            return F(a*Q+b*p, h*Q+m*p)
        l, r, x, X, y, Y = [F(z,Q) for z in c.states[i][3:]]
        p,q = sorted(image(c.states[j][k]) for k in (5,8))
        lo = max(0, U*(p-X)*(1+l*Y)/((Y-X)*(1+l*p)))
        hi = min(U, U*(q-x)*(1+r*y)/((y-x)*(1+r*q)))
        assert 0 <= lo <= hi <= U
        return lo.__floor__(), hi.__ceil__()

    @lru_cache(None)
    def opposite(i, flip):
        rows = [position(i,w,j) for w,j in c.words(i,4,False)]
        if flip:
            rows = [(U-b,U-a) for a,b in rows]
        rows.sort()
        assert all(x[1] <= y[1] for x,y in zip(rows,rows[1:]))
        return list(zip(*rows))

    # Work backwards from the two ends of a height cell and solve
    # the projection inequalities for the unknown opposite coordinate.
    tests = defaultdict(list)
    for n, ((_, _, text, post), path) in enumerate(zip(RULES, paths)):
        after = post
        end = path[-1]
        for digit in map(int,after):
            end = c.adj[end][digit-1]
            assert end >= 0
        for k in range(8):
            w = tuple(map(int,text[k:]+after))
            for i in (path[k],c.part[path[k]]):
                if i < 0 or c.adj[i][w[0]-1] < 0:
                    continue
                assert c.active[i] & (1 << w[0])
                if k < 3 or any((n,k,i,j) in bounds for j in range(N)):
                    assert len(text)-k >= 3
                    tests[len(text)-k,i].append((n,k,*position(i,w,end)))

    count, checked = Counter(), 0
    for name in ('lowres','bres'):
        with (folder/name).open('rb') as src:
            for row in src:
                if name == 'lowres' and not row.startswith((b'3 ',b'4 ')):
                    continue
                p, idx, *segments = map(int,row.split())
                g, b = divmod(idx,W)
                i, j = divmod(g//2,N)
                r, R = c.cuts[b:b+2]
                for h, t, other in [(1,j,i), (0,i,j)]:
                    for n, k, x, y in tests.get((p,t), ()):
                        if k >= 3:
                            limit = bounds.get((n,k,t,other),0)
                            if limit < (F(r,Q) if h else F(Q,R)):
                                continue
                        if h and g%2:
                            x, y = U-y, U-x
                        low, high = opposite(other, g%2 if not h else 0)
                        for u, v in zip(segments[::2], segments[1::2]):
                            for z in range(u,v):
                                checked += 1
                                def solve(rho, cell, pos):
                                    a, b = (rho,Q) if h else (Q,rho)
                                    return ((Q+rho)*cell*U-a*D*pos)//(b*D)
                                lo = min(solve(r,z,y), solve(R,z,y))
                                hi = 1+max(solve(r,z+1,x), solve(R,z+1,x))
                                k0 = bisect_right(low,hi)
                                if k0 and high[k0-1] >= lo:
                                    key = idx,z,h,k,n
                                    assert key in marks, key
                                    count[n,k] += 1
    return dict(unit=U, opposite=choices, matching=used, width_combinations=len(bounds),
                tests=checked, required=sum(count.values()), marks=total,
                counts=[sum(h for (i,k),h in count.items() if i == n) for n in range(len(RULES))],
                at_four=[count[5,5],count[7,5],count[8,4],count[9,4],count[10,5]],
                at_three=[count[8,5],count[9,5]])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(audit(Path(sys.argv[1]), Path(sys.argv[2])), indent=2))
