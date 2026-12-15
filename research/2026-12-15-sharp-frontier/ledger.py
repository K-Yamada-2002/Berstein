"""Check rounding and overlaps, retaining the provenance of the final segment."""
import ast
from fractions import Fraction as Q
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    enclose = runpy.run_path(str(HERE.parent / "2026-12-13-codex-integration/audit-registry.py"))["enclose"]
    report = json.loads((HERE / "verification.json").read_text())
    rows = json.loads((HERE.parents[1] / "data/intervals.json").read_text())["intervals"]
    by_id = {r["id"]: r for r in rows}
    new = by_id["sharp-frontier-20261215"]
    previous = by_id["left-guard-branches-20261214"]
    assert new["lower"] == report["lower_inward_decimal"]
    assert new["upper"] == report["upper"] and new["forbidden_words"] == report["bans"]
    a, b = enclose(ast.parse(report["lower_exact"], mode="eval").body)
    x = Q(new["lower"])
    assert x-Q(1, 10**18) < a <= b < x < Q(previous["lower"]) < Q(new["upper"])
    for row in sorted(rows, key=lambda r: Q(r["lower"])):
        if row["status"] == "verified" and Q(row["lower"]) <= x:
            x = max(x, Q(row["upper"]))
    assert x >= Q("4.51125527")
    top = by_id["lower-31313-13131-20261015"]
    assert top["status"] == "upstream-reported"
    assert Q(top["lower"]) < x and Q(top["upper"]) == Q("4.52")
    print("Inward rounding and overlap through the upstream segment passed.")


if __name__ == "__main__":
    main()
