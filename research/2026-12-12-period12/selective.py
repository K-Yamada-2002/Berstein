"""Replay the selective table in #67 and sharpen only its lower endpoint."""
from fractions import Fraction as F
import json
import os
from pathlib import Path
import subprocess
import sys

from sharp import DIGITS, RADIUS, TAIL, check_windows, cylinder, equation

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-12-adaptive-selective10"
BANS = ("1313,3131,21312,31113121,12131113,21113121,12131112,"
        "1111131213,3121311111,1111131212,2121311111").split(",")
LOWER = F("4.350706794163905828")
INWARD = "4.350706794163905829"
PERIOD = "2313"
STEMS = ("111312", "12")


def prepend(w, value):
    # Pairs represent a+b*sqrt(10). Rationalize 1/(d+a+b*sqrt(10)).
    a, b = value
    for d in reversed(w):
        a += int(d)
        norm = a*a-10*b*b
        assert norm
        a, b = a/norm, -b/norm
    return a, b


def exact_bound():
    assert equation(PERIOD) == (9, 30, -15)
    tail = F(-5, 3), F(2, 3)
    assert 10*tail[1]**2 > tail[0]**2 and prepend(PERIOD, tail) == tail
    (x, u), (y, v) = [prepend(w, tail) for w in STEMS]
    assert (x, u) == (F(1210, 1877), -F(2, 1877))
    assert (y, v) == (F(3, 2), -F(1, 4))
    a, b = 3+x+y, u+v
    assert (a, b) == (F(38626, 7508), -F(1885, 7508))
    assert LOWER < F(INWARD) < a and b < 0
    assert (a-F(INWARD))**2 < 10*b*b < (a-LOWER)**2
    return "(38626-1885*sqrt(10))/7508"


def verify_guard(roots, bans=BANS, stems=STEMS, lower=LOWER, radius=RADIUS):
    def legal(w):
        return all(b not in w for b in bans)

    assert set(bans) == {w[::-1] for w in bans}
    memory = max(map(len, bans))-1
    assert memory == 9 and radius >= memory and len(PERIOD) == 4
    assert all(TAIL[0] <= 1/(d+x) <= TAIL[1] for x in TAIL for d in (1, 2, 3))
    assert 2+2*TAIL[1] < lower
    assert cylinder("1")[0] > cylinder("2")[1] and cylinder("2")[0] > cylinder("3")[1]
    left, right = samples = [w+PERIOD*6 for w in stems]
    assert legal(left[::-1]+"3"+right)
    for stem, word in zip(stems, samples):
        # After the preperiod and nine further digits only the phase matters.
        stop = max(radius, len(stem)+memory) + len(PERIOD)
        assert len(word) >= max(stop, len(stem)+len(PERIOD)+radius)
        for i in range(radius, stop):
            order = DIGITS if i % 2 == 0 else DIGITS[::-1]
            assert next(d for d in order if legal(word[:i]+d)) == word[i]
    return check_windows(legal, roots, left, right, lower**2, radius)


def verify_entry(chain):
    # In the last run, the first knot is 3/64 of the sum hull.
    low, high, l, r, g, k, first, _, last = chain[-1]
    assert (l, r, g, k, first, last) == ("12112", "11122", 1472, -9, 3, 56)
    assert F(INWARD) < F(low) == F("4.3507067942") < F(high)
    # 13 followed by an infinite run of 2s is a legal test for each minimum.
    assert all(b not in w+"13"+"2"*10 for w in (l, r) for b in BANS)
    lo_upper = 3+sum(cylinder(w+"13")[1] for w in (l, r))
    hi_upper = 3+sum(cylinder(w)[1] for w in (l, r))
    edge = (61*lo_upper+3*hi_upper)/64
    assert edge == F(244507703, 56202496) < LOWER
    return str(edge)


def replay():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    os.environ.pop("PYTHONOPTIMIZE", None)
    # Use the complete frozen proof unchanged, including entry, guards and pads.
    report = json.loads(subprocess.check_output(
        [sys.executable, "-B", BASE/"verify.py"], text=True))
    assert report == json.loads((BASE/"verification.json").read_text())
    assert report["closure"]["rows"] == 71670397 and report["closure"]["failures"] == 0
    chain = json.loads((BASE/"chain.json").read_text())["chain"]
    assert len(chain) == len(report["guard_python"]) == 3
    for row, guard in zip(chain, report["guard_python"]):
        assert sorted(guard["bans"]) == sorted(BANS) and row[2:4] == guard["root"]
        assert guard["padding"]["pairs"] == 2401
    roots = [row[2]+"/"+row[3] for row in chain]
    return dict(date="2026-12-12", lower_exact=exact_bound(), lower_inward_decimal=INWARD,
                upper="4.35373", last_entry_lower_bound_ceiling=verify_entry(chain),
                stems=STEMS, common_period=PERIOD, guard=verify_guard(roots),
                graph_sha256=report["graph_sha256"], mask_sha256=report["mask_sha256"],
                closure=report["closure"], entry_count=len(chain), padding_pairs=2401)


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
