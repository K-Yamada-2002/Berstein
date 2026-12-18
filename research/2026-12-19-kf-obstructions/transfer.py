"""Transfer the 17-ban theorem after matching both endpoint tails."""
import contextlib
import io
import json
from pathlib import Path
import sys

from endpoint import LANGUAGE as KF

EDGES = Path(__file__).resolve().parent.parent / "2026-12-16-periodic-edges"
sys.path.insert(0, str(EDGES))
import edges


def synchronize():
    assert len(edges.BANS) == 17 and all("131" in w for w in edges.BANS)
    # All paired contexts reached by an arbitrary KF word, including the empty word.
    seen = {((), "")}
    queue = list(seen)
    for s, g in queue:
        for d in KF.allowed_digits(s):
            assert edges.legal(g + str(d))
            child = KF.step(s, d), edges.ctx(g + str(d))
            if child not in seen:
                seen.add(child)
                queue.append(child)

    target = ((1,), "31", True)
    paths = {}
    for state, ctx in sorted(seen):
        for small in (True, False):
            s, g, low = state, ctx, small
            visited, word = set(), ""
            while (s, g, low) != target:
                assert (s, g, low) not in visited
                visited.add((s, g, low))
                d = (max if low else min)(KF.allowed_digits(s))
                word += str(d)
                s, g, low = KF.step(s, d), edges.ctx(g + str(d)), not low
            label = ''.join(map(str, state)) + "/" + ctx + ("/min" if small else "/max")
            paths[label] = word

    s, g, low = target
    for d in (3, 2, 3, 1):
        assert (max if low else min)(KF.allowed_digits(s)) == d
        assert edges.choices(g, low)[0] == str(d)
        s, g, low = KF.step(s, d), edges.ctx(g + str(d)), not low
    assert (s, g, low) == target
    return paths


def verify():
    receipt = io.StringIO()
    with contextlib.redirect_stdout(receipt):
        edges.main()
    replay = json.loads(receipt.getvalue())
    assert replay == json.loads((EDGES / "edges.json").read_text())
    paths = synchronize()
    pair = ("1331323132", "2231323132")
    for w in pair:
        assert paths["/" + edges.ctx(w) + "/min"] == "31"
        assert edges.stem(edges.ctx(w), True) == "31"
    return dict(stems=paths, floor=replay["minimum"]["relative_gap_floor"],
                example_lower=edges.result(pair, 0), slabs=replay["slabs"], steps=replay["steps"])
