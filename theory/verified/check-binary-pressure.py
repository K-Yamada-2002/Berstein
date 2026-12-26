#!/usr/bin/env python3
"""Exact finite block estimates for s=11/20, no imported search code."""
from fractions import Fraction
import json

M = 96
S = 10**12
B = 48

def root_floor(numerator, denominator):
    """floor(S * (numerator/denominator)^(1/10)), ratio in [0,1]."""
    lo, hi = 0, S + 1
    target = S**10 * numerator
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**10*denominator <= target:
            lo = mid
        else:
            hi = mid
    assert lo**10*denominator <= target < hi**10*denominator
    return lo

# State x = previous continuant / current continuant in [0,1].
# For digit d, next x = 1/(d+x) and factor = (d+x)^(-11/10).
trans = {}
for i in range(M):
    left, right = Fraction(i,M), Fraction(i+1,M)
    for d in (1,2,3):
        small = Fraction(1,1)/(d+right)
        large = Fraction(1,1)/(d+left)
        outgoing = tuple(j for j in range(M)
                         if Fraction(j,M) <= large and Fraction(j+1,M) >= small)
        assert outgoing
        wlo = root_floor(small.numerator**11, small.denominator**11)
        whi = root_floor(large.numerator**11, large.denominator**11)+1
        trans[i,d] = wlo,whi,outgoing

# L_n bounds from below the sum over valid n-symbol extensions of
# a preceding digit d0 in the avoid13/31 language.
# U_n bounds from above the sum over ALL binary n-symbol extensions.
L = [[S]*M for _ in range(3)]
U = [S]*M
for _ in range(B):
    newL = [[0]*M for _ in range(3)]
    newU = [0]*M
    for i in range(M):
        for d in (1,2,3):
            lo,hi,outgoing = trans[i,d]
            down = lo * min(L[d-1][j] for j in outgoing) // S
            for d0 in (1,2,3):
                if abs(d-d0)!=2:
                    newL[d0-1][i] += down
            if d <= 2:
                up = hi * max(U[j] for j in outgoing)
                newU[i] += (up+S-1)//S
    L,U = newL,newU

lower = min(min(row) for row in L)
upper = max(U)
assert lower>S and upper<S
# invariant hull J=[1/4,4/5] for the ternary digits;
# at any 3 center in avoid13/31 both neighboring digits are 2 or 3.
a,b=Fraction(1,4),Fraction(4,5)
for d in (1,2,3):
    assert a <= 1/(d+b) <= 1/(d+a) <= b
assert 3+2/(2+a)<4 and 2+2*b<4
print(json.dumps({"mesh":M, "scale":S, "steps":B,
                  "min_lower":lower,"max_upper":upper,
                  "lower_pressure_block_gt_one":lower>S,
                  "upper_pressure_block_lt_one":upper<S,
                  "all_avoid13_31_heights_lt_4":True},indent=2))
