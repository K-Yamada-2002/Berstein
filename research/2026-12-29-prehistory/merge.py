"""Separate all strictly positive left and right losses and the next lower pair."""
from optimal import A, B, F, X, Y, left, right, bounds, normalized


def merge(j):
    # j-th block of the infinite merged order, largest entry first.
    v = 4*j
    return [("f", 14+v), ("h", 15+v), ("f", 17+v), ("h", 16+v),
            ("h", 17+v), ("h", 18+v)]


INITIAL = [("h", 4), ("h", 5), ("h", 6), ("f", 7), ("h", 7), ("h", 8),
           ("h", 10), ("f", 10), ("h", 11), ("f", 13), ("h", 12), ("h", 13), ("h", 14)]


def ordinary(row):
    lo, hi = bounds(X, Y)
    side, k = row
    a, b = bounds(left(k), Y) if side == "f" else bounds(X, right(k))
    return lo-b, hi-a


def recurring(row):
    side, k = row
    if side == "f":
        return normalized(A, left(k))
    return normalized(B, right(k))


def check_order(rows, n, loss):
    ratios = []
    for j in range(n):
        ix = next(row for row in rows[j+1:] if row[0] == "f")
        iy = next(row for row in rows[j+1:] if row[0] == "h")
        start = loss(rows[j])[0]
        end = loss(ix)[1]+loss(iy)[1]
        assert start > end > 0
        ratios.append(end/start)
    return max(ratios)


def verify():
    head = check_order(INITIAL+merge(0), len(INITIAL), ordinary)
    periodic = check_order(merge(0)+merge(1), len(merge(0)), recurring)
    assert head < F("0.983") and periodic < F("0.91")
    print("sum / larger entry below 0.983 throughout, below 0.91 on the periodic blocks")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    verify()
