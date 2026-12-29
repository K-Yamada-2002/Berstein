"""Comparison by building literal word automata for 29 concrete optimal pairs."""
from envelope import A, B, P, base, compare, left, right
from optimal import parameters


def word(k, n):
    # k >= 5 synchronizes the ordinary state before 2113.
    assert k >= 5
    return ((A[3:]+P*k)[:k][::-1] + "2113" + (B+P*n)[:7+n])


def test(N, adj):
    k, n, e = parameters(N)
    guards = tuple((tuple(range(34)), "", word(u, N-u), "") for u in (k-1, e))
    nodes, edges = base.G.machine(adj, base.SIMPLE+guards)
    reachable = {1, 32}
    while True:
        added = {j for i, _, j in edges if i in reachable} - reachable
        if not added:
            break
        reachable.update(added)
    while True:
        active = {i for i, _, j in edges if i in reachable and j in reachable}
        if active == reachable:
            break
        reachable = active
    assert {1, 32} <= reachable
    edges = [(i, d, j) for i, d, j in edges if i in reachable and j in reachable]
    assert {i for i, d, j in edges} == reachable

    def exact(x, y):
        path = lambda z: tuple("".join(map(str, w)) for w in z)
        assert compare(path(x), left(k)) == compare(path(y), right(n)) == 0
        return k, n

    _, result = base.G.sharp(nodes, edges, exact)
    return N, len(reachable), len(edges), result["candidates"], len(result["ties"])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    adj = base.G.q.chart_data()
    source = set(range(34))
    for c in A[3:8][::-1]:
        source = {adj[i][int(c)-1] for i in source} - {-1}
    assert source == {8}
    for N in range(11, 40):
        print(*test(N, adj))
