"""Compare the six-history automaton with the single ban at 8."""
from collections import deque
from parts import STRONG, d, exact


def compare():
    chart = d.guard.q.chart_data()
    predecessors = {
        8: [(7, 3)],
        7: [(4, 1), (5, 1), (6, 1)],
        4: [(1, 2), (2, 2), (3, 2)],
        5: [(7, 2), (18, 2), (19, 2), (20, 2)],
        27: [(18, 3), (19, 3), (20, 3)],
    }
    for j, wanted in predecessors.items():
        assert wanted == [(i, k) for i, a in enumerate(chart[:34])
                          for k, z in enumerate(a, 1) if z == j]

    simple = d.RULES + (((8,), "2", d.C, ""),)
    def forward(rules):
        nodes, edges = d.guard.machine(chart, rules)
        rows = [{} for _ in nodes]
        for i, digit, j in edges:
            assert digit not in rows[i]
            rows[i][digit] = j
        return rows

    x, y = forward(STRONG), forward(simple)
    found, todo = set(), deque([(1, 1), (32, 32)])
    moves = 0
    while todo:
        a, b = todo.popleft()
        if (a, b) in found:
            continue
        found.add((a, b))
        assert x[a].keys() == y[b].keys()
        for k in x[a]:
            todo.append((x[a][k], y[b][k]))
            moves += 1
    result = d.guard.guard(simple, exact)
    assert result["states"] == 102 and result["edges"] == 255
    assert result["ties"] == [[48, 54]]
    print("pairs", len(found), "edges", moves, "ceiling", result["upper"])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    compare()
