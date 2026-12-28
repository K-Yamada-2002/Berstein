"""Rebuild every mesh row and projected cover from scratch. No input cache."""
import argparse
from fractions import Fraction as F
import hashlib
import io
import json
from math import ceil, floor
import os
from pathlib import Path
import subprocess
import tempfile

import audit
import geometry

HERE = Path(__file__).resolve().parent
FIXED = {
    "2026-12-13-shared-shapes/entries.json":
        "c115e30c55d1cff11cec403a3c05feafbe078b488bbd2847b81b46ea98c09a1f",
    "2026-12-19-kf-obstructions/language.py":
        "25f21c6f531c758fdcb17e486220a0d37147b2455e0ee5317c15c5375c4c7465",
    "2026-12-20-width/chart.py":
        "1b48dd998d31956577b7bf3f5bc08520ec43c0cf3044a90b24570219c6307a56",
}
SPECS = {
    "five": ((22, 4, 3, 12, 22), 2*10**12+1),
    "one": ((24, 4, 3, 12, 24), 2*10**13+1),
    "fine": ((30, 4, 3, 12, 26), 2*10**13+1),
}
START, CUT, END = map(F, ("4.1", "4.217", "4.311783"))
V = geometry.V
EXTRA = ["11/112312", "121/23123", "1212/231211"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def windows(name):
    if name == "fine":
        ends = [START + j*F(3, 2000) for j in range(79)]
        caps = [1800000]*78
        assert ends[-1] == CUT
    elif name == "five":
        ends = [START + j*F(3, 1000) for j in range(40)]
        caps = [490000]*39
        assert ends[-1] == CUT
    else:
        assert name == "one"
        ends = [CUT, *map(F, ("4.235", "4.236066", "4.236070", "4.241", "4.27")), END]
        caps = [980000, 200000, 40000, 340000, 1400000, 2140000]
    assert len(caps)+1 == len(ends)
    return [(floor((a-3)*V), ceil((b-3)*V), k) for a, b, k in zip(ends, ends[1:], caps)]


def source(name):
    for path, checksum in FIXED.items():
        assert digest((HERE.parent/path).read_bytes()) == checksum
    params, B = SPECS[name]
    model = "five" if name == "fine" else name
    menu = geometry.entries(model)
    if name == "fine":
        menu.extend(EXTRA)
    assert len(set(menu)) == len(menu)
    guard = audit.audit(model, menu)
    assert F(guard["ceiling"])+F(1, B) < (START if model == "five" else CUT)
    file = io.StringIO()
    g, pairs = geometry.write(file, model, params, B, menu)
    assert len(pairs) == guard["entries"] and g.n == guard["states"]
    data = file.getvalue().encode("ascii")
    return data, dict(name=name, guard=guard, sha256=digest(data),
                      params=list(params), inverse=B, sources=FIXED)


def receipt(name, src, data):
    """Validate all subwindows, exact overlaps, budgets and accounting."""
    it = iter(data.decode("ascii").splitlines())

    def row(kind, length):
        cmd, *values = next(it).split()
        assert cmd == kind and len(values) == length
        return list(map(int, values))

    stride, bits, span, keep, end = src["params"]
    H = (end+2)*bits
    table = [row("level", 4) for _ in range(end+2)]
    assert [d for d,*_ in table] == list(range(bits, H+1, bits))
    start, stop = (CUT, END) if name == "one" else (START, CUT)
    reaches = floor((start-3)*V)
    entries = [0]*src["guard"]["entries"]
    levels = [0]*(H+1)
    cover = []
    for lo, hi, budget in windows(name):
        a, b, reach, count, visits, trials, pool, checksum = row("join", 8)
        assert (a, b) == (lo, hi) and a <= reaches and a < b <= reach
        assert 0 < count <= budget and 0 < visits and trials >= 0 and 0 < pool <= 680000
        reaches = max(reach, reaches)
        cover.append([a, b, reach, count, visits, trials, pool, checksum])
        for name0, aggregate in (("entries", entries), ("levels", levels)):
            items = row(name0, len(aggregate))
            assert min(items) >= 0 and sum(items) == count
            for j, v in enumerate(items):
                aggregate[j] += v
    assert next(it, None) is None and reaches >= ceil((stop-3)*V)
    assert sum(entries) == sum(levels) == sum(r[3] for r in cover)
    return dict(inputs=src, replay_sha256=digest(data), table=table, cover=cover,
                entries=entries, levels=levels, advances=sum(entries))


def build(tmp):
    out = Path(tmp)/"replay"
    subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                    "-Wall", "-Wextra", str(HERE/"replay.cpp"), "-o", str(out)], check=True)
    return out


def compute(name, exe, source_data):
    data, src = source_data
    args = [str(x) for w in windows(name) for x in w]
    if name == "fine":
        args.insert(0, "--wide-first")
    proc = subprocess.run([str(exe), *args], input=data, stdout=subprocess.PIPE, check=True)
    return receipt(name, src, proc.stdout)


def audit_fixed(name, src, obj):
    assert obj["inputs"] == src
    _, bits, _, _, end = src["params"]
    H = (end+2)*bits
    assert len(obj["levels"]) == H+1 and min(obj["levels"]) >= 0
    assert [d for d, *_ in obj["table"]] == list(range(bits, H+1, bits))
    assert len(obj["entries"]) == src["guard"]["entries"] and min(obj["entries"]) >= 0
    assert sum(obj["entries"]) == sum(obj["levels"]) == obj["advances"]
    assert sum(r[3] for r in obj["cover"]) == obj["advances"]
    assert len(obj["cover"]) == len(windows(name))
    start, stop = (CUT, END) if name == "one" else (START, CUT)
    assert obj["cover"][0][0] <= floor((start-3)*V)
    assert obj["cover"][-1][2] >= ceil((stop-3)*V)
    for (l, h, n), rec in zip(windows(name), obj["cover"]):
        a, b, f, count, visits, trials, pool, checksum = rec
        assert (l, h) == (a, b) and a < b <= f and 0 < count <= n
        assert 0 < visits and trials >= 0 and 0 < pool <= 680000 and 0 <= checksum < 2**64
    assert all(v[2] >= w[0] for v, w in zip(obj["cover"], obj["cover"][1:]))


def main():
    assert __debug__, "Enable Python assertions"
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--only", choices=tuple(SPECS))
    p.add_argument("--audit", action="store_true",
                   help="inputs, guards and receipt arithmetic only, no C++ induction or projection")
    args = p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        exe = None if args.audit else build(tmp)
        for name in ([args.only] if args.only else SPECS):
            sources = source(name)
            obj = json.loads((HERE/(name+".json")).read_text())
            audit_fixed(name, sources[1], obj)
            if exe:
                assert compute(name, exe, sources) == obj
            print(name, "input audit" if args.audit else "full replay",
                  len(obj["cover"]), obj["advances"], obj["replay_sha256"], flush=True)


if __name__ == "__main__":
    main()
