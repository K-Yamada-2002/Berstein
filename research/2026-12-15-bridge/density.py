"""Recheck the five-ban levels on the original entry and its one-exception variant."""
import argparse
from fractions import Fraction as Q
import json
import os
from math import ceil, floor
from pathlib import Path
import sys
import tempfile

import corner

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-15-wide-step"
sys.path.insert(0, str(BASE))
import verify as finite

ENDS = ["4.343098", "4.34344", "4.34393", "4.34432", "4.344697"]
SHARDS = [("4.343094","4.34309738"),("4.34309783", ENDS[0]), *zip(ENDS, ENDS[1:])]
B = 10**16
ROOT = ("12211/11132",)


def projector(lang, factor=B):
    assert lang == "upper"
    source = (finite.SHARED/"cover.cpp").read_text()
    for old, new in [("N<=30", "N==34"),
                     ("factor<=10000000000000LL", f"factor=={factor}LL"),
                     ("count>3200000", "count>500000")]:
        assert source.count(old) == 1
        source = source.replace(old, new)
    Path("project.cpp").write_text(source)
    finite.driver.build("project.cpp", "project")


def bridge(table, result):
    driver = finite.driver
    meta = json.loads(Path("graph.json").read_text())
    assert set(meta["forbidden"]) == corner.FIVE
    assert driver.digest(table) == result["levels_sha256"]
    assert driver.digest("graph.dat") == result["graph"]
    left,right = corner.repair()
    # Only the part after the second mark must avoid the five bans.
    # The matrix and parity still belong to the entire physical word.
    def encode(word,suffix):
        assert word.endswith(suffix) and len(suffix)>=2 and corner.legal(suffix)
        ctx=max((s for s in meta["live_contexts"] if suffix.endswith(s)),key=len)
        i=meta["geometry"].index([ctx,len(word)%2,word[-2:]])
        return [word,*driver.matrix(word),i]
    arms = encode(left,left[7:])+encode(right,right)
    menu = "1\n"+" ".join(map(str,arms))+"\n0\n"
    gap = corner.finite_gap(False,(4,2))
    a,b = Q("4.34309737"),Q("4.34309785")
    factor = 5*10**18
    assert Q("4.34")<a-Q(1,factor)<a<Q(gap["lower"])<Q(gap["upper"])+Q(1,10**17)<b
    assert Q(SHARDS[0][0])<a<Q(SHARDS[0][1])<Q(SHARDS[1][0])<b<Q(SHARDS[1][1])
    lo,hi = floor((a-3)*driver.U),ceil((b-3)*driver.U)
    projector("upper",factor)
    output = driver.run("./project","graph.dat",table,str(factor),str(lo),str(hi),
                        str(result["depth"]),input=menu)
    line,uses = output.splitlines()
    count,peak,mn,mx,nodes,visits,end = map(int,line.split())
    assert end>=hi and int(uses)==count and 0<=mn<=mx<=result["depth"]
    assert driver.digest(table) == result["levels_sha256"]
    return dict(start=str(a),stop=str(b),arms=arms,bands=count,peak=peak,min_level=mn,
                max_level=mx,nodes=nodes,visits=visits,end=end,
                distance_at_most=str(Q(1,factor)),gap_at_most=str(Q(2,factor)))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert sys.byteorder == "little"
    os.environ.pop("PYTHONOPTIMIZE", None)
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path)
    args = parser.parse_args()
    table = args.table.resolve() if args.table else None
    finite.compile_projector = projector
    finite.PRECISION["upper"] = B
    finite.WINDOWS["upper"] = [(a, b, "4.3260193", ROOT) for a, b in SHARDS]
    assert Q(ENDS[0]) < Q("4.343461952988399152") < Q("4.343891464532065090") < Q(ENDS[-1])
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        result = finite.verify("upper", table)
        result["bridge"] = bridge(table or Path("levels"),result)
        os.chdir(HERE)
    result["guards_all"] = corner.guards()
    previous = json.loads((BASE/"verification.json").read_text())["upper"]
    for key in ("graph", "geometry", "bans", "depth"):
        assert result[key] == previous[key]
    # Discovery need not produce the same table on every compiler. The
    # complete exact checker above must accept the actual table used.
    assert result["finite_check"]["geometries"] == previous["finite_check"]["geometries"]
    assert result["finite_check"]["failures"] == 0
    assert result["distance_at_most"] == str(Q(1,B))
    result["original_entry_bands"] = sum(row["bands"] for row in result["projections"])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
