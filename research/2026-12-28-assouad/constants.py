"""Small rational inequalities for splits.md and middle.md.

With --replay check the first two pressure rows from their source.
This does not check the mathematical covering and iteration arguments.
"""
import argparse
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "2026-12-28-components"


def check_geometry():
    lo, hi = F(1, 4), F(4, 5)
    branches = [(1/(k+hi), 1/(k+lo)) for k in (1, 2, 3)]
    assert all(lo <= a < b <= hi for a, b in branches)
    gap = min(a-d for (a, b), (c, d) in zip(branches, branches[1:]))
    assert gap == F(9, 182) and gap/4 > F(1, 100)
    eps = F(1, 32)
    margin = 1-2*eps
    assert margin == F(15, 16) and F(400, 1024) < margin
    assert 1+(1+2*eps)/margin < 3
    early = (1-F(3, 9))*margin
    late = margin - F(32, 9)*200**2/10**6
    assert late > F(3, 4)
    assert min(early, late) - eps > F(1, 2)
    assert 2+F(1, 16)+F(1, 2) < 4
    assert 1-eps-2*F(1, 16) > F(1, 4)
    assert 1+eps+2*F(1, 16) < 2
    # Four points with Delta>=31 eps, upper.md.
    assert F(1,31) + (1+F(1,31))/9 < F(1,4)
    assert 2+(1+eps)/16 < 4 and (1+eps)*F(9,8) < 2
    print(f"digit gap {gap}, early decrease >= {early} r, late >= {late} r")


def check_pressure(replay):
    data = json.loads((SOURCE/"prune.json").read_text())
    records = data["checks"][:2]
    assert data["unit"] == 10**35 and data["margin"]*10**17 == data["unit"]
    assert data["scale"] == 10**10 and data["depth"] + data["extra"] == 24
    if replay:
        spec = spec_from_file_location("prune", SOURCE/"prune.py")
        engine = module_from_spec(spec)
        spec.loader.exec_module(engine)
    for f, row in enumerate(records, 1):
        assert row["alphabet"] == 3 and row["first"] == f
        a, b = F(row["lower"], 10**5), F(row["upper"], 10**5)
        assert a < F("4.127328") < F("4.216371") < b
        assert row["weight_power"] == [3, 25]
        assert row["past"] <= 11 and row["horizon"] <= 10
        if replay:
            actual = engine.verify(3, f, row["lower"], row["upper"])
            assert json.loads(json.dumps(actual)) == row
            print(f"pressure row {f} replayed", flush=True)
    assert [row["psum"] for row in records] == [9999962915, 9999505584]
    rho = F(max(row["psum"] for row in records), data["scale"])
    assert F(4, 5)**3 < rho**25 < 1
    # exp(3)>16 from its series, exp(x)<=1/(1-x) on [0,1).
    assert 1+3+F(9, 2)+F(27, 6)+F(81, 24) > 16
    loss = F(1, 10**8)
    rho0 = rho/(1-3*34*loss)
    assert 0 < rho < rho0 < 1
    print(f"weight sum <= {rho}, relaxed sum <= {rho0} at {F(3,50)-loss}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    check_geometry()
    check_pressure(args.replay)
