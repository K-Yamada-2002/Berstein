"""Binary height guards. The proof uses checks on the returned words and graph."""
from fractions import Fraction as Q
from functools import lru_cache


def require(ok, *where):
    if not ok:
        raise ValueError(where)


@lru_cache(None)
def interval(w):
    if not w:
        return Q(3660, 10000), Q(7321, 10000)
    a, b = interval(w[1:])
    d = int(w[0])
    return 1/(d+b), 1/(d+a)


def frontier(t, n):
    """Proposal only. Split the longer height interval at each unsettled center."""
    target = t - 2
    pairs, bans = {("", "")}, set()
    for i in range(n):
        todo = []
        for l, r in pairs:
            w = l[::-1] + "2" + r
            if any(s in w for s in bans):
                continue
            a, b = interval(l)
            c, d = interval(r)
            if a+c > target:
                bans.update((w, w[::-1]))
            elif b+d > target:
                todo.append((l, r) if b-a > d-c else (r, l))
        todo = [(l, r) for l, r in todo
                if not any(s in l[::-1] + "2" + r for s in bans)]
        require(len(todo) <= 3500, i)
        pairs = {tuple(sorted((l+d, r))) for l, r in todo for d in "12"}
    rest = {l[::-1] + "2" + r for l, r in todo}
    return sorted(bans), sorted(bans | rest | {w[::-1] for w in rest})


def outer_words(bans, t):
    a, b = interval("")
    require(1/(2+b) >= a and 1/(1+a) <= b and t < Q(7, 2))
    lower = []
    for w in bans:
        least = max(2 + interval(w[:i][::-1])[0] + interval(w[i+1:])[0]
                    for i, d in enumerate(w) if d == "2")
        require(least > t, w)
        lower.append(least)
    return min(lower)


def detector(bans):
    """Deterministic suffix detector, with -1 for a forbidden edge."""
    prefixes = sorted({w[:k] for w in bans for k in range(len(w))})
    index = {w: i for i, w in enumerate(prefixes)}
    denied = set(bans)
    require(all(w and set(w) <= {"1", "2"} for w in bans))
    require(all(not any(w[i:] in denied for i in range(len(w))) for w in prefixes))

    def target(w):
        best = None
        for i in range(len(w)+1):
            s = w[i:]
            if s in denied:
                return -1
            if best is None and s in index:
                best = index[s]
        return best
    return [(target(w+"1"), target(w+"2")) for w in prefixes]


def core(g):
    """Peel sources and sinks. Check that the remainder is strongly connected."""
    alive = set(range(len(g)))
    while True:
        into = {j for i in alive for j in g[i]}
        nxt = {i for i in alive & into if any(j in alive for j in g[i])}
        if nxt == alive:
            break
        alive = nxt
    require(alive)
    rev = [[] for _ in g]
    for i in alive:
        for j in g[i]:
            if j in alive:
                rev[j].append(i)
    for graph in g, rev:
        seen, stack = set(), [min(alive)]
        while stack:
            i = stack.pop()
            if i in alive and i not in seen:
                seen.add(i)
                stack.extend(graph[i])
        require(seen == alive)
    order = {s: i for i, s in enumerate(sorted(alive))}
    return [(order.get(x, -1), order.get(y, -1)) for x, y in map(g.__getitem__, order)]


def reduce_graph(g):
    """Refine by successor classes until every representative has the indicated edges."""
    h = [0]*len(g) + [-1]
    while True:
        table, v = {}, []
        for x, y in g:
            shape = h[x], h[y]
            v.append(table.setdefault(shape, len(table)))
        v.append(-1)
        if v == h:
            out = list(table)
            require(all(out[h[i]] == (h[x], h[y]) for i, (x, y) in enumerate(g)))
            return out
        h = v


def inner_graph(g, t, depth=104, bits=136):
    """All left and right tails rounded outwards, in units of 2**(-bits)."""
    u = 1 << bits
    square = u*u
    adj, rev = [[] for _ in g], [[] for _ in g]
    for i, row in enumerate(g):
        for d, j in enumerate(row, 1):
            if j >= 0:
                adj[i].append((d*u, j))
                rev[j].append((d*u, i))

    def upper(edges):
        v = [u]*len(g)
        for k in range(depth):
            # Alternating monotonicity. Start with an upper bound for even depth.
            if (depth-k) % 2 == 0:
                v = [min(square//(b+v[j]) for b, j in row) for row in edges]
            else:
                v = [max(1+(square-1)//(b+v[j]) for b, j in row) for row in edges]
        return v
    require(depth > 0 and depth % 2 == 0)
    left, right = upper(rev), upper(adj)
    high = 2 + Q(max(left[i]+right[j] for i, (_, j) in enumerate(g) if j >= 0), u)
    require(3 < t and high < t, high)
    return high
