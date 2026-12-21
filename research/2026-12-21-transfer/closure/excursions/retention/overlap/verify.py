"""Rebuild the cp35 chart and check both dimension bounds with integers."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE.parent))
from threshold import A, B, CENTER, F, STATES, chart, gaps, verify as entrance
sys.path.pop(0)
sys.path.pop(0)


def constants(data):
    assert data["core"] == 63 and data["forced"] == 2
    assert data["min_width_2p40"] >= 1 << 26
    unit = data["unit"]
    assert len(data["peaks"]) == 16
    assert 200 * data["ratio"] <= 199 * unit
    for n, peak in enumerate([unit] + data["peaks"]):
        assert peak * 200**n <= 4 * unit * 199**n
    # Pure central runs.  (199/200) * 2^(14/2000) < 1.
    assert 199**2000 * 2**14 < 200**2000
    # Sparse exceptions.  A bad edge may be any nonempty pair.
    bad = sum((d + 1) * 3**d for d in range(1, 7))
    assert bad == 7107 and 1001**10000 > 2**14 * 1000**10000
    # (199/200 * 1001/1000 + 4*bad/10^8)^5000 < 10^-8.
    scale = 10**8
    num = 199 * 1001 * (scale // 200000) + 4 * bad
    assert num**5000 < scale**4999
    return dict(bad=bad, scale=scale, numerator=num)


def central(root, graph, rows):
    # The previous lower-bound verifier also emits its no-event column.
    exe = root/"stay"
    subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                    HERE.parent/"stay.cpp", "-o", exe], check=True)
    data = json.loads(subprocess.check_output([exe, graph, rows, "48", "44", "26000"],
                      input=" ".join(map(str, STATES)), text=True))
    assert data["pairs"] == 756 and data["unit"] == 1 << 30
    values = [r[0] for r in data["steps"][:26]]
    assert len(values) == 26 and values[-1] > data["unit"]
    path = "21/111 21232/111223 2123223/111223212 2123223332/111223212133".split()
    _, left, right = entrance(path, (A, B), CENTER, 0, CENTER)
    tests = gaps()
    entries = {}
    for f, name, limit in [(2, "tight.txt", "0.04265231"), (3, "narrow.txt", "0.150274244050")]:
        paths = (HERE.parent/name).read_text().splitlines()
        assert len(paths) == len(tests) == 284
        for line, gap in zip(paths, tests):
            entrance(line.split(), gap, F(limit), f, CENTER)
        entries[name] = max(len(row.split()) for row in paths)
    return dict(moves=data["moves"], steps=values, path=path,
                hull_1e18=[int(left*10**18), -int(-right*10**18//1)], latest=entries)


def verify():
    hub = chart.index[chart.key((2,) * 10)]
    x, y = chart.shapes[hub]
    q = 1 << 40
    assert (x + q + 1)**2 < 2*q*q < (y + q - 1)**2
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        graph, rows, exe = root/"chart", root/"rows", root/"ratio"
        chart.write(graph, 48)
        digest = sha256(graph.read_bytes()).hexdigest()
        assert digest == json.loads((HERE.parents[2]/"tests.json").read_text())["chart"]
        rows.write_text("\n" * (2 * chart.n**2 * chart.width))
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                        HERE/"ratio.cpp", "-o", exe], check=True)
        data = json.loads(subprocess.check_output([exe, graph, rows]))
        lower = central(root, graph, rows)
    return dict(chart=digest, hub=hub, graph=data, sparse=constants(data), lower=lower)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(verify(), indent=2))
