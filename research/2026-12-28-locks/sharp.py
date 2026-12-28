"""Exact one-way exits. All decimal digits printed are rounded down."""
from fractions import Fraction as F
from functools import lru_cache

from cycles import PERIODS, improve

J = F(5, 19), F(19, 24)
R = 14
# first changed index, peak, new prefix, new period, cap, outside, pad phases
DATA = (
    (1, 0, "21323331321322", "113231", "4.128206", "4.12820", 0, 1),
    (4, 2, "2313213313212112", "2213", "4.13334795", "4.133347", 0, 0),
    (6, 0, "", "3313", "4.10001", "4.1", 0, 1),
    (7, 0, "", "113231", "4.10001", "4.1", 2, 1),
)


@lru_cache(None)
def hull(w):
    if not w:
        return J
    lo, hi = hull(w[1:])
    a = int(w[0])
    return 1/(a+hi), 1/(a+lo)


def height(w, j, which, r=R):
    return (int(w[j]) + hull(w[max(0, j-r):j][::-1])[which]
            + hull(w[j+1:j+1+r])[which])


def blocked(w, threshold):
    assert len(w) >= 2*R+1
    return any(w[j]=="3" and height(w,j,0) > threshold
               for j in range(len(w)-1-R, len(w)))


def maximum(w):
    values = []
    for j in range(len(w)):
        a,b,c,d = 1,0,0,1
        for symbol in w[j:]+w[:j]:
            x = int(symbol)
            a,b,c,d = a*x+b,a,c*x+d,c
        assert a*d-b*c == 1
        values.append(F((a+d)**2-4, c*c))
    m = max(values)
    assert m == values[0] < F("4.099999")**2
    return m


def pad(p, k, bound):
    # Read from the join outward. Any phase of the subsequent all-2 word.
    a = p*(3*R//len(p)+1)+p[:k]
    u = a+"2"*(2*R+1)
    assert all(height(u,j,1) < bound for j in range(len(a)-R, len(a)+R))


def check(w, data):
    i, peak, q, p, cap, other, left, right = data
    cap, other = F(cap), F(other)
    assert not len(w)%2 and not len(p)%2 and not peak%2 and peak < i < len(w)
    v = q+p*(2*R+3)
    assert v[0] in improve(w[i],i%2)
    a = w*(2*R//len(w)+2)
    first, later = 0, 0
    for j,d in enumerate(w):
        for e in improve(d,j%2):
            if (j,e) != (i,v[0]):
                assert blocked(a+w[:j]+e,cap), (w,j,e)
                first += 1
    for j in range(1,len(q)+2*R+len(p)+1):
        # A strict reduction at the even peak reverses the preferred order.
        for e in improve(v[j],1-(i+j)%2):
            assert blocked(a+w[:i]+v[:j]+e,cap), (w,j,e)
            later += 1

    z = a+w[:i]+v
    center = len(a)+peak
    assert len(a) >= 2*R+len(w) and len(v) >= 2*R+len(q)+len(p)
    assert all(height(z,j,1) < other
               for j in range(R,len(z)-R) if j != center)
    pad(w[::-1],left,other)
    pad(p,right,other)
    z = w*32+w[:i]+q+p*32
    center = 32*len(w)+peak
    lo, hi = [height(z,center,e,120) for e in (0,1)]
    assert other < lo < hi < cap
    dec = 10**32
    k = int(lo*dec)
    assert k == int(hi*dec)
    print(w, maximum(w), first, later, f"{k//dec}.{k%dec:032d}")
    return lo,hi


def main():
    assert len(DATA) == len(PERIODS) == 4
    z = [check(w, data) for w,data in zip(PERIODS,DATA)]
    assert F("4.1") < z[3][0] < z[3][1] < z[2][0] < z[2][1] < z[0][0] < z[0][1] < z[1][0]


if __name__ == "__main__":
    main()
