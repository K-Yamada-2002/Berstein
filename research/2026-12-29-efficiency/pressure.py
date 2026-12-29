"""Two rational pressure tests on each audited 41/10 finite language."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "2026-12-28-rational-variation"))
import polynomial as p
import residual as alt


def reduce_rows(rows):
    old = [0 for _ in rows]
    for k in range(1, len(rows)+2):
        types = {}
        new = []
        for row in rows:
            key = tuple(old[j] if j >= 0 else -1 for j in row)
            new.append(types.setdefault(key, len(types)))
        if new == old:
            graph = list(types)
            assert all(graph[old[i]] == tuple(old[j] if j >= 0 else -1 for j in row)
                       for i, row in enumerate(rows))
            return graph, k
        old = new
    raise AssertionError("finite refinement")


def test(name, bound, sign):
    path = ROOT / "2026-12-25-fiber-410" / (name + ".bans")
    bans = path.read_text().split()
    assert len(bans) == (415 if sign == 1 else 1159)
    assert set(bans) == {s[::-1] for s in bans}
    full = p.language(bans)
    graph, rounds = reduce_rows(full)
    data = p.test(graph, F(bound), sign, 18, 170)
    return dict(language=name, sha256=sha256(path.read_bytes()).hexdigest(),
                trimmed=len(full), refinement=rounds, pressure=data,
                second_residual=alt.recompute(graph, data))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    print(json.dumps([test("inner", "0.65089408", 1),
                      test("necessary", "0.65089529", -1)], indent=2))
