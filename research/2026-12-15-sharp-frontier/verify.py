"""Sharpen #86 by reusing its fixed closure and rechecking the new entry and guard."""
import argparse
import base64
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
import lzma
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-14-left-guard-branches"
sys.path.insert(0, str(HERE.parent / "2026-12-12-period12"))
import selective

LOW = Q("4.343891464532065089")
INWARD = "4.343891464532065090"
STEMS = ("11111113121113123313", "121113123313")
ROOT = ("11132", "122112")
REPORT = "eed27f2e77106061a72084488f3a2876c4dce44fe200cfba953ea1ffa419a4bc"


def inherited(full):
    # The original table proof is target-independent within the adopted atom.
    receipt = (BASE / "verification.json").read_bytes()
    assert sha256(receipt).hexdigest() == REPORT
    old = json.loads(receipt)
    if full:
        os.environ.pop("PYTHONOPTIMIZE", None)
        actual = subprocess.check_output([sys.executable, "-B", BASE / "verify.py"])
        assert json.loads(actual) == old
    assert old["closure"]["rows"] == 158445613 and old["closure"]["failures"] == 0
    assert old["guard"]["padding_pairs"] == 76**2
    assert old["entry"]["exact"] and old["entry"]["root_rows"] == 1
    row, = json.loads((BASE / "chain.json").read_text())["chain"]
    assert row[:2] == old["entry"]["interval"] == [str(Q(old[k])) for k in ("lower", "upper")]
    assert row[2:] == [*ROOT, 5344, -42, 13, (5344*311+113)*64+13, 13]
    parts = sorted(BASE.glob("rows.xz.b64.part-*"))
    raw = lzma.decompress(base64.b64decode(b"".join(p.read_bytes() for p in parts)))
    assert len(raw) == 144**2 * 155 * 8 and sha256(raw).hexdigest() == old["mask_sha256"]
    i = 8*(5344*155 + 155-42)
    assert int.from_bytes(raw[i:i+8], "little") & (1 << 13)
    assert Q(INWARD) < Q(old["lower"]) < Q(old["upper"])
    return old


def edge(bans):
    # A legal completion bounds the minimum from above. A finite outer
    # cover bounds the maximum from above even if some leaves are dead.
    lo, hi = 3, 3
    for arm, witness in zip(ROOT, ("1311", "3132")):
        def legal(w):
            return all(b not in w for b in bans)
        assert legal(arm+witness+"2"*max(map(len, bans)))
        lo += selective.cylinder(arm+witness)[1]
        hi += max(selective.cylinder(arm+w)[1]
                  for w in map("".join, product("123", repeat=4)) if legal(arm+w))
    upper = (51*lo + 13*hi)/64
    assert upper < LOW
    return str(upper)


def main(full):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    old = inherited(full)
    bans = old["guard"]["bans"]
    t = Q(-5, 3), Q(2, 3)
    assert 10*t[1]**2 > t[0]**2 and selective.prepend("2313", t) == t
    (a, u), (b, v) = [selective.prepend(w, t) for w in STEMS]
    x, y = 3+a+b, u+v
    assert (x, y) == (Q(642178711921760, 147834350449265), -Q(739606324, 147834350449265))
    assert LOW < Q(INWARD) < x and y < 0
    assert (x-Q(INWARD))**2 < 10*y*y < (x-LOW)**2
    guard = selective.verify_guard(["/".join(ROOT)], bans, STEMS, LOW, radius=9)
    print(json.dumps(dict(date="2026-12-15", lower_inward_decimal=INWARD,
        lower_exact="(642178711921760-739606324*sqrt(10))/147834350449265",
        upper=old["upper"], entry_left_edge_upper=edge(bans), stems=STEMS,
        period="2313", sharp_guard=guard, bans=bans, inherited_report_sha256=REPORT,
        inherited_closure=old["closure"], inherited_padding_pairs=old["guard"]["padding_pairs"],
        mask_sha256=old["mask_sha256"], graph_sha256=old["graph_sha256"]), indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true", help="also rerun the entire #86 verifier")
    main(parser.parse_args().full)
