"""Replay using the reviewed width verifier, then the simultaneous strategy."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import sys

import reach
import windows

HERE = Path(__file__).resolve().parent
WIDTH = HERE.parent/"2026-12-20-width"
sys.path.insert(0,str(WIDTH))
import departure as base

START = F("4.3118997824499431300111733")
TOP = F("4.312")
CEILING = F("4.31189978244994313001117328")


def finish(tmp, original, stats, residual):
    cfg,c,bind,chart,rows = base.data(tmp)
    assert cfg == windows.cfg
    assert original == json.loads((WIDTH/"verification.json").read_text())["hazel"]
    assert original["closure"]["failures"] == 0
    assert stats["active"] == base.cycle(c,cfg["period"])
    assert stats["active"] == {str(i):int(w[0]) for i,w in reach.TAIL.items()}
    assert stats["rows"] == 392184 and stats["atoms"] == 71423449
    layers = stats["layers"]
    assert len(layers)==13 and layers[-1]["missing"]==layers[-1]["incomplete"]==0
    counts = {i:[0,0] for i in range(6,14)}
    for line in residual.read_text().splitlines():
        p,row,*runs = map(int,line.split())
        counts[p][0] += 1
        counts[p][1] += sum(b-a for a,b in zip(runs[::2],runs[1::2]))
    for i,layer in enumerate(layers,1):
        assert layer["digits"] == min(i+3,8) and layer["layer"] == i
        if i>=6:
            assert counts[i] == [layer["incomplete"],layer["missing"]]
    trace = reach.bound(chart,residual)
    assert trace["maximum"] == 19
    assert CEILING < START < TOP
    assert (13369-2769*(START+F(53,10**19)))**2 > 10*452**2
    entry = bind.chain(cfg["roots"][:1],START,TOP)
    assert entry == original["entries"][:1]
    assert cfg["roots"][0]==["111111","1231"]
    assert bind.side("1231")[0]==32 and reach.TAIL[32]=="3231"
    assert 3+len(layers)+2<20
    guard = windows.check(20,CEILING)
    assert F(guard["largest_bound"]) <= CEILING
    # Independently test that every suffix can be followed by a short
    # pad and the all-two ray. Each new ban would have to use a prefix.
    prefixes = {w[:j] for w in c.bans for j in range(len(w)) if windows.legal(w[:j])}
    pads = {}
    for w in sorted(prefixes):
        pads[w] = next(z for z in ["",*"123"]+[a+b for a in "123" for b in "123"]
                       if windows.legal(w+z+"2"*9))
    assert max(map(len,c.bans)) == 9
    assert all(windows.legal(x+a+"2"*9+b[::-1]+y[::-1])
               for x,a in pads.items() for y,b in pads.items())
    return dict(original=original["closure"],strategy=stats,
                residual_sha256=sha256(residual.read_bytes()).hexdigest(),
                trace=trace, obstruction=windows.obstruction(), root=entry, guard=guard, pads=pads,
                lower=str(START), upper=str(TOP))


def main():
    if not __debug__:
        raise SystemExit("enable assertions")
    with TemporaryDirectory() as d:
        tmp = Path(d)
        original = json.loads(base.run(*base.PY, WIDTH/"verify.py", "hazel"))["hazel"]
        cfg,c,bind,chart,rows = base.data(tmp)
        binary,residual = tmp/"both",tmp/"residual"
        base.run(os.environ.get("CXX","c++"),"-std=c++17","-O3",HERE/"both.cpp","-o",binary)
        stats = json.loads(base.run(binary,chart,rows,24,4,residual))
        print(json.dumps(finish(tmp,original,stats,residual),indent=2))


if __name__ == "__main__":
    main()
