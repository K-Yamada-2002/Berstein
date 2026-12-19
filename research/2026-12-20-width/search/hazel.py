"""Optional finite stages that produced the hazel candidate, each with a digest."""
import argparse
from hashlib import sha256
import json
import lzma
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from generate import HERE, BASE, input_file

# Number of tests with one shape and ratio, then number of box sweeps.
# At stage 4 the old 34-by-34 part is held fixed just for the point tests.
SCHEDULE = [(36,0), (0,6), (0,8), (0,12), (12,0), (0,4),
            (0,4), (0,6), (0,8), (0,7), (0,16)]
DIGEST = json.loads((HERE/"hazel-hashes.json").read_text())


def digest(path):
    h = sha256()
    with path.open("rb") as src:
        for block in iter(lambda: src.read(1024*1024), b""):
            h.update(block)
    return h.hexdigest()


def phase(stage, src, dest, root, binary):
    if stage:
        assert digest(src) == DIGEST[stage-1]
    if stage == len(SCHEDULE):
        # One unsupported atom in the pre-certificate after the integer test.
        with src.open("rb") as inp, dest.open("xb") as out:
            for i,line in enumerate(inp):
                if i == 688012:
                    assert line.startswith(b"1 3 7 31 ")
                    line = line.replace(b"1 3 7 31 ", b"1 3 7 29 30 31 ", 1)
                out.write(line)
        with lzma.open(BASE/"hazel.txt.xz", "rb") as cert, dest.open("rb") as got:
            for block in iter(lambda: cert.read(1024*1024), b""):
                assert got.read(len(block)) == block
            assert not got.read(1)
    else:
        samples, sweeps = SCHEDULE[stage]
        graph = root/"graph"
        cfg = input_file("hazel", graph, 40, ordinary=(stage < 4))
        loaded = 0 if stage == 0 else 34 if stage <= 4 else 42
        args = [binary, graph, cfg["width"], cfg["scale"], cfg["grid"], 8, 8, 32, 640,
                sweeps, 7 if stage == 4 else 8, samples, 1, dest, "stage", loaded, src or "-"]
        result = subprocess.run(list(map(str,args)))
        # Intermediate stages with further changes intentionally stop at a fixed count.
        assert result.returncode == (2 if sweeps and stage != 10 else 0)
    actual = digest(dest)
    print("stage", stage, "SHA-256", actual, flush=True)
    if actual != DIGEST[stage]:
        raise SystemExit("Unexpected intermediate rows. The fixed proof uses no search result.")


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", type=int, choices=range(len(DIGEST)))
    p.add_argument("output", type=Path)
    p.add_argument("--previous", type=Path, help="uncompressed rows from the previous stage")
    args = p.parse_args()
    if bool(args.previous) != bool(args.stage) or args.output.exists():
        p.error("use a new output path and supply --previous for stages after 0")
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        binary = root/"discover"
        if args.stage < len(SCHEDULE):
            subprocess.run([os.environ.get("CXX","c++"), "-std=c++20", "-O3",
                            HERE/"discover.cpp", "-o", binary], check=True)
        out = root/"new"
        phase(args.stage, args.previous, out, root, binary)
        with args.output.open("xb") as fp, out.open("rb") as source:
            for block in iter(lambda: source.read(1024*1024), b""):
                fp.write(block)


if __name__ == "__main__":
    main()
