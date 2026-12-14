"""Check that no length-24 list of bans gives any of the sublevel shifts."""
from fractions import Fraction as F
import argparse
import json
from math import floor, ceil
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "2026-12-13-shared-shapes"
sys.path.insert(0, str(PRIOR))
from verify import DIGITS, BANS, check_entry, hull, legal, matrix, ordinary

UNIT = 1 << 48
COMMON = 25
MARGIN_BITS = 32


def prepare(name, start, stop, parts):
    guard = ordinary(name)
    states = sorted(guard["pads"])
    assert F(guard["ceiling"])+F(1, 1 << (48+MARGIN_BITS)) < F(start)
    assert set(states) == {w[:i] for w in BANS[name] for i in range(len(w))}

    def key(w):
        return max((x for x in states if w.endswith(x)), key=len)

    def tail(s, parity):
        # An actual legal infinite continuation is enough for each comparison.
        w = ""
        for i in range(42):
            order = "123" if (parity+i)%2 else "321"
            d = next(d for d in order if legal(s+d, name))
            w += d
            s = key(s+d)
        assert legal(s+guard["pads"][s]+"2"*10, name)
        a, b = hull(w)
        return floor(a*UNIT), ceil(b*UNIT)

    data = json.loads((PRIOR/"entries.json").read_text())
    roots = list(dict.fromkeys(v for r in data if r["language"] == name
                               for group in [r["initial"], *r["supplements"]] for v in group))
    roots.sort(key=len)
    lo, hi = floor((F(start)-3)*UNIT), ceil((F(stop)-3)*UNIT)
    parts.append([len(states), len(roots), lo, hi])
    for s in states:
        steps = [states.index(key(s+d)) if legal(s+d, name) else -1 for d in DIGITS]
        parts.append([*steps, *tail(s, 0), *tail(s, 1)])
    exceptional = 0
    for pair in roots:
        exceptional += len(check_entry(pair, name))
        for w in pair.split("/"):
            parts.append([w, states.index(key(w)), *matrix(w)])
    return dict(language=name, start=start, stop=stop, roots=len(roots),
                guard=guard["ceiling"], comparisons=exceptional, lo=lo, hi=hi)


def audit():
    parts = [[COMMON, MARGIN_BITS]]
    checks = [prepare("five", "4.1", "4.217", parts),
              prepare("one", "4.217", "4.343896680136368212", parts)]
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/"splice"
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                        HERE/"splice.cpp", "-o", exe], check=True)
        payload = "".join(" ".join(map(str, v))+"\n" for v in parts)
        log = subprocess.check_output([exe], input=payload, text=True)
    lines = log.splitlines()
    assert len(lines) == len(checks)
    for report, line in zip(checks, lines):
        stop, advances, visits, peak = map(int, line.split())
        assert stop >= report["hi"] and 0 < advances <= visits
        report.update(reached=stop, advances=advances, visits=visits, peak_visits=peak)
    return dict(common_block=COMMON+1, excluded_max_length=COMMON+2,
                scale=UNIT, margin=f"2^-{48+MARGIN_BITS}", advances=sum(r["advances"] for r in checks),
                checks=checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    cli = argparse.ArgumentParser()
    cli.add_argument("--common-arms", type=int, default=COMMON)
    cli.add_argument("--margin-bits", type=int, default=MARGIN_BITS)
    args = cli.parse_args()
    COMMON, MARGIN_BITS = args.common_arms, args.margin_bits
    assert 12 <= COMMON <= 28 and 1 <= MARGIN_BITS <= 32
    print(json.dumps(audit(), indent=2))
