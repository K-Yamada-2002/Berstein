"""Compare algebraic boundary tests with independent interval and language tests."""
from fractions import Fraction as F

from envelope import X, Y, bounds, left, right
from select_guards import base, details, height, positive
from optimal import parameters


def check():
    assert height(X, Y) == base.VALUE
    assert details(base.VALUE)["exclude"] == []
    assert details(height(X, right(4)))["exclude"] == [
        dict(k=6, n=4, digits="131213211312112212211")]
    try:
        details((F("4.311551"), F(0), F(0)))
    except ValueError:
        pass
    else:
        raise AssertionError("below the envelope")
    for N in range(11, 64):
        k, n, e = parameters(N)
        target = height(left(k), right(n))
        chosen = details(target)["exclude"]
        assert len(chosen) == 2
        for u, v in ((k-1, n), (e, N-e)):
            assert any(u <= g["k"] and v <= g["n"] for g in chosen)
        assert all(N <= g["k"]+g["n"] <= N+2 for g in chosen)
        if N >= 23:
            assert (chosen[0]["k"], chosen[0]["n"]) == (k-1, n)
        lo, hi = bounds(left(k), right(n))
        a, b, c = target
        assert positive(a-lo, b, c) and positive(hi-a, -b, -c)
        assert not positive(F(0), F(0), F(0))
    print("53 optimal envelope targets, both endpoints and one infeasible case verified")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    check()
