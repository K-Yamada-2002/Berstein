"""Uniform constants for deviations from the 4.1 equation, using rationals only."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

TARGET = F(41, 10)


def transitions(f, rules, graph):
    """Rebuild both suffixes and the equation at each live vertex."""
    suffixes = sorted({""} | {w[:k] for w in rules for k in range(len(w))},
                      key=lambda w: (-len(w), w))

    @lru_cache(None)
    def step(s, d):
        if any((s+d).endswith(w) for w in rules):
            return None
        return next(t for t in suffixes if (s+d).endswith(t))

    def extend(state, d, left):
        s, t, m = state
        if left:
            s, m = step(s,d), f.mul(m, f.dig(d))
        else:
            t, m = step(t,d), f.mul(f.inv(f.dig(d)),m)
        if s is not None and t is not None:
            return s, t, f.canonical(m)
        return None

    states = {0: ("", "", f.canonical(f.T))}
    pending = [0]
    missing = []
    for i in pending:
        row = graph[i]
        (left,) = {l for j,d,l in row}
        succ = {d:j for j,d,l in row}
        assert len(succ) == len(row)
        for d in f.D:
            new = extend(states[i], d, left)
            if d not in succ:
                if new is not None:
                    missing.append((i, d, left))
                continue
            assert new is not None
            if succ[d] not in states:
                states[succ[d]] = new
                pending.append(succ[d])
            assert states[succ[d]] == new
    assert set(states) == set(graph)
    assert len(set(states.values())) == len(graph)
    return states, missing, step


def margins(f, rules, graph):
    states, missing, step = transitions(f, rules, graph)
    J = f.J
    # A ban is still excluded even when the supremum increases by this margin.
    def force(w):
        return max(f.edge_extreme(w[:k][::-1],True) + f.edge_extreme(w[k+1:],True)
                   for k,d in enumerate(w) if d == "3") - (TARGET-3)
    ban = min(map(force, rules))
    assert ban > 0

    @lru_cache(None)
    def span(w):
        m = f.Mat(w)
        return tuple(sorted(f.app(m,t) for t in J))

    def variation(m, x, y):
        a,b,c,d = m
        values = [(c*u+d)*v - (a*u+b) for u,v in product(x,y)]
        return max(min(values), -max(values))

    # At an absent outgoing digit, bound the *parent's* residual on all
    # remaining legal pairs. Split the wider tail if the signs are mixed.
    samples = 0
    depth = 0
    worst = F(100)
    for i, digit, left in missing:
        s,t,m = states[i]
        pending = [(step(s,digit),t,digit,"") if left else (s,step(t,digit),"",digit)]
        while pending:
            s,t,u,v = pending.pop()
            samples += 1
            depth = max(depth,len(u)+len(v))
            assert depth <= 42 and samples <= 2000000
            x,y = span(u),span(v)
            margin = variation(m, x, y)
            if margin > 0:
                worst = min(worst,margin)
                continue
            if x[1]-x[0] >= y[1]-y[0]:
                pending.extend((step(s,d),t,u+d,v) for d in f.D if step(s,d) is not None)
            else:
                pending.extend((s,step(t,d),u,v+d) for d in f.D if step(t,d) is not None)
    assert 0 < worst < 100
    return dict(ban_margin=str(ban), missing=len(missing), boxes=samples,
                max_digits=depth, residual=str(worst))


def seams(f, graph):
    """Count all two-seed joins, retaining their orientation."""
    @lru_cache(None)
    def span(w):
        M = f.Mat(w)
        return tuple(sorted(f.app(M,t) for t in f.J))

    @lru_cache(None)
    def rival(w):
        assert len(w)==15 and w[7]=="3"
        return tuple(3+a+b for a,b in zip(span(w[:7][::-1]),span(w[8:])))

    def bounds(u,v):
        w = u[:14][::-1]+"3"+v[:14]
        pairs = [rival(w[j-7:j+8]) for j in range(7,22) if j!=14 and w[j]=="3"]
        return tuple(max([F(18,5)] + [z[i] for z in pairs]) for i in (0,1))

    seeds, rejected = [], []
    stack = [(0,"","")]
    while stack:
        i,u,v = stack.pop()
        if min(len(u),len(v)) < 14:
            stack.extend((j,u+d if s else u,v if s else v+d) for j,d,s in graph[i])
            continue
        lo,hi = bounds(u,v)
        if lo > TARGET:
            rejected.append(lo - TARGET)
        else:
            assert hi < F(4099131,10**6)
            seeds.append((i,u,v))
    assert (len(seeds),len(rejected)) == (202,4)
    risky = []
    for _,u,_ in seeds:
        for _,_,v in seeds:
            lo,hi = bounds(u,v)
            if hi <= F(4099131,10**6):
                continue
            a,b = span(u)
            c,d = span(v)
            risky.append(max(a+c-(TARGET-3), (TARGET-3)-b-d))
    margin = min([TARGET-F(4099131,10**6)] + risky)
    assert margin>0
    return dict(rejected_margin=str(min(rejected)), joins=len(seeds)**2,
                risky=len(risky), splice_radius=str(margin)), seeds
