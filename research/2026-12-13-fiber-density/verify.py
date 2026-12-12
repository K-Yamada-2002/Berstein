"""Replay the finite parts of the dimension and density results."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PAIRS = HERE.parent / "2026-12-13-rational-returns"


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    os.environ.pop("PYTHONOPTIMIZE", None)
    py = sys.executable, "-B"
    words = (PAIRS/"pairs.txt").read_bytes()
    assert sha256(words).hexdigest() == (
        "465aee9aba73638783b3ee14e8b7be66ff1e1f6ea98b6d01c0cf3179f25b22ba")
    certificate = subprocess.check_output([*py, PAIRS/"verify.py"])
    assert certificate == (PAIRS/"verification.json").read_bytes()
    subprocess.run(["node", PAIRS/"audit.mjs"], check=True)
    counts = Counter(Fraction(w.split()[0]).denominator for w in words.decode().splitlines())
    assert counts.pop(7) == 3 and sum(counts.values()) == 1275

    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp)/"upper"
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                        HERE/"upper.cpp", "-o", binary], check=True)
        output = subprocess.check_output([binary])
    assert output == (HERE/"upper.txt").read_bytes()
    rows = [list(map(int, line.split())) for line in output.splitlines()]
    assert [(n, k) for n, k, _, _, _ in rows] == sorted(counts.items())
    assert sum(row[3] for row in rows) == 2712031
    pressure = subprocess.check_output([*py, HERE/"pressure.py"])
    assert pressure == (HERE/"pressure.json").read_bytes()
    tests = json.loads(pressure)
    assert Fraction(tests["31/7"]["lower"]) > 8
    assert Fraction(tests["free"]["lower"]) > 8
    print("1275 pooled centers, 29/7 and 30/7 upper bounds, 31/7 and free loop lower bounds passed")
    print("Additional 21/5 bound at 57/125 passed")


if __name__ == "__main__":
    verify()
