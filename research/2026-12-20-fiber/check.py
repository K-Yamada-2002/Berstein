"""Recheck both witness sets, including seam, deviation, projection and dimension."""
from fractions import Fraction as F
import json
from pathlib import Path

from projection import binary, core
from transfer import verify

HERE = Path(__file__).resolve().parent
BOUNDS = {
    "fiber": ("0.24449384479379", "0.24449384479380"),
    "bin4": ("0.14333466819377", "0.14333466819378"),
}


def read_vector(name):
    path = HERE/(name+".txt")
    return [list(map(int,line.split())) for line in path.read_text().splitlines()]


def check(name):
    edges, stats = (core if name=="fiber" else binary)()
    vec = read_vector(name)
    assert len(vec)==len(edges) and all(len(row)==32 for row in vec)
    low,high = map(F,BOUNDS[name])
    assert high-low==F(1,10**14)
    stats["lower"] = verify(edges,vec,low,True)
    stats["upper"] = verify(edges,vec,high,False)
    stats["hole_exponent_upper"] = str((1-high)/(1-2*high))
    return stats


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions for the proof checks")
    print(json.dumps({name:check(name) for name in BOUNDS},indent=2))
