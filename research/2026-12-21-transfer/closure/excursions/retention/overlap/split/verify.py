"""Certify two-sided recurrence bounds for the cp35 height intervals."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from threshold import F, STATES, chart, gaps, verify as entrance
sys.path.pop(0)


def build(tmp, name):
    exe = tmp/name
    subprocess.run([os.environ.get("CXX", "c++"), "-O3", "-Wall", "-Wextra",
                    "-std=c++17", HERE/(name + ".cpp"), "-o", exe], check=True)
    return exe


def upper(tmp, graph, rows):
    exe = build(tmp, "omit")
    tables = {}
    for letter in "ABC":
        row = json.loads(subprocess.check_output([exe, graph, rows, letter]))
        assert row["core"] == 63 and row["forced"] == 2
        assert row["min_width_2p40"] >= 1 << 26
        unit = row["unit"]
        assert len(row["peaks"]) == 16 and 125*row["ratio"] <= 123*unit
        for n, peak in enumerate([unit] + row["peaks"]):
            assert peak * 125**n <= 5 * unit * 123**n
        tables[letter] = row

    for direction in ("forward", "reverse"):
        row = json.loads(subprocess.check_output([exe, graph, rows, direction]))
        assert row["core"] == 63 and row["forced"] == 2
        assert row["min_width_2p40"] >= 1 << 26 and row["shortened"] == 0
        assert len(row["peaks"]) == 18
        unit = row["unit"]
        assert row["peaks"][-1] * 1000**18 < unit * 957**18
        for n, peak in enumerate([unit] + row["peaks"]):
            assert peak * 1000**n <= 6 * unit * 957**n
        tables[direction] = row

    # Hausdorff exponent 1997/2000 when one band is omitted.
    assert 123**2000 * 2**42 < 125**2000
    # Exponent 9999/10000 with up to n/1500 + 1 changes of omitted band.
    assert 2**14 * 1000**10000 < 1001**10000
    # An exceptional step may vanish after forced digits are read ahead.
    bad = sum((d+1) * 3**d for d in range(7))
    assert bad == 7108
    x = F(1, 10**9)
    base = F(123, 125)*F(1001, 1000) + 45*bad*x
    assert base**1500 < x
    # Up to N/500 exceptions to cyclic runs, either direction and five pieces.
    y = F(1, 10**8)
    cycle = F(957, 1000)*F(1001, 1000) + 60*bad*y
    assert cycle**500 < y
    return dict(tables=tables, weighted_base=str(base), cycle_base=str(cycle))


def lower(tmp, graph, rows):
    exe = build(tmp, "visit")
    data = json.loads(subprocess.check_output(
        [exe, graph, rows, "32", "72", "60000"], text=True,
        input=" ".join(map(str, STATES))))
    assert data["unit"] == 1 << 30 and data["pairs"] == 756
    assert len(data["steps"]) == 19 and all(len(v) == 16 for v in data["steps"])
    assert data["steps"][12][7] > data["unit"]
    assert data["steps"][18][15] > data["unit"]

    cases = gaps()
    paths = (ROOT/"early.txt").read_text().splitlines()
    assert len(paths) == len(cases) == 284
    h = F(3, 50)
    for gap, line in zip(cases, paths):
        entrance(line.split(), gap, h, 2, h)
    local = (485843767065*10**56, 485843767098*10**56)
    assert cases[260][0] < local[0] < local[1] < cases[260][1]
    entry = (ROOT/"early-local.txt").read_text().split()
    entrance(entry, local, h, 2, h)
    return dict(branching=data, gaps=len(cases),
                latest=max(len(row.split()) for row in paths), local=len(entry))


def verify():
    hub = chart.index[chart.key((2,) * 10)]
    a, b = chart.shapes[hub]
    q = 1 << 40
    assert (a + q + 1)**2 < 2*q*q < (b + q - 1)**2
    with TemporaryDirectory() as folder:
        tmp = Path(folder)
        graph, rows = tmp/"chart", tmp/"rows"
        chart.write(graph, 48)
        digest = sha256(graph.read_bytes()).hexdigest()
        assert digest == json.loads((ROOT.parents[1]/"tests.json").read_text())["chart"]
        rows.write_text("\n" * (2 * chart.n**2 * chart.width))
        return dict(chart=digest, hub=hub, upper=upper(tmp, graph, rows),
                    lower=lower(tmp, graph, rows))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(verify(), indent=2))
