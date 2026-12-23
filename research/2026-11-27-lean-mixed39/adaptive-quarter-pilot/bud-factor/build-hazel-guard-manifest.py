"""Extract the initial and continuation entry profiles for Hazel.

The original Binding is used solely to choose candidate rows and the inner
height ranges. These geometric inputs are not independently Lean checked
by the guard-only verifier. Its soundness theorem states the missing
continued-fraction realization premise explicitly.
"""
from fractions import Fraction as F
from hashlib import sha256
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

cfg = json.loads((work / "hazel.json").read_text())
raw = (work / "hazel.txt.xz").read_bytes()
assert sha256(raw).hexdigest() == cfg["sha256"]
table = lzma.decompress(raw)
assert sha256(table).hexdigest() == json.loads((work / "hazel-span.json").read_text())["rows_sha256"]
chart = Chart(tuple(cfg["bans"]), cfg["width"], cfg["grid"], cfg["scale"],
              split=tuple(cfg.get("split", ())), memory=cfg.get("memory", 2),
              group=cfg.get("group", ""))
bind = Binding(chart, table.splitlines())
assert sha256((work / "hazel-span.txt").read_bytes()).hexdigest() == json.loads((work / "hazel-span.json").read_text())["pairs_sha256"]
pairs = cfg["roots"] + [line.split("/") for line in (work / "hazel-span.txt").read_text().splitlines()]
scale = 10**13
start = F("4.311899782451")
front = start
entries = []
for i, pair in enumerate(pairs):
    if i == len(cfg["roots"]):
        # Follow the archived continuation exactly rather than greedily
        # skipping any narrower root band at the original join.
        assert front >= F(cfg["upper"])
        front = F(cfg["upper"])
    level = F(inward(front, False, 13))
    right, left, record = max((h,l,r) for l,h,r in bind.bands(*pair) if l<=level and front<h)
    if bind.side(pair[0])[4][0] < bind.side(pair[1])[4][0]:
        pair = pair[::-1]
    low = F(inward(level, True, 13)) - (F(1,10**11) if i else 0)
    high = F(inward(right, False, 13)) - F(1,10**11)
    assert left <= low < high <= right, (i, pair, left, low, high, right)
    if i:
        assert low <= F(entries[-1][6],scale) <= high
    entries.append((record["cell"], *pair, *record["run"], int(low*scale), int(high*scale)))
    front = right
assert len(entries) == 810
assert F(entries[-1][6],scale) > F("4.52")
source = guard_source.read_text()
a, b = source.index("const profiles = ["), source.index("];")
profiles = ",\n".join(f'  ["Hazel{i}","{e[1]}","{e[2]}","{" ".join(cfg["bans"])}",{e[5]}n]' for i,e in enumerate(entries))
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
