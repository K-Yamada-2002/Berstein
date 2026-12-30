"""Replay the five changes to the exclusion list, in units of one 1024th of a cell."""
from hashlib import sha256
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent / "2026-12-28-run" / "holes.txt"
EDITS = {
    (1133776, 53, 1, 0, 2): ((0, 12), (0, 64)),
    (1133777, 53, 1, 0, 2): (None, (0, 260)),
    (1133778, 53, 1, 0, 2): ((236, 321), (190, 350)),
    (1372592, 173, 0, 0, 2): (None, (568, 743)),
    (559058, 3, 1, 0, 1): (None, (0, 10)),
}


def edited():
    raw = ORIGINAL.read_bytes()
    assert sha256(raw).hexdigest() == "0f82ddf68451104ecc3f964cf5a688140ee465e17a68eecfc36c4312be632a47"
    data = {}
    for line in raw.splitlines():
        i, z, h, j, k, l, r = map(int, line.split())
        key = i, z, h, j, k
        assert key not in data
        data[key] = l, r
    assert len(data) == 5769
    for key, (before, after) in EDITS.items():
        assert data.get(key) == before and key[0] != 62405 and key[3:] in ((0, 1), (0, 2))
        assert 0 <= after[0] < after[1] <= 1024
        if before is not None:
            assert after[0] <= before[0] < before[1] <= after[1]
        data[key] = after
    assert len(data) == 5772
    return "".join(" ".join(map(str, key + bounds)) + "\n" for key, bounds in data.items()).encode("ascii")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    sys.stdout.buffer.write(edited())
