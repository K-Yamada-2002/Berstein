"""Finite checks only. No approximation of the limiting dimension or constants."""
from fractions import Fraction as F
from itertools import product
import json


def matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for j in word:
        a, b, c, d = b, a+j*b, d, c+j*d
    assert abs(a*d-b*c) == 1
    return a, b, c, d


def value(w, z=F(0)):
    a, b, c, d = matrix(w)
    return (a*z+b)/(c*z+d)


def multiplier(w, p):
    return matrix(w)[3]*(1+p*value(w))


def qwalk(w, p):
    x, y = p, F(1)
    for i in w:
        x, y = y, x+i*y
    return y


def terminal():
    count = 0
    ends = set()
    for j in range(4):
        for w in product(range(1, 4), repeat=j):
            a, b, c, d = matrix(w)
            u = value(w[::-1])
            for i, k, l in product(range(1, 4), range(1, 4), range(1, 5)):
                B = (i, k, l)
                ends.add(B)
                for v in (F(0), F(5, 13), F(1)):
                    y = value(B, v)
                    assert F(1, 4) <= y <= F(4, 5)
                    s, t = matrix(B)[2:]
                    h, g = matrix(w+B)[2:]
                    assert (h*v+g)**2 == d*d*(s*v+t)**2*(1+u*y)**2
                    assert value(w+B, v) == value(w, y)
                for p in (F(0), F(3, 8), F(7, 10)):
                    lo = qwalk(w+B[:-1], p)
                    hi = qwalk(w+B, p)
                    assert lo < hi
                    for C, exact in ((B, hi), (B[:-1], lo)):
                        calc = d*multiplier(C, u)*(1+p*value(w+C))
                        assert calc == exact
                    for Y, case in ((lo, True), (hi, False), ((lo+hi)/2, True)):
                        assert (lo/Y <= 1 < hi/Y) == case
                    count += 1
    return dict(suffixes=len(ends), comparisons=count)


def height_grid(t, size=1009, N=47):
    tested = accepted = fourth = fourth_accepted = 0
    counts = [0]*(N+1)
    num, den = t.numerator, t.denominator
    for i in range(1, size):
        x = F(i, size)
        assert x.denominator == size
        p = 1/(t-x)
        z = x
        a, b, c, d = 1, 0, 0, 1
        first = N+1
        digit = None
        while d <= N:
            ip = 1/z
            digit = int(ip)
            height = p+ip
            # Test the actual next height by the cut, independently of Legendre.
            v = b-d*x
            assert t == height*abs(v*(v+d*t))
            if height > t:
                first = min(first, d)
            p = 1/(digit+p)
            z = ip-digit
            a, b, c, d = b, a+digit*b, d, c+digit*d
            tested += 1
        # Direct holes. Only the two adjacent numerators at each denominator
        # can violate. Including unreduced fractions cannot move the first event.
        direct = N+1
        for n in range(1, N+1):
            j = n*i//size
            for l in (j, j+1):
                delta = l*size-n*i
                if abs(delta*(delta*den+n*size*num)) < size*size*den:
                    direct = min(direct, n)
        assert direct == first
        if first == N+1:
            accepted += 1
            assert digit <= 4
        if digit == 4:
            fourth += 1
            fourth_accepted += int(first > N)
        for j in range(1, first):
            counts[j] += 1
    return dict(t=str(t), denominator=size, through=N, fractions=size-1,
                tests=tested, accepted=accepted, last_four=fourth,
                last_four_accepted=fourth_accepted,
                at_orders={k: counts[k] for k in (1, 3, 7, 19, N)})


def terminal_four():
    # The digit following denominator 7 can pass even though it is 4.
    x = value((2, 3, 4), F(1, 1000))
    result = {}
    for t in (F("4.1"), F("4.3")):
        z, p = x, 1/(t-x)
        heights = []
        for i in (2, 3, 4):
            assert int(1/z) == i
            heights.append(1/z+p)
            z, p = 1/z-i, 1/(i+p)
        events = []
        for n in range(1, 31):
            for j in range(n+1):
                v = j-n*x
                if abs(v*(v+n*t)) < 1:
                    events.append(n)
        assert min(events) == (7 if t < F("4.3") else 30)
        assert (max(heights) <= t) == (min(events) > 7)
        result[str(t)] = dict(last_height=str(heights[-1]), first_hole=min(events))
    return dict(x=str(x), tests=result)


def matching():
    count = 0
    pairs = ((u, v) for u in product((1, 2, 3), repeat=3)
             for v in product((1, 2, 3), repeat=2))
    for U, V in pairs:
        d, e = matrix(U)[3], matrix(V)[3]
        p, r = value(U[::-1]), value(V[::-1])
        L = F(d*d, e*e)
        for z0, w0 in ((F(1, 2), F(3, 4)), (F(3, 10), F(5, 13))):
            mprime = -(-1)**(len(U)+len(V))*(1+r*w0)**2/(L*(1+p*z0)**2)
            for x, z in ((F(0), F(1)), (F(1, 3), F(2, 5)), (F(1), F(0))):
                diff = value(U, x)+value(V, z)-value(U, z0)-value(V, w0)
                psi = (x-z0)/((1+p*x)*(1+p*z0))
                psi -= (1+r*w0)*(z-w0)/(mprime*(1+p*z0)**2*(1+r*z))
                assert diff*d*d == (-1)**len(U)*psi
                gamma2 = ((1+p*x)*(1+r*z))**2/L
                dx = 1/(matrix(U)[2]*x+d)**2
                dz = 1/(matrix(V)[2]*z+e)**2
                assert d**4*dx*dz*gamma2 == 1
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    data = dict(terminal=terminal(), matched=matching(), terminal_four=terminal_four(),
                grids=[height_grid(F(t)) for t in ("4", "4.1", "4.3", "4.31", "4.39")])
    print(json.dumps(data, indent=2))
