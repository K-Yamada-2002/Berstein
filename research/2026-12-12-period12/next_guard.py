"""Only a noncentral bound for a shorter pair of bans. No cover is assumed."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import os

import selective

BANS = ("1313,3131,21312,3111312,2131113,21113121,12131112,"
        "1111131213,3121311111,1111131212,2121311111").split(",")
STEMS = ("1111", "12131111")
LOW = F("4.349640191226409209")
HIGH = F("4.349640191226409210")
GUARD = Path(__file__).resolve().parent.parent/"2026-12-04-finite-guard"


def check(roots):
    assert selective.exact_bound()
    t = F(-5, 3), F(2, 3)
    (x, u), (y, v) = [selective.prepend(s, t) for s in STEMS]
    a, b = 3+x+y, u+v
    assert (a, b) == (F(618245, 140430), -F(2348, 140430))
    assert LOW < HIGH < a and b < 0
    assert (a-HIGH)**2 < 10*b*b < (a-LOW)**2
    windows = selective.verify_guard(roots, BANS, STEMS, LOW, 13)
    for root in roots:
        for cmd in ([sys.executable, "-B", GUARD/"finite-guard.py"],
                    ["node", GUARD/"check-directed.mjs"]):
            report = json.loads(subprocess.check_output(
                [*cmd, str(F("4.34964019123")), "18", root, ",".join(BANS)], text=True))
            assert report["passed"] and len(report["near"]) == 36
            assert report["root"] == root.split("/")
            if cmd[0] != "node":
                assert report["padding"]["pairs"] == 2500
    return dict(scope="guard only", roots=roots, bans=BANS, max="(618245-2348*sqrt(10))/140430",
                stems=STEMS, common_period=selective.PERIOD, windows=windows, padding_pairs=2500)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    os.environ.pop("PYTHONOPTIMIZE", None)
    print(json.dumps(check(["111211/121121", "111211/12113", "12112/11122"]), indent=2))
