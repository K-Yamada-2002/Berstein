"""Check constants in the induction for arbitrary finite depths near 2+sqrt(5)."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "2026-12-13-golden-tangent"))
from constants import X, Y, P, R, S, T, inner, linear_range, tangent, verify

N = 16
G = F(".069")
Z = F(".139")


def audit():
    check = verify()
    tangent()
    inner()
    assert N >= 16 and P**N < F("0.00000021")
    # Target normalization stays inside E, with room to spare at each inner step.
    assert F(".16311896") < (1-P)*(F(5,2)-T) < (1-R)*(F(5,2)-S) < F(".16311897")
    room = P**N*(1+F(".070")*F(".173"))
    assert F(".16311896")-room > F(".163118")
    assert F(".16311897")+room < F(".163120")
    words = ["".join(d) for d in product("123", repeat=2)]
    live = []
    for u,v in combinations_with_replacement(words, 2):
        a,b = linear_range(u)
        c,d = linear_range(v)
        if a+c <= F(".163120") and b+d >= F(".163118"):
            live.append([u,v])
    assert live == [["12","21"]]

    # e_0 is the cost of removing the outer nonlinear denominators.
    assert 2*Y**2/(S-P**N*Y) < F(".17")
    assert F(".024") < F(".025")-P**N and F(".173")+P**N < F(".174")
    # At the first pair, subtract the exact value at the two zero tails.
    # Each nonlinear factor has the two extra denominators from P_p.
    e = Y*P**N/S
    assert X/(1+Z*Y)/(1+e)**2-P*Y/(1-Z*P*Y)/(1-e)**2 > F(".014")
    assert R**3*F(".014") > P**N*F(".174")
    assert X/(1+Z*Y*P**4)/(1+e)**2 > F(".19")
    assert Y/(1-Z*Y*P**4)/(1-e)**2 < F(".425")
    assert F(".19")-P*F(".425") > P**2*F(".174")
    assert 2*F(".425")*P**4 < F(".024")
    assert F(".19")-P**2*F(".425") > F(".10127")+P**N
    assert P**2*(1+P)*F(".425") < F(".10121")-P**N
    # Bound |1/product - 1| / u for three terms of size <= c_i u.
    # The positive geometric majorant is increasing in u.
    u = P**N
    deviation = 1/(1-Z*Y*u)/(1-e)**2-1
    assert 2*Y*deviation < F(".37")*u
    # e_{j+1} <= e_j / (g r^m) + 0.05 r^m, min(n_0,...,n_j) >= 2m+3.
    assert 2*Z*Y**2/(1-Z*Y*P**N) < F(".05")
    assert F(".38")*P**3/G+F(".05") < F(".38")
    assert F(".38")*P**N < F(".00001")
    assert F("3.6")+F(".38") < 4
    assert 4*P**N < F(".001")
    assert P**N < F(".000002")
    assert 2+S-F(".174")*P**N > F("4.23606")
    assert 2+T+F(".174")*P**N < F("4.23607")
    # The actual marked value in the reverse construction, before decoding.
    assert 2*Y*P**N/(1-P**N*Y/S) < F(".000001")
    return dict(min_exponent=N, initial_pair="independent", later_minimum="2m+3",
                pairs=live, outer_cost="0.17", first_cost="0.37",
                per_step_cost="0.05", propagated_cost="0.38", distance_coefficient=4,
                classifier=check["classification"], witnesses=check["witnesses"])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    print(json.dumps(audit(), indent=2))
