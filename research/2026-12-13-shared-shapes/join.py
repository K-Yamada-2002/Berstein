"""Check the rational overlaps, relying on the separate inclusion proofs."""
from fractions import Fraction as F
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def join():
    ledger = json.loads((ROOT/"data/intervals.json").read_text())
    assert list(map(F, ledger["target"])) == [F("4.1"), F("4.52")]
    result = json.loads((HERE/"verification.json").read_text())
    projections = [p for r in result["results"].values() for p in r["projections"]]
    edge = F("4.1")
    for p in projections:
        assert F(p["start"]) == edge < F(p["stop"])
        edge = F(p["stop"])
    assert F(result["tolerance"]) == F(1, 10**11)
    exact = json.loads((HERE.parent/"2026-12-13-ten-letter"/"verification.json").read_text())
    assert F(exact["lower_inward_decimal"]) < edge < F(exact["upper"])
    edge = F(exact["upper"])
    chain = []
    while edge < F("4.52"):
        choices = [r for r in ledger["intervals"]
                   if r["status"] in ("verified", "upstream-reported")
                   and F(r["lower"]) <= edge < F(r["upper"])]
        assert choices, edge
        row = max(choices, key=lambda r: F(r["upper"]))
        assert (ROOT/row["proof_path"]).is_file()
        edge = F(row["upper"])
        chain.append(row["id"])
    assert edge >= F("4.52")
    return dict(window=["4.1", "4.52"], strict_gap_bound=str(2*F(result["tolerance"])),
                prior_inclusion_records=chain)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    print(json.dumps(join(), indent=2))
