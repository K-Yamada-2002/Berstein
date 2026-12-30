"""Damaged input tests. Pass the same witness directory as for audit.py."""
import sys
import json
from fractions import Fraction as Q
from pathlib import Path

from language import inner_graph, outer_words
from pressure import pressure
from audit import taylor, inner, outer


def rejects(f, *args):
    try:
        f(*args)
    except (ArithmeticError, ValueError):
        print(f.__module__, f.__name__, "rejected")
        return
    raise AssertionError(f)


def main(directory):
    for side in ("outer", "inner"):
        t = Q(3334384607852650644304+(side == "inner"), 10**21)
        w, g, v = json.loads((Path(directory)/(side+".witness")).read_text())
        if side == "outer":
            rejects(outer_words, ["122"], t)
            rejects(outer, ["122"], g, t)
            rejects(outer, w, [[-1, -1]]+g[1:], t)
        else:
            rejects(inner_graph, [[0, 0]], t)
            rejects(inner, [[0, 0]], t)
        wrong = -1 if side == "inner" else 1
        rejects(pressure, g, v, 29, wrong)
        rejects(taylor, g, v, wrong)
        v[0][0] = 0
        rejects(pressure, g, v, 29, -wrong)
        rejects(taylor, g, v, -wrong)


if __name__ == "__main__":
    main(sys.argv[1])
