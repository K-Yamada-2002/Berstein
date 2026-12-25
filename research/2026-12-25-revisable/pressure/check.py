"""Right cut words for the height 41/10. No spectra or decimal approximations as inputs."""
from fractions import Fraction as F
import importlib.util
import json
from pathlib import Path

src = Path(__file__).resolve().parents[1] / "synchronize/check.py"
spec = importlib.util.spec_from_file_location("sync", src)
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)
cv = sync.turns
J = F(2637, 10000), F(3957, 5000)
ENDS = ("22221", "22222")


def machine(bans):
    prefix = sorted({w[:k] for w in bans for k in range(len(w))})

    def step(h, d):
        v = h+str(d)
        if any(v.endswith(w) for w in bans):
            return -1
        return prefix.index(max((p for p in prefix if v.endswith(p)), key=len))

    assert prefix[0] == ""
    return [[step(p, d) for d in range(1, 4)] for p in prefix]


def digit(p, k):
    a, b, c, d = p
    return c, d, a+k*c, b+k*d


def transpose(p):
    a, b, c, d = p
    return a, c, b, d


def normal(p):
    return p if next(k for k in p if k) > 0 else tuple(-k for k in p)


def undecided(p):
    a, b, c, d = p
    v = [a*x*y+b*x+c*y+d for x in J for y in J]
    return min(v) <= 0 <= max(v)


def chart(bans):
    for d in (1, 2, 3):
        for x in J:
            assert J[0] <= 1/(d+x) <= J[1]
    step = machine(bans)
    states = [((0, 10, 10, -11), 0, 0)]
    index = {states[0]: 0}
    rows = []
    for p, s, t in states:
        assert len(states) <= 1000
        a, b, c, d = p
        assert abs(a*d-b*c) == 100
        left = abs(a+2*b) >= abs(a+2*c)
        row = []
        for k, h in enumerate(step[s if left else t], 1):
            if h < 0:
                continue
            q = digit(p, k) if left else transpose(digit(transpose(p), k))
            if not undecided(q):
                continue
            v = (normal(q), h if left else s, t if left else h)
            if v not in index:
                index[v] = len(states)
                states.append(v)
            row.append((index[v], k, left))
        rows.append(row)

    # Before reading the next right digit, the left arm cannot stall forever.
    live = set(range(len(rows)))
    for delay in range(len(rows)+1):
        live = {i for i in live if any(j in live and side for j, _, side in rows[i])}
        if not live:
            break
    assert not live

    # Start anywhere. Keep even the vertices with no infinite continuation.
    level = set(range(len(rows)))
    sizes = []
    for symbol in "2222":
        todo = [j for i in level for j, k, side in rows[i] if not side and k == int(symbol)]
        level = set(todo)
        for i in todo:
            for j, _, left in rows[i]:
                if left and j not in level:
                    level.add(j)
                    todo.append(j)
        sizes.append(len(level))
    last = sorted({d for i in level for _, d, left in rows[i] if not left})
    assert last == [3]
    assert ENDS == ("22221", "22222")
    return dict(states=len(states), edges=sum(map(len, rows)), max_left=delay,
                suffix_states=sizes, next_right=last)


def dimension(bans, s=F(13, 20), m=48, n=40):
    g = machine(bans)
    kernel = [[cv.step(d*m+k, m, m, m, 2*s) for d in (1, 2, 3)] for k in range(m+1)]

    def move(w):
        return [[sum((a*w[i][h]+b*w[j][h]+c-1)//c
                     for (i, j, a, b, c), h in zip(row, edges, strict=True) if h >= 0)
                 for edges in g] for row in kernel]

    return dict(states=len(g), exponent=str(s), mesh=m,
                **cv.certificate([[cv.D]*len(g) for _ in range(m+1)], move, n))


def check():
    bans, margins, plain = sync.grammar(F("4.103"))
    assert len(bans) == 7 and plain == machine(bans)
    assert all(F(v) > F("4.103") for v in margins.values())
    return dict(bans=bans, cut=ENDS, chart=chart(bans),
                excludes=dimension(bans+list(ENDS)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(), indent=2))
