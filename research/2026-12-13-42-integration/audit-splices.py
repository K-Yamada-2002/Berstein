"""Independent finite controls for the repeated-pair lower-bound construction.

The general exponent and the noncentral cap come from the proofs, not from
sampling n here. This replay checks the direction of the inequalities in actual
continued fractions and covers every marked placement of a too-short block.
"""
from fractions import Fraction as Q
from math import isqrt

J = (Q(5,19),Q(19,24))
q = Q(21,5)
S = 10**80
r0 = 49+20*Q(isqrt(6*S*S),S)
P = [("1112111","2112313"), ("1111323","2112313"),
     ("11123132","2111323"), ("1112111","213231")]
bans = ("131","32313","31323")


def cf(w,x):
    for c in reversed(w):
        x = 1/(int(c)+x)
    return x


def test(n):
    words = [("11"+"2111"*n+l+"2"*24, "11"+"1112"*n+r+"2"*24)
             for l,r in P]
    k = 8*n+12
    for i,(l,r) in enumerate(words):
        assert all(b not in l and b not in r for b in bans)
        L,R = map(lambda w:sorted(cf(w,x) for x in J),(l,r))
        z = 3+(L[0]+R[0] if not i else L[1]+R[1])
        assert 1400*r0**n*((z-q) if not i else (q-z)) > 1
    for left_count in range(k):
        right_count = k-1-left_count
        # Pad beyond the explicitly written digits with the same constant tail.
        block = lambda pair: (pair[0]+"2"*k)[:left_count][::-1]+"3"+(pair[1]+"2"*k)[:right_count]
        assert any(block(words[0]) == block(pair) for pair in words[1:])
    return k


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cases = {n:test(n) for n in (0,1,2,3,10,20,50,100)}
    print("Exact signed height and all centered placements:",cases)
