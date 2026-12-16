"""Replay the finite projections for the six-piece and five-piece bounds."""
import argparse
from fractions import Fraction as Q
import json
from math import ceil, floor
import os
from pathlib import Path
import sys
import tempfile

from thresholds import A, B, C, D, E, FIRST, L, U, arms, corner, G
import density

finite = density.finite
driver = finite.driver
F = corner.FIVE
SIX = [
    *((x, L, "4.34347225") for x in FIRST),
    (A, "4.3434721", "4.34370564"),
    (B, "4.3437049", "4.343762"),
    (C, "4.343757", "4.343815"),
    (B, "4.34381", "4.343834"),
    (C, "4.343833", U),
]
EXTRA = [
    (A, "4.34370564", "4.3437067"),
    (D, "4.34370665", "4.343711264099"),
    (D, "4.343711265", "4.343787"),
    (E, "4.343786", "4.3438335"),
]


def context(word, bans):
    return max((b[:i] for b in bans for i in range(len(b)) if word.endswith(b[:i])), key=len)


def transfer(word):
    """After a G-legal prefix, every F-continuation from this suffix is G-legal."""
    assert corner.legal(word, G)
    start = context(word, G), context(word, F)
    todo = [start]
    seen = {start}
    for u, v in todo:
        for digit in "123":
            if corner.legal(v + digit, F):
                assert corner.legal(u + digit, G)
                pair = context(u + digit, G), context(v + digit, F)
                if pair not in seen:
                    seen.add(pair)
                    todo.append(pair)
    return start[1]


def extra(table, result):
    meta = json.loads(Path("graph.json").read_text())
    assert set(meta["forbidden"]) == F
    assert driver.digest("graph.dat") == result["graph"]
    assert driver.digest(table) == result["levels_sha256"]

    def encode(word):
        state = [transfer(word), len(word) % 2, word[-2:]]
        return [word, *driver.matrix(word), meta["geometry"].index(state)]

    factor = 10**13
    density.projector("upper", factor)
    runs = []
    for name, start, stop in EXTRA:
        x, y = arms(name)
        assert Q(L) < Q(start) - Q(1, factor)
        # These four physical prefixes bypass a restriction on 111312.
        left = [x + tail for tail in ("312112", "312113", "3122", "3123")] if name == A else [x]
        roots = [encode(w) + encode(y) for w in left]
        menu = [str(len(roots)), *(" ".join(map(str, row)) for row in roots), "0"]
        low, high = floor((Q(start)-3)*driver.U), ceil((Q(stop)-3)*driver.U)
        output = driver.run("./project", "graph.dat", table, str(factor), str(low), str(high),
                            str(result["depth"]), input="\n".join(menu)+"\n")
        line, uses = output.splitlines()
        count, peak, mn, mx, nodes, visits, end = map(int, line.split())
        hits = list(map(int, uses.split()))
        assert end >= high and sum(hits) == count and len(hits) == len(roots)
        assert 0 <= mn <= mx <= result["depth"]
        runs.append(dict(pair=name, start=start, stop=stop, roots=roots, bands=count, end=end,
                         min_level=mn, max_level=mx, hits=hits, distance_at_most=str(Q(1, factor))))
    assert driver.digest(table) == result["levels_sha256"]
    return runs


def check_joins():
    # The two missing sections below are exactly the mesh and gap
    # certificates in thresholds.py. A repeated label merges at a join.
    first = SIX[:4]
    a, b, c, back, end = SIX[4:]
    extend, d1, d2, e = EXTRA
    middle_c = C, "4.343815", "4.343833"
    middle_d = D, "4.343711264099", "4.343711265"
    assert a[1:] == ("4.3434721", "4.34370564") and c[1] == "4.343757"
    for head in first:
        x = head[0]
        for chain, labels in [
            ([head, a, b, c, back, end], [x, A, B, C, B, C]),
            ([head, a, extend, d1, middle_d, d2, e, end], [x, A, A, D, D, D, E, C]),
            ([head, a, b, c, middle_c, end], [x, A, B, C, C, C]),
        ]:
            assert [p[0] for p in chain] == labels
            assert chain[0][1] == L and chain[-1][2] == U
            for (_, l, r), (_, u, v) in zip(chain, chain[1:]):
                assert Q(l) < Q(u) <= Q(r) < Q(v)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert sys.byteorder == "little"
    os.environ.pop("PYTHONOPTIMIZE", None)
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path)
    args = parser.parse_args()
    table = args.table.resolve() if args.table else None
    assert len(G) == 17 and all(not corner.legal(b, F) for b in G)
    check_joins()
    finite.compile_projector = density.projector
    finite.PRECISION["upper"] = 10**16
    finite.WINDOWS["upper"] = [(a, b, "4.34", ("/".join(arms(x)),)) for x, a, b in SIX]
    original = Path.cwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        result = finite.verify("upper", table)
        result["extra"] = extra(table or Path("levels"), result)
        os.chdir(original)
    result["guards_all"] = corner.guards()
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
