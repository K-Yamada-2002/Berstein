"""Rejection controls for the second calculation. No proposal files are edited."""
from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path

from independent import inspect


def expect_failure(description, record, error):
    try:
        inspect(record)
    except error:
        print(description, error.__name__)
        return
    raise AssertionError("accepted control "+description)


if __name__ == "__main__":
    rows = json.loads(Path(__file__).with_name("verification.json").read_text())
    zero, steep = rows[:2]
    assert not zero["vertical"] and steep["vertical"]
    for r in (zero, steep):
        inspect(r)
    r = deepcopy(zero)
    r["paired"]["forbidden"].append("222")
    expect_failure("false necessary ban", r, AssertionError)
    r = deepcopy(steep)
    r["paired"]["forbidden"] = ["333333333"]
    expect_failure("insufficient safety constraints", r, AssertionError)
    r = deepcopy(steep)
    r["paired"]["entrance"][0] = "1111"
    expect_failure("short entrance", r, AssertionError)
    r = deepcopy(steep)
    r["s"] = "1/2"
    r["exponent"] = str(2*F(r["s"])-F(r["delta"]))
    expect_failure("overstrong single upper pressure", r, ArithmeticError)
    r = deepcopy(steep)
    r["delta"] = "9/10"
    r["exponent"] = str(2*F(r["s"])-F(r["delta"]))
    expect_failure("overstrong paired lower pressure", r, ArithmeticError)
