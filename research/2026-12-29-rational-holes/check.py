"""Five pairs of barriers. Only integer and rational operations."""
from fractions import Fraction as F


def require(value):
    if not value:
        raise ValueError("inequality failed")


# Last complete tail u = [0;2,2,...] = sqrt(2)-1.
U = (F(41421356, 10**8), F(41421357, 10**8))
LOW = F(41, 10)
HIGH = F(113, 25)
CAP = F(108, 25)


def prepend(d, interval):
    lo, hi = interval
    return 1 / (d + hi), 1 / (d + lo)


def continued(word):
    interval = U
    for d in reversed(word):
        interval = prepend(int(d), interval)
    return interval


def side(q, theta, sign, word):
    reverse = theta
    den = F(q)
    tail = "3" + word
    for j, digit in enumerate(tail):
        d = int(digit)
        if d == 3:
            lo, hi = continued(tail[j + 1:])
            a = d + reverse[0] + lo
            b = d + reverse[1] + hi
            # With variable q the sign + is tested on both sides.
            # For j>0 either sign is covered.
            correction = 1 / den**2 if j or sign == 1 else -1 / den**2
            require(b**2 - LOW * b + correction < 0)
            if not j:
                width = 1 / a
                # A Farey child on this side, with next digit 2.
                k = 2 + theta[0]
                require(k - k**2 * width > F(855, 1000))
        den *= d + reverse[0]
        reverse = prepend(d, reverse)
    return width


def pair(q, lo, hi, u, v):
    max_total = 0
    for sign in ((1, -1) if q >= 3 else (1,)):
        side(q, (lo, hi), sign, u)
        side(q, (1-hi, 1-lo), -sign, v)
        for theta in {lo, hi}:
            x = side(q, (theta, theta), sign, u)
            y = side(q, (1-theta, 1-theta), -sign, v)
            require(x + y < F(499, 1000))
            if q == 1:
                require(x < F(266, 1000) and y < F(233, 1000))
            else:
                require(max(x, y) < F(255, 1000))
            max_total = max(max_total, x + y)
    print(q, lo, hi, u, v, "total <", 1 + (10**6 * max_total)//1, "/ 1000000")


def check():
    require((1+U[0])**2 < 2 < (1+U[1])**2)
    # b=t-independent lower bound on q^2 beta_q.
    for t, q, b in ((HIGH, 1, F(21, 100)),
                    (CAP, 1, F(22, 100)),
                    (CAP, 2, F(228, 1000))):
        require(t*b + (b/q)**2 < 1)
    pair(1, F(0), F(0), "133", "331")
    pair(2, F(1, 2), F(1, 2), "23", "111")
    pair(3, F(1, 3), F(1, 3), "121", "323")
    pair(4, F(21, 100), F(353, 1000), "121", "323")
    pair(4, F(353, 1000), F(49, 100), "11", "23")
    pair(4, F(49, 100), F(1, 2), "113", "113")


if __name__ == "__main__":
    check()
