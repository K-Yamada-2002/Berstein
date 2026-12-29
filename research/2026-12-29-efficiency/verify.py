"""Exhaust the two reverse difference starts and match their recurrent graphs."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "2026-12-28-double-430"))
from common import RULES, chart, check_core, g


def difference(p):
    q = F(40+p, 10)
    t = chart(q)
    bans = g.FULL if p == 1 else RULES
    assert bans == t.rules == {w[::-1] for w in bans}
    margin = min(g.peak(w)[0] - q for w in bans)
    assert margin > 0
    check_core(t, chart(q, marked=True))
    v = t.ids["", "", (10, -p, 0, 10)]  # stream 0 = stream 1 - p/10
    seen = {v}
    k = 0
    while not seen <= set(t.fwd):
        assert seen and seen <= set(t.live)
        seen = {j for i in seen for _, _, j in t.live[i]}
        k += 1
        assert k <= 24
    assert seen and seen <= t.main
    assert (k, len(seen)) == ((23, 76) if p == 1 else (24, 105))
    return dict(level=str(q), bans=len(bans), margin=str(margin),
                start=v, steps=k, destinations=len(seen),
                graph=t.stats, all_in_marked_core=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    print(json.dumps([difference(p) for p in (1, 3)], indent=2))
