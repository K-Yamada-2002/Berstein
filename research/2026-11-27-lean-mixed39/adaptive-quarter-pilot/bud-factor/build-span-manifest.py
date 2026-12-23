"""Regenerate the inward Bud entry chain and its exact guard trees.

Inputs: pinned main checkout and the existing guard-tree-reference.cjs.
The search and this generator are untrusted; AdaptiveBudSpan checks the
result independently, including all row bindings, heights, and guards.
"""
from decimal import Decimal
from fractions import Fraction as F
import json
import lzma
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
main = Path(sys.argv[1]).resolve()
guard_source = Path(sys.argv[2]).resolve()
work = main / "research/2026-12-20-width"
sys.path.insert(0, str(work))
from chart import Chart
from verify import Binding, inward

cfg = json.loads((work / "bud.json").read_text())
chart = Chart(tuple(cfg["bans"]), cfg["width"], cfg["grid"], cfg["scale"],
              split=tuple(cfg.get("split", ())), memory=cfg.get("memory", 2),
              group=cfg.get("group", ""))
bind = Binding(chart, lzma.decompress((work / "bud.txt.xz").read_bytes()).decode().splitlines())
front = F("4.37739")
margin = Decimal("0.00000000001")
entries = []
for i, line in enumerate((work / "bud-span.txt").read_text().splitlines()):
    pair = line.split("/")
    level = F(inward(front, False, 13))
    right, left, record = max((h,l,r) for l,h,r in bind.bands(*pair) if l<=level and front<h)
    if bind.side(pair[0])[4][0] < bind.side(pair[1])[4][0]:
        pair = pair[::-1]
    low = Decimal(inward(level, True, 13)) - (margin if i else 0)
    high = Decimal(inward(right, False, 13)) - margin
    entries.append((record["cell"], *pair, *record["run"], int(low*10**13), int(high*10**13)))
    front = right
assert len(entries) == 197
source = guard_source.read_text()
a, b = source.index("const profiles = ["), source.index("];")
profiles = ",\n".join(f'  ["Entry{i}","{e[1]}","{e[2]}","1313 3131 21312",{e[5]}n]' for i,e in enumerate(entries))
source = ("const profiles = [\n"+profiles+source[b:]).replace("10n ** 12n", "10n ** 13n")
with TemporaryDirectory() as directory:
    p = Path(directory) / "guards.cjs"
    p.write_text(source)
    output = subprocess.check_output(["node", str(p), "--emit"], text=True).splitlines()
guards = [json.loads(line)["trees"] for line in output[1::2]]
assert len(guards) == len(entries)
for e, trees in zip(entries, guards):
    assert [k for k,_ in trees] == [None,*range(-20,0),*range(1,21)]
    print(*e)
    for _,tree in trees:
        print(tree)
