"""Finite arithmetic checks for the return bounds. Standard library only."""

from fractions import Fraction as Q
from itertools import product
import json

I = (1, 0, 0, 1)
O = (0, 0, 0, 0)


def mul(X, Y):
    a, b, c, d = X
    e, f, g, h = Y
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def scale(q, X):
    return tuple(q*x for x in X)


def sub(X, Y):
    return tuple(x-y for x, y in zip(X, Y))


def det(X):
    a, b, c, d = X
    return a*d-b*c


def adj(X):
    a, b, c, d = X
    return d, -b, -c, a


def inv(X):
    return scale(1 / Q(det(X)), adj(X))


def word(w):
    X = I
    for e in w:
        X = mul(X, (0, 1, 1, int(e)))
    return X


def translate(q):
    return 1, q, 0, 1


def conjugate(X, G, Y):
    return mul(inv(Y), mul(G, X))


def phi_test(P, Q0, C, t, D):
    """For a pure translation perturbation there is no O(R) term in (10)."""
    Z = conjugate(P, C, Q0)
    d = P[3]
    r = Q(P[2], d)
    a, b, c, e = mul(adj(D), Z)
    phi = det(Q0) / Q(det(Z)) * (r*(a-b*r)+c-e*r)
    G = mul(translate(t), C)
    E = sub(conjugate(P, G, Q0), D)
    assert det(E) == det(sub(Z, D)) - t*d*d*phi


def marks():
    examples = []
    counts = {}
    for q, A, B, Z in [(Q(41, 10), '12122', '21221', '111221'),
                       (Q(43, 10), '12111111122', '112132221', '22132221')]:
        n = 0
        for k in range(5):
            for seq in product([('21122', '12221'), ('1122122', '2211221')], repeat=k):
                a = A + ''.join(v for v, _ in seq)
                b = B + ''.join(v for _, v in seq)
                z = Z + ''.join(v for _, v in seq)
                assert word(z) == mul((-1, 1, 0, 1), word(b))
                C = (-1, q-3, 0, 1)
                H = conjugate(word(a), C, word(b))
                assert scale(10, H) == (-7, 8, 9, 4)
                x, y = word(b)[2:]
                f = -7*x*x + 17*x*y + 4*y*y
                r = q + Q((-1)**len(b), f)
                D = word(a + z[::-1])[3]
                assert 10*D == f and r.denominator == D
                if k == 0 or seq == (('21122', '12221'),):
                    examples.append([str(q), k, str(r)])
                for e in '12':
                    P, Q0 = word(a + z[::-1] + e), word(b + a[::-1] + e)
                    G = (-1, r-3, 0, 1)
                    F = translate(4-q)
                    assert conjugate(P, G, Q0) == translate(4-r)
                    assert sub(conjugate(P, G, Q0), F) == (0, q-r, 0, 0)
                    phi_test(P, Q0, C, r-q, F)
                    phi_test(word(a), word(b), C, r-q, I)
                    n += 1
        counts[str(q)] = n
    return {"tests": counts, "examples": examples}


def diagonal():
    ntests = 0
    values = set()
    for k in range(6):
        for seq in product("123", repeat=k):
            # Matrix test on all ternary words, without any path requirement.
            w = ''.join(seq)
            x, y = word(w)[2:]
            n = x*x+3*x*y+3*y*y
            A = word(w+"12"+w[::-1])
            B = word(w+"21"+w[::-1])
            if A[1] > A[2]:
                A, B = B, A
            a, b, c, d = A
            assert B == (a, c, b, d) and c == b+1 and d == n
            values.add(n)
            for P, Q0, t in ((A, B, Q(1, n)), (B, A, -Q(1, n))):
                G = translate(t)
                assert conjugate(P, G, Q0) == (1, 0, t, 1)
                phi_test(P, Q0, I, t, I)
                for e in ["1", "2"]:
                    L = word(e)
                    assert conjugate(mul(P, L), G, mul(Q0, L)) == G
                ntests += 1
    nil = [X for X in product(range(-1, 2), repeat=4) if X != O and mul(X, X) == O]
    assert len(nil) == 8
    return {"tests": ntests, "distinct_n": len(values), "nilpotents": nil}


def exponents():
    data = {}
    for tag, hi, lo0, hi0, k in [
            ("4.1", ".65089529", ".24449384479379", ".24449384479380", "7.81696"),
            ("4.3", ".68258398", ".316859440881258", ".316859440881259", "6.60922"),
            ("X", ".649110741756", ".649110741755", ".649110741756", "6.52981")]:
        d, dl, dh, kappa = map(Q, [hi, lo0, hi0, k])
        threshold = (4*d-dh)/(2*d-1)
        assert kappa < threshold
        mass = 2-dh-(2*d-1)*(6-2)
        dim = (dh + 2*d*(6-2))/6
        assert 0 < mass and dim < 1 and 6*(1-dim) == mass
        if tag == "4.1":
            assert mass > Q(".5483")
        data[tag] = {"threshold_lower": str(threshold),
                     "measure_exponent_at_6_lower": str(mass),
                     "dimension_at_6_upper": str(dim),
                     "fast_dimension_between": [str(dl/2), str(dh/2)]}
    return data


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    print(json.dumps({"substitutions": exponents(), "marks": marks(),
                      "diagonal": diagonal()}, indent=2))
