"""Pressure sign checks on the ordinary graph in sites.json."""
from fractions import Fraction as F
from pathlib import Path
import sys
import json

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-rational-variation"))
import polynomial
import residual


def main():
    adj=json.loads((HERE/"sites.json").read_bytes())["ordinary"]
    results=[]
    for t,sign in (("0.68300498063",1),("0.68300498065",-1)):
        data=polynomial.test(adj,F(t),sign,23,170)
        results.append(dict(**data,second=residual.recompute(adj,data)))
    return results


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(main(),indent=2))
