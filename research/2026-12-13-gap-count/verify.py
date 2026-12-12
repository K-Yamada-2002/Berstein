"""Maximality and completeness of the gap census. Execute with assertions."""
import base64
from fractions import Fraction as Q
from math import isqrt
import hashlib
import json
import lzma
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-09-gap-40806-five"
FINE = HERE.parent / "2026-12-10-finer-target-gap-width"
sys.path.insert(0, str(BASE))
from core import necessary_bans, endpoint_hull

LOW, HIGH = Q("4.08062975"), Q("4.080631")
DELTA = Q(1, 10**10)
S = 10**33
WORD_HASH = "0dfeab07ab29d2ff7eb927669ee92abac981a5214cf50e419805de4b5245866b"


def witnesses():
    chunks = sorted(HERE.glob("words.xz.b64.part-*"))
    packed = b"".join(b"".join(p.read_bytes().split()) for p in chunks)
    data = lzma.decompress(base64.b64decode(packed, validate=True))
    assert hashlib.sha256(data).hexdigest() == WORD_HASH
    words = data.decode("ascii").splitlines()
    assert len(words) == len(set(words)) == 16719
    return words


def peak(w):
    # Both exteriors are infinite 2s. Bound the full Markov maximum.
    assert "3" in w and set(w) <= set("123")
    r = isqrt(2*S*S)-S
    assert (r+S)**2 < 2*S*S < (r+S+1)**2

    def step(d, interval):
        a, b = interval
        return S*S//(d*S+b), -(-S*S//(d*S+a))

    digits = list(map(int, w))
    right = [(r, r+1)]
    for d in reversed(digits):
        right.append(step(d, right[-1]))
    left = (r, r+1)
    lo = hi = 0
    for d in digits:
        right.pop()
        if d == 3:
            lo = max(lo, 3*S+left[0]+right[-1][0])
            hi = max(hi, 3*S+left[1]+right[-1][1])
        left = step(d, left)
    assert 5*lo > 18*S and lo <= hi
    return Q(lo,S), Q(hi,S)


def digits(x, y):
    scale = 10**25
    a, b = int(x*scale), int(y*scale)
    assert a == b
    return f"{a//scale}.{a%scale:025d}"


def verify_gaps(cases):
    # Both December 9 checkers recompute the full exclusions and membership.
    # The only edit to the second checker is the final number of gaps.
    assert len(cases) == len({case["name"] for case in cases}) == 26
    for case in cases:
        for side in ("left", "right"):
            item = case[side]
            item["bans"] = sorted(necessary_bans(Q(item["collar"][1])))
    with tempfile.TemporaryDirectory() as folder:
        cert = Path(folder)/"certificate.json"
        cert.write_text(json.dumps(cases))
        raw = subprocess.check_output([sys.executable,"-B",BASE/"verify-new.py",cert], text=True)
        assert raw.count("inner exhaustion") == len(cases)
        source = (BASE/"audit-new.mjs").read_text()
        assert source.count("assert(C.length===5)") == 1
        audit = Path(folder)/"audit.mjs"
        audit.write_text(source.replace("assert(C.length===5)", "assert(C.length===26)"))
        results = subprocess.check_output(["node",audit,cert], text=True)
        rows = [json.loads(line) for line in results.splitlines()]
        assert [r["name"] for r in rows] == [c["name"] for c in cases]
    return [r["exhausted_at"] for r in rows]


def west_words():
    # Only the output words are trusted as input. Their actual maxima and
    # spacings are checked from scratch, regardless of the reported indices.
    net = HERE.parent/"2026-12-09-target-gap-width"/"point-net.cpp"
    jobs = [("4.07999998","4.08039","78004","1100000"),
            ("4.08039","4.08062976","47952","1000000")]
    words = (HERE/"fill.txt").read_text().splitlines()
    assert len(words) == 15
    with tempfile.TemporaryDirectory() as tmp:
        finder = Path(tmp)/"net"
        subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-O3",net,
                        "-o",finder], check=True)
        for args in jobs:
            result = subprocess.run([finder,*args,"25"], capture_output=True, text=True, check=True)
            words.extend(row.split()[1] for row in result.stdout.splitlines())
    return words


def count(cases, words, join=None):
    points = [(*peak(w), None, None) for w in words]
    if join is None:
        assert points[0][1] < LOW < HIGH < points[-1][0]
        limit, last, end_of_range = DELTA, LOW, HIGH
    else:
        points = [p for p in points if p[1] < join[0]]
        points.append((*join, None, None))
        limit, last, end_of_range = 100*DELTA, Q("4.08"), join[0]
    points.sort(key=lambda p:p[0])
    assert points[0][1] < last and points[-1][0] >= end_of_range
    used = len(points) - int(join is not None)
    records, wide = [], []
    for c in cases:
        name = c["name"]
        a,b = endpoint_hull(c["left"]["arms"])
        x,y = endpoint_hull(c["right"]["arms"])
        assert last < a <= b < x <= y < end_of_range
        last = y
        assert x-b >= limit
        if x-b >= 100*DELTA:
            wide.append(name)
        else:
            assert y-a < 100*DELTA
        points.extend([(a,b,name,"left"), (x,y,name,"right")])
        records.append(dict(name=name, left=digits(a,b), right=digits(x,y),
                            width=digits(x-b,y-a)))
    assert wide == (["g01"] if join is None else [c["name"] for c in cases])
    points.sort(key=lambda row: row[0])
    skipped = []
    worst = Q(0)
    for (a,b,k,side), (x,y,j,end) in zip(points,points[1:]):
        assert b < x
        if side == "left":
            assert end == "right" and k == j
            skipped.append(k)
        else:
            assert y-a < limit
            worst = max(worst,y-a)
    assert skipped == [c["name"] for c in cases]
    return dict(gaps=records, witnesses=used, maximum_other_step=str(worst),
                width_at_least_1e_8=wide)


def connections():
    # The bridge and the previous fine net have separate proof commands.
    # These assertions check the joins and metadata, without rerunning either.
    bridge = json.loads((HERE/"bridge.json").read_text())
    pitch = Q(bridge["mesh"])
    assert pitch == Q(1, 2*10**8)
    end = Q(bridge["shards"][0]["start"])
    assert LOW < end <= HIGH-2*pitch
    for row in bridge["shards"]:
        assert Q(row["start"]) == end and 0 < row["bins"] <= 100000
        end += row["bins"]*pitch
        assert end == Q(row["end"])
    assert end >= Q("4.1")+2*pitch
    assert sum(s["bins"] for s in bridge["shards"]) == bridge["points"] == 3873804
    previous = json.loads((FINE/"result-fine.json").read_text())
    assert Q(previous["begin"],previous["scale"]) == Q("4.1")
    assert Q(previous["possible_gap_width_strictly_less_than"],previous["scale"]) == 20*DELTA
    return dict(bridge_end=str(end), bridge_points=bridge["points"],
                previous_fine_points=previous["witnesses"], separate_replays=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    os.environ.pop("PYTHONOPTIMIZE", None)
    cases = json.loads((HERE/"gaps.json").read_text())
    earlier = json.loads((HERE/"coarse.json").read_text())
    assert len(earlier) == 9 and len(cases) == 17
    depths = verify_gaps(earlier+cases)
    words = witnesses()
    local = count(cases, words)
    initial = west_words()
    coarse = count(earlier, initial, peak(words[0]))
    counts = json.loads(subprocess.check_output(
        ["node", HERE/"spacing.mjs"], text=True, input=json.dumps(dict(west=initial,fine=words))))
    assert counts == dict(coarse=9,local=17,wide=10)
    print(json.dumps(dict(exhaustion=depths, west=coarse, local=local,
                          joins=connections(), spacing_audit=counts), indent=2))
