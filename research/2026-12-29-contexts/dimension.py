"""Compute two strict pressure bounds on the reachable 11-rule graph."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"2026-12-28-rational-variation"))
from polynomial import test


def check():
    graph = subprocess.check_output([sys.executable,"-BS",str(HERE/"positions.py"),"--graph"])
    rows = json.loads(graph)
    bounds = (("0.682993240231",1), ("0.682993240232",-1))
    return [test(rows,F(s),d,24,310) for s,d in bounds]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable Python assertions")
    if sys.argv[1:] == ["--cross"]:
        from residual import recompute
        data = json.loads((HERE/"pressure.json").read_text())
        rows = json.loads(subprocess.check_output([
            sys.executable,"-BS",str(HERE/"positions.py"),"--graph"]))
        assert [(F(x["tested"]),x["test"]) for x in data] == [
            (F("0.682993240231"),"lower"), (F("0.682993240232"),"upper")]
        print(json.dumps([recompute(rows,d) for d in data],indent=2))
    else:
        print(json.dumps(check(),indent=2))
