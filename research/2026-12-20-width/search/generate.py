"""Optional floating-point search. The proof checker never calls this file."""
import argparse
from hashlib import sha256
import json
import lzma
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(BASE))
import chart
sys.path.pop(0)

# Precision, sample depth, sweeps, use near-end cuts, shape and ratio parts,
# subdivision limit, maximum box sweeps. One recipe runs at a time.
RECIPES = {
    "nine":  (48, 6, 28, 0, 4, 12, 192, 65),
    "short": (48, 6, 25, 0, 8, 24, 512, 72),
    "trim":  (48, 7, 25, 0, 8, 24, 384, 80),
    "five":  (40, 8, 40, 1, 8, 32, 560, 80),
    "spur":  (40, 8, 36, 1, 8, 32, 560, 80),
    "mix":   (40, 8, 36, 1, 8, 32, 560, 60),
    "iris":  (48, 5, 28, 0, 4, 8, 192, 60),
    "bud":   (40, 5, 35, 1, 8, 24, 420, 54),
    "mint":  (40, 5, 37, 1, 32, 192, 8192, 30),
    "petal": (40, 5, 27, 1, 8, 24, 420, 55),
}


def input_file(name, path, precision=None, ordinary=False):
    cfg = json.loads((BASE / (name+".json")).read_text())
    # The first three exploratory runs used a finer axis grid.
    original = chart.UNIT
    try:
        chart.UNIT = 1 << (precision or RECIPES[name][0])
        c = chart.Chart(tuple(cfg["bans"]), cfg["width"], cfg["grid"], cfg["scale"],
                        split=tuple(cfg.get("split", ())), memory=cfg.get("memory", 2),
                        group="" if ordinary else cfg.get("group", ""))
        with path.open("w") as out:
            print(c.n, chart.UNIT, file=out)
            for i, (row, r, ends) in enumerate(zip(c.edges, c.shapes, c.ends)):
                word = "".join(map(str, c.reps[i])) if i < len(c.reps) else "-"
                print(*row, *r, *ends, word, c.partial[i], file=out)
            if c.group == "23+12":
                print(*c.second, file=out)
    finally:
        chart.UNIT = original
    return cfg


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", choices=RECIPES)
    parser.add_argument("--output", type=Path, help="Save the plain text rows in a new file")
    args = parser.parse_args()
    if args.output and args.output.exists():
        parser.error("The output file already exists")
    name = args.name
    _, depth, sweeps, end, shapes, parts, limit, boxes = RECIPES[name]
    with TemporaryDirectory() as d:
        root = Path(d)
        graph, binary, result = root/"graph", root/"discover", root/"table"
        cfg = input_file(name, graph)
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++20", "-O3",
                        HERE/"discover.cpp", "-o", binary], check=True)
        command = [binary, graph, cfg["width"], cfg["scale"], cfg["grid"], cfg["depth"],
                   shapes, parts, limit, boxes, depth, sweeps, end, result]
        if name == "iris":
            # Initialize from a coarser chart. Only the final table at
            # the new scale and depth enters the independent checker.
            start = root/"initial"
            command[3],command[5],command[13] = "2.8",5,start
            subprocess.run(list(map(str,command)),check=True)
            input_file(name,graph,precision=40)
            command[3],command[5],command[13] = cfg["scale"],5,result
            command.extend([cfg["slots"],start])
        subprocess.run(list(map(str, command)), check=True)
        data = result.read_bytes()
        if name in ("spur", "mix"):
            # One atom of the floating-point result did not pass the integer
            # check. Delete just this atom, then compare the entire table.
            lines = data.splitlines(keepends=True)
            row, before, after = {
                "spur": (579456, b"49 53 ", b"49 52 "),
                "mix": (519777, b"47 97 ", b"47 95 96 97 "),
            }[name]
            assert lines[row].count(before) == 1
            lines[row] = lines[row].replace(before, after)
            data = b"".join(lines)
        if args.output:
            with args.output.open("xb") as out:
                out.write(data)
        print("Raw rows SHA-256", sha256(data).hexdigest())
        if data != lzma.decompress((BASE/(name+".txt.xz")).read_bytes()):
            raise SystemExit("Different candidate. Recheck it separately before drawing conclusions.")
        print("Matches the uncompressed rows of", name)


if __name__ == "__main__":
    main()
