"""Rational checks for interpolation at one-, two- and three-digit contexts."""
from fractions import Fraction as F
from functools import lru_cache
import json

J = F(".263"), F(".792")
LOW, SWITCH, HIGH = F("4.082"), F("4.1255"), F("4.216371")
LIMIT = F("4.127328")
R, LOOK, COPIES = 20, 12, 16


@lru_cache(None)
def span(w):
    l, h = J
    for k in reversed(w):
        d = int(k)
        l, h = 1/(d+h), 1/(d+l)
    return l, h


def excluded(w, t):
    # r encloses the incoming fraction, z the allowed remaining tail.
    def read(seq, r, z):
        for k in seq:
            d = int(k)
            z = max(J[0], 1/z[1]-d), min(J[1], 1/z[0]-d, t-d-r[0])
            if z[0] > z[1]:
                return None
            r = 1/(d+r[1]), 1/(d+r[0])
        return r, z

    def viable(pair, n):
        if pair is None:
            return False
        if not n:
            return True
        return any(viable(read(c, *pair), n-1) for c in "123")
    return not viable(read(w, J, J), LOOK)


def greedy(past, stem, period, minimum, t):
    assert len(period) % 2 == 0
    w = stem + period * COPIES
    n = len(stem) + R + len(period)
    assert len(w) > n
    cases = 0
    for j in range(1, n+1):
        seq = (past + w[:j])[-R:]
        for k in "123":
            if k == w[j] or (k > w[j]) != bool(minimum ^ (j % 2)):
                continue
            assert excluded(seq + k, t), (past, stem, period, j, seq, k)
            cases += 1
    return cases


def cap(past, stem, period, end):
    # Only the inserted sites are tested, with infinite 2 padding.
    assert len(period)*COPIES >= 2*R + len(period)
    w = stem + period*COPIES + end + "2"*R
    h = 2 + 2*J[1]
    for i, k in enumerate(w):
        if k == "3":
            left = span((past+w[:i])[-R:][::-1])[1]
            right = span(w[i+1:i+1+R])[1]
            h = max(h, 3 + left + right)
    return h


def run():
    x, y, z = (span(k) for k in "123")
    assert J[0] <= z[0] < z[1] < y[0] < y[1] < x[0] < x[1] <= J[1]
    assert excluded("1312", LIMIT) and excluded("1313", LIMIT)
    data = []
    for past, stem, period, end, m, t, c in [
        ("1", "", "113231", "1132", True, LIMIT, LOW),
        ("2", "", "113231", "1132", True, LIMIT, LOW),
        ("3", "", "231113", "2", False, LIMIT, LOW),
        ("", "", "3313", "3", False, SWITCH, LOW),
        ("2", "", "3313", "3", False, LIMIT, LOW),
        ("3", "", "3313", "3", False, LIMIT, LOW),
        *((p, "2132", "113231", "1132", True, LIMIT, F("4.12519"))
          for p in ("11", "21", "231", "331")),
    ]:
        trials = greedy(past, stem, period, m, t)
        value = cap(past, stem, period, end)
        assert value < c
        data.append([past, stem, period, end, m, str(t), trials, str(value)])

    # The upper greedy strings here were checked in the pressure-support proof.
    # All 3s in the 2 branch have decreasing dependence on the past.
    ext = {}
    for past in ("1", "2", "113", "213", "23", "33"):
        ext[past] = cap(past, "", "2313", "2")
    assert all(i % 2 == 1 for i,d in enumerate("2313") if d == "3")
    ext["from_3"] = cap("", "3313", "2313", "2")
    assert max(ext.values()) < HIGH
    return dict(radius=R, look=LOOK, copies=COPIES,
                low=data, high={k:str(v) for k, v in ext.items()})


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(run(), indent=2))
