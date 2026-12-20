"""Exact finite checks for the two-scale transport lemma. No table search."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import isqrt
from pathlib import Path
import gzip
import json
import lzma
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"2026-12-20-levels"))
spec = spec_from_file_location('windows', HERE.parent/'2026-12-20-rational-windows/check.py')
windows = module_from_spec(spec)
spec.loader.exec_module(windows)
import levels
from chart import Chart, UNIT, digits
sys.path.pop(0)

matrix, mul, tr = windows.matrix, windows.compose, windows.transpose


def discriminant(w):
    a, b, c, d = matrix(w)
    assert min(a, b, c, d) > 0 and a*d-b*c == 1
    return (a+d)**2-4


def corners(h, left, right):
    a, b, c, d = mul(tr(matrix(left)), mul(h, matrix(right)))
    return [a*x*y+b*x+c*y+d for x in windows.J for y in windows.J]


def certificate(value, u, v, a, b, c, d):
    q = F(value)
    n = q.denominator
    h = mul(tr(matrix(u)), mul((0, n, n, 3*n-q.numerator), matrix(v)))
    A, B, C, D = (w*2 for w in (a, b, c, d))
    for j in (0, 1):
        X, Y = A*j+C, B*j+D
        for p, r in ((A, B), (X, Y)):
            assert mul(tr(matrix(p)), mul(h, matrix(r))) == h
            assert discriminant(p) == discriminant(r)
        product = discriminant(A)*discriminant(X)
        if isqrt(product)**2 != product:
            break
    else:
        raise AssertionError(value)
    k = 1+j
    plus, minus = corners(h, A*k, Y*k), corners(h, X*k, B*k)
    swap = max(plus) < 0
    if swap:
        plus, minus = minus, plus
    assert max(minus) < 0 < min(plus)
    return j, swap, min(min(plus), -max(minus))


def rationals():
    proof = windows.paired.verify()
    assert proof == json.loads((windows.OLD/"den220.json").read_text())
    data = gzip.decompress((windows.OLD/"pairs.txt.gz").read_bytes())
    digest = sha256(data).hexdigest()
    expected = json.loads((HERE.parent/"2026-12-20-rational-windows/check.json").read_text())
    assert digest == expected["sha256"]
    assert windows.J == windows.paired.J
    records = []
    for line in data.decode("ascii").splitlines():
        q, rule, *words = line.split()
        if rule == "Y":
            assert min(map(len, words[:2])) >= 2
        records.append(certificate(q, *words))
    assert len(records) == proof["checked"] == 6184
    j, swap, bound = certificate("41/10", "12", "21", "12221", "22112", "1221122", "2212211")
    return dict(sha256=digest, checked=len(records),
                by_composition=[sum(r[0] == i for r in records) for i in (0, 1)],
                swapped=sum(r[1] for r in records), min_abs_form=str(min(r[2] for r in records)),
                binary_41=dict(composition=j, swapped=swap, min_abs_form=str(bound)))


def graph(bans):
    edges, hub = levels.graph(bans)
    assert all("3" in w for w in bans)
    size = max(map(len, bans))
    for d in (0, 1):
        i = hub
        for _ in range(size):
            i = edges[i][d]
            assert i >= 0
        assert edges[i][d] == i
        for _ in range(size):
            i = edges[i][1]
            assert i >= 0
        assert i == hub

    def layers(back):
        seen = {hub}
        for steps in range(len(edges)):
            if len(seen) == len(edges):
                return steps
            if back:
                seen |= {s for s, row in enumerate(edges) if seen.intersection(row)}
            else:
                seen |= {t for s in seen for t in edges[s] if t >= 0}
        raise AssertionError("unreachable state")

    return dict(states=len(edges), hub=hub, from_hub=layers(False), to_hub=layers(True))


def hazel():
    # Bind one ordinary, positive-width row to a legal infinite past.
    # The closure proof itself is the earlier width certificate.
    base = levels.WIDTH
    cfg = json.loads((base/"hazel.json").read_text())
    old = json.loads((base/"verification.json").read_text())["hazel"]
    bans = cfg["bans"]
    c = Chart(tuple(bans), cfg["width"], cfg["grid"], cfg["scale"],
              split=tuple(cfg["split"]), group=cfg["group"])
    i = c.index[c.key(digits("2"*max(map(len, bans))))]
    assert c.edges[i][1] == i and c.width == 419 and c.scale == "2.42"
    lo, hi = c.shapes[i]
    assert (UNIT+lo)**2 < 2*UNIT**2 < (UNIT+hi)**2
    idx = 2*(i*c.n+i)*c.width + c.width-1
    raw = (base/"hazel.txt.xz").read_bytes()
    assert sha256(raw).hexdigest() == cfg["sha256"]
    rows = lzma.decompress(raw)
    assert sha256(rows).hexdigest() == old["rows_sha256"]
    assert old["closure"]["failures"] == 0 and c.n == old["states"]
    values = list(map(int, rows.split(b"\n", idx+1)[idx].split()))
    assert idx == 576962 and i == 16
    assert (25, 189) in zip(values[::2], values[1::2]) and c.grid == 208
    return dict(graph=graph(bans), chart_state=i, row=idx, shape=[lo, hi, UNIT],
                band=[25, 189, c.grid], rows_sha256=old["rows_sha256"])


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    bans = levels.words("cp35")
    upper = levels.maximum(bans)["upper"]
    assert F(upper) < F("4.09999")
    assert F(2)**(2-24) < F("0.000001")
    cp35 = graph(bans)
    assert cp35["to_hub"] <= 6
    result = dict(cp35=dict(graph=cp35, upper=upper), hazel=hazel(),
                  returns=rationals())
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
