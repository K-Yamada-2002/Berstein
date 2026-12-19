"""Rule out a nonempty fixed mask at the stated parameters only."""
from hashlib import sha256
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from chart import Chart
from verify import run

HERE = Path(__file__).resolve().parent


def test(tmp, width, depth):
    cfg = json.loads((HERE / "bud.json").read_text())
    assert cfg["memory"] == 1 and cfg["group"] == "23"
    assert cfg["grid"] == 36 and cfg["width"] == 16 and cfg["scale"] == "0.75"
    assert cfg["ratio_parts"] == 48 and cfg["depth"] == 5
    assert cfg["bans"] == ["1313", "3131", "21312"]
    c = Chart(tuple(cfg["bans"]), width, cfg["grid"], cfg["scale"], memory=1)
    assert c.n == 10 and c.partial == [-1] * c.n
    rows = 2 * c.n * c.n * width
    graph, full = tmp / "chart", tmp / "all"
    c.write(graph, cfg["ratio_parts"])
    full.write_text(f"0 {c.grid}\n" * rows)
    counts = json.loads(run(tmp / "eliminate", graph, full, depth))
    assert 1 <= len(counts) <= 128 and counts[-1] == 0
    assert all(0 <= b <= a for a,b in zip([rows*c.grid]+counts, counts))
    return dict(width=width, rows=rows, digits=depth, initial=rows*c.grid,
                chart_sha256=sha256(graph.read_bytes()).hexdigest(),
                passes=len(counts), remaining=counts)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    with TemporaryDirectory() as path:
        tmp = Path(path)
        run(os.environ.get("CXX", "c++"), "-std=c++17", "-O3", HERE / "eliminate.cpp",
            "-o", tmp / "eliminate")
        result = [test(tmp, w, d) for w,d in [(16,5), (36,5), (16,6), (36,6)]]
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
