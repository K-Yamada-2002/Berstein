"""Upper bounds on ranks seen just after entering the periodic tail."""
from fractions import Fraction as F
from collections import defaultdict

TAIL = {17:"3132",36:"3132",30:"1323",32:"3231",41:"3231",33:"2313"}
CYCLE = "2313"*12


def geometry(chart):
    lines = chart.read_text().splitlines()
    n, width, _, parts, unit = map(int, lines[0].split())
    states = [list(map(int, x.split())) for x in lines[1:n+1]]
    cuts = [F(int(x),unit) for x in lines[n+1].split()[::parts]]
    c = cuts[0]
    partial = list(map(int, lines[n+2].split()))
    assert len(cuts) == width+1 and 0 < c < 1

    def widths(i, a, b, q, r, child):
        # w(x) = (a+b*x)/(q+r*x). Take lengths after applying P_s.
        _, _, _, lo, hi, m, M, u, U = states[i]
        _, _, _, _, _, p, P, v, V = states[child]
        def ratio(s, t, l, h, x, y):
            return F((y-x)*(unit**2+s*l)*(unit**2+s*h),
                     (h-l)*(unit*(unit*q+r*x)+t*(unit*a+b*x))*
                     (unit*(unit*q+r*y)+t*(unit*a+b*y)))
        return ratio(lo,hi,m,U,P,v), ratio(hi,lo,M,u,p,V)

    minimum = defaultdict(lambda: F(2))
    start = defaultdict(int)
    stop = defaultdict(int)
    after_two = {s[1] for s in states if s[1] >= 0}
    after_two |= {partial[i] for i in after_two if partial[i] >= 0}
    assert all(states[i][2] == 30 for i in after_two)
    for i, w in TAIL.items():
        assert TAIL[states[i][int(w[0])-1]] == w[1:]+w[0]
        if partial[i]>=0 and states[partial[i]][int(w[0])-1]>=0:
            assert TAIL[partial[i]] == w

    def visit(i, j, a, b, q, r, word):
        k = len(word)
        for t in (j, partial[j]):
            if t < 0:
                continue
            l, h = widths(i,a,b,q,r,t)
            assert 0 < l <= h
            minimum[t,k] = min(minimum[t,k],l)
            if t in TAIL:
                for z in range(2,k+2):
                    if TAIL[t] != CYCLE[z:z+4]:
                        continue
                    if ((z<=k and word[k-z:] == CYCLE[:z]) or
                        (z==k+1 and i in after_two and word==CYCLE[1:z])):
                        start[t,k,z] = max(start[t,k,z],h)
            if i in TAIL:
                w = TAIL[i]*3
                y = 0
                while y < k and word[y] == w[y]:
                    y += 1
                if y < k or states[t][int(w[k])-1] < 0:
                    stop[i,k,y] = max(stop[i,k,y],h)
        if k < 8:
            for d, t in enumerate(states[j][:3],1):
                if t >= 0:
                    visit(i,t,d*a+b,a,d*q+r,q,word+str(d))
    for i in range(n):
        visit(i,i,0,1,1,0,"")
    lowest = [min(v for (t,k),v in minimum.items() if k<=d) for d in range(9)]
    exits = defaultdict(int)
    for (i,k,y),h in stop.items():
        for j in range(1,14):
            depth = min(8,j+3)
            if k<=depth and h >= c*c*lowest[depth-k]:
                exits[i,j] = max(exits[i,j],y)
    starts = defaultdict(int)
    for (t,k,z),h in start.items():
        for b in range(n):
            low = min(minimum[b,r] for r in range(9-k))
            if low <= 1:
                starts[t,b,z] = max(starts[t,b,z], h/(c*low))
    return exits, starts, cuts


def bound(chart, residual):
    exits, starts, cuts = geometry(chart)
    # Ranks <=7 need no row information. A larger rank j requires
    # at least one residual atom after layer j-1 in this very row.
    history = defaultdict(list)
    for line in residual.read_text().splitlines():
        p, row, *_ = map(int,line.split())
        history[p+1].append(row)
    for i,w in TAIL.items():
        for j in range(1,14):
            assert exits[i,j] <= j + (2 if j<=2 else 1)
        if w == CYCLE[17:21]:
            assert exits[i,1] <= 2
        if w == CYCLE[16:20]:
            assert exits[i,2] <= 3
    result = {}
    maxfirst = max(z for (t,b,z),hi in starts.items() if hi >= cuts[0])
    for j in range(1,14):
        hits = set()
        if j<=7:
            hits = {z for (t,b,z),hi in starts.items() if hi>=cuts[0]}
        else:
            for row in history[j]:
                pair,k = divmod(row,419)
                x,y = divmod(pair//2,42)
                for t,b,r in ((x,y,1/cuts[k+1]),(y,x,cuts[k])):
                    for z in range(2,maxfirst+1):
                        if starts[t,b,z] >= r:
                            hits.add(z)
        # Bound the final matching move separately in each phase.
        end = max([9]+[p+exits[i,l] for z in hits for l in range(1,j+1)
                        for p in range(z,z+j-l+1) for i in TAIL
                        if TAIL[i] == CYCLE[p:p+4]])
        result[str(j)] = [sorted(hits),end]
    assert maxfirst <= 7
    assert max(result["12"][0]) <= 6 and max(result["13"][0]) <= 4
    return dict(first=maxfirst, by_rank=result, maximum=max(x[1] for x in result.values()))
