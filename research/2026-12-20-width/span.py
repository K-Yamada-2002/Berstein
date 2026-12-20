"""Continue a fixed table to 4.52 using a separate threshold for each entry."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
import lzma
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from chart import Chart, digits
from verify import Binding, GUARD, PY, inward, run, verify

HERE = Path(__file__).resolve().parent
TOP = F("4.52")


def guard(c, pair, level, radius):
    # Above the background a full finite check suffices, including all
    # ordinary windows. No special treatment of periodic tails is used here.
    a,b = pair
    assert all(c.lg.scan(digits(w)) is not None for w in pair)
    args = str(level), radius, a+"/"+b, ",".join(c.bans)
    py = json.loads(run(*PY, GUARD/"finite-guard.py", *args))
    js = json.loads(run("node", GUARD/"check-directed.mjs", *args))
    for result in (py,js):
        assert result["passed"] and result["root"] == pair
        assert F(result["threshold"]) == level and result["radius"] == radius
        assert result["bans"] == list(c.bans)
        near = result["near"]
        assert len(near) == 2*radius
        assert {t["position"] for t in near} == set(range(-radius,radius+1))-{0}
    assert py["bulk"]["passed"] and all(t["passed"] for t in py["near"])
    return (py["bulk"]["cases"] + sum(t["cases"] for t in py["near"]),
            js["bulk"]["visits"] + sum(t["visits"] for t in js["near"]))


def connect(bind, pairs, start, top, radius, check=guard):
    front = start
    visits = [0,0]
    digest = sha256()
    minimum = None
    for pair in pairs:
        assert front < top
        # Start the next piece at an exact decimal within the current cover.
        level = F(inward(front,False,13))
        candidates = [(h,l,r) for l,h,r in bind.bands(*pair) if l<=level and front<h]
        assert candidates, (pair, level)
        right,left,record = max(candidates,key=lambda t:t[0])
        assert start <= level <= front < right
        for i,n in enumerate(check(bind.chart,pair,level,radius)):
            visits[i] += n
        margin = min(front-left,right-front)
        minimum = margin if minimum is None else min(minimum,margin)
        digest.update(json.dumps([record,str(level),str(right)],sort_keys=True).encode()+b"\n")
        front = right
    assert front >= top and minimum is not None
    return dict(count=len(pairs),distinct=len({tuple(p) for p in pairs}),
                radius=radius,near_positions_per_check=len(pairs)*2*radius,
                visits=visits,entry_sha256=digest.hexdigest(),
                min_overlap_and_advance=inward(minimum,False,24),
                last_bound=inward(front,False,24))


def extend(name, base):
    cfg = json.loads((HERE/(name+".json")).read_text())
    c = Chart(tuple(cfg["bans"]),cfg["width"],cfg["grid"],cfg["scale"],
              split=tuple(cfg.get("split",())), memory=cfg.get("memory",2),
              group=cfg.get("group",""))
    raw = (HERE/(name+".txt.xz")).read_bytes()
    assert sha256(raw).hexdigest() == cfg["sha256"]
    text = lzma.decompress(raw)
    assert base["rows_sha256"] == sha256(text).hexdigest()
    assert base["upper"] == cfg["upper"] and base["bans"] == list(c.bans)
    assert base["closure"]["failures"] == 0 and base["guards"]
    bind = Binding(c,text.splitlines(),cfg.get("slots",1))
    data = (HERE/(name+"-span.txt")).read_bytes()
    pairs = [line.split("/") for line in data.decode("ascii").splitlines()]
    assert all(len(p)==2 and all(w and set(w)<=set("123") for w in p) for p in pairs)
    extra = connect(bind,pairs,F(cfg["upper"]),TOP,cfg["guard_radius"])
    return dict(name=name,lower=base["lower"],upper="4.52",algebraic=base["algebraic"],
                initial_upper=base["upper"],initial_count=len(base["entries"]),
                closure=base["closure"],rows_sha256=base["rows_sha256"],
                pairs_sha256=sha256(data).hexdigest(),continuation=extra)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name",nargs="?",default="mix")
    args = parser.parse_args()
    with TemporaryDirectory() as d:
        tmp = Path(d)
        binary = tmp/"check"
        run(os.environ.get("CXX","c++"),"-std=c++17","-O3",HERE/"verify.cpp","-o",binary)
        base = verify(args.name,binary,tmp)
        # The receipt is a regression check, not an input to either proof.
        receipt = args.name+"-check.json" if args.name in ("bud","petal","mint") else "verification.json"
        assert base == json.loads((HERE/receipt).read_text())[args.name]
        print(json.dumps(extend(args.name,base),indent=2))


if __name__ == "__main__":
    main()
