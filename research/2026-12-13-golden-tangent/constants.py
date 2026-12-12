"""Rational inequalities for the two-sided tangent and the forced inner scale."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-13-shared-shapes"))
from departures import A, B, ERROR, HI, LIMIT, LO, LOWER, P, R, S, T, verify
from verify import J, hull

N = 12
START = 16
L, H = F(".024"), F(".173")
X, Y = F(".191"), F(".422")


def tangent():
    # The imported scale tests give J, X, Y and the bounds on D_k.
    margin = F(".176")-P*F(".455")
    improved = F(".19")-P*F(".425")
    assert margin > 0 and improved > F(".027")
    assert R**3*margin > P**N*F(".174") and improved > P**2*F(".174")
    assert X-P*Y > P**2*H and 2*F(".425")*P**4 < L
    assert 2+S-P**N*F(".174") > LOWER and 2+T+P**N*F(".174") < LIMIT
    # Clip at the largest even integer strictly less than n.
    tprime = 5/(1+A+J[0])**2
    first = 1/(2+J[0])**2
    clip = 2*tprime*first*(2*F(".455"))/R**2
    nonlinear = 2*Y**2/(S-P**N*Y)
    assert clip < F("3.6") and nonlinear < F(".17") and clip+nonlinear < 4
    assert 4*P**N < F(".001") and L > 4*P**N
    assert F(".172")*R**2 > F(".025") and F(".025")-L == H-F(".172") == F(".001")
    return dict(n_min=N, normalized_error_coefficient=4, clip_upper="3.6",
                nonlinear_upper="0.17", outer_window=[str(L), str(H)])


def linear_range(word):
    lo, hi = hull(word)
    return (min(s*(a-hi)/(1+a+hi) for s in (S, T) for a in (A, B)),
            max(s*(a-lo)/(1+a+lo) for s in (S, T) for a in (A, B)))


def inner():
    # G=T f_2 T^{-1}, G(t)=a-D t/(1+b t).
    p = P**START
    den = 1+(1+A)*(2+A)
    Den = 1+(1+B)*(2+B)
    assert 0 < 1/T-(1+B)/den < 1/S-(1+A)/Den < F(".139")
    assert F(".069") < 5*R/Den**2 < 5*P/den**2 < F(".070")
    a = F(5, 2)-T
    a_hi = F(5, 2)-S
    d0 = (1-P)*a
    d1 = (1-R)*a_hi
    assert F(".16311896") < d0 < d1 < F(".16311897")
    # Each nonlinear replacement D_p(u) -> u has an explicit error.
    err = 2*p*Y**2/(S-p*Y)
    offset = p*F(".070")*HI
    lower, upper = d0-2*err-offset, d1+2*err+offset
    assert F(".163118") < lower < upper < F(".163120")
    assert L < lower and upper < H
    assert LOWER < 2+S-p*H < 2+T+p*H < LIMIT
    words = ["".join(w) for w in product("123", repeat=2)]
    pairs = []
    for u, v in combinations_with_replacement(words, 2):
        l, h = linear_range(u)
        ll, hh = linear_range(v)
        if l+ll <= upper and h+hh >= lower:
            pairs.append([u, v])
    assert pairs == [["12", "21"]]

    # In (1+b_i t), a negative product has magnitude at most .139*r*Y.
    def factors(magnitude):
        e = p*Y/S
        return (1/((1+F(".139")*magnitude)*(1+e)**2),
                1/((1-F(".139")*magnitude)*(1-e)**2))

    e = p*Y/S
    lo = 1/((1+F(".139")*Y)*(1+e)**2)
    hi = 1/((1-F(".139")*P*Y)*(1-e)**2)
    assert F(".94") < lo and hi < F("1.026")
    margin = X*F(".94")-P*Y*F("1.026")
    assert margin > F(".014") and R**3*margin > p*HI
    l, h = factors(P**4*Y)
    assert X*l > F(".19") and Y*h < F(".425")
    assert F(".19")-P*F(".425") > P**2*HI and 2*F(".425")*P**4 < LO
    assert F(".19")-P**2*F(".425") > HI and P**2*(1+P)*F(".425") < LO
    l, h = factors(p*Y)
    assert 2*Y*max(1-l, h-1) < F(".0000001") < ERROR
    return dict(n_min=START, m_min=START, pairs_tested=45, pairs=pairs,
                coefficient=["0.069", "0.070"], inner_error="0.0000001",
                inner_window=[str(LO), str(HI)])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    # Includes the 671-node classification and the three witnesses.
    previous = verify()
    print(json.dumps(dict(tangent=tangent(), inner=inner(),
                          classification=previous["classification"],
                          witnesses=previous["witnesses"]), indent=2))
