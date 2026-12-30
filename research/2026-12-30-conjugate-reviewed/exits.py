"""Finish the bounded-coefficient calculation. No floating-point operations."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
import json
from math import isqrt, lcm
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

UNIT = 10**18
RADIUS = 41


def matrix(w):
    a, b, c, d = 1, 0, 0, 1
    for t in map(int, w):
        assert 1 <= t <= 3
        a, b, c, d = b, a+b*t, d, c+d*t
    return a, b, c, d


@cache
def bound(w):
    a, b, c, d = matrix(w)
    left = (b*UNIT)//d
    right = ((a+b)*UNIT)//(c+d)
    return min(left, right), max(left, right)+1


def floor(p, q, D):
    m = lcm(p.denominator, q.denominator)
    a, b = int(p*m), int(q*m)
    assert b and isqrt(D)**2 < D
    f = isqrt(b*b*D)
    return (a+(f if b > 0 else -f-1))//m


def expand(p, q, D):
    seen = {}
    w = ""
    while (p, q) not in seen:
        assert len(w) < 200 and floor(p, q, D) == 0
        seen[p, q] = len(w)
        norm = p*p-q*q*D
        p, q = p/norm, -q/norm
        d = floor(p, q, D)
        assert 1 <= d <= 3
        w += str(d)
        p -= d
    j = seen[p, q]
    return w[:j], w[j:]


def decode(row):
    *nums, w = row.split()
    A, l, n, s, t, e = map(int, nums)
    w = "" if w == "." else w
    a, u, v, d = matrix(w)
    assert d == s and u <= v
    sigma = a*d-u*v
    D = t*t-4*l*n
    p, q = F(t, 2*l*s), F(e, 2*l*s)
    x = expand(p-3-F(u, s), q, D)
    y = expand(p-3-F(v, s), q, D)
    den = s*s*(p*p-q*q*D)
    P, Q = p+sigma*p/den, q-sigma*q/den
    assert P*Q and A == lcm((2*P).denominator, (P*P-D*Q*Q).denominator)
    b = floor(P*UNIT, Q*UNIT, D)
    assert 10*b > 41*UNIT and 25*(b+1) < 108*UNIT
    key = (A, int(-2*P*A), int((P*P-D*Q*Q)*A), 1 if Q>0 else -1)
    return key, x, w, y, b


def digits(arm, k):
    head, cyc = arm
    return (head+cyc*(1+k//len(cyc)))[:k]


def height(word, i, end):
    r = RADIUS
    assert word[i] == "3" and r <= i < len(word)-r
    return 3*UNIT+bound(word[i-r:i][::-1])[end]+bound(word[i+1:i+r+1])[end]


def excess(x, w, y, b):
    n = 165
    word = digits(x, n)[::-1]+"3"+w+"3"+digits(y, n)
    for i in range(RADIUS, len(word)-RADIUS):
        if word[i] == "3" and height(word, i, 0) > b+1:
            return i-n
    return None


@cache
def seam(cycle, word, b):
    # Period to the left, then word, then constant 2.
    n = 2*RADIUS+2
    before = (cycle*n)[-n:]
    whole = before+word+"2"*n
    # Also test a full period where windows end before the seam.
    far = (cycle*n)[-n:]+cycle+(cycle*n)[:n]
    return (all(whole[i] != "3" or height(whole, i, 1) < b
                for i in range(n-RADIUS, n+len(word)))
            and all(far[i] != "3" or height(far, i, 1) < b
                    for i in range(n, n+len(cycle))))


def transition(arm, b, increase):
    # Use an even number of whole periods, then k more digits.
    a, c = arm
    for k in range(2*len(c)):
        u = digits(("", c), k+60)[k:]
        xmin, xmax = bound(u)
        for word in ("3", "33", "333", "31", "32", "331", "311", "312",
                     "313", "323", "2311", "2", "1", "12", "21", "112",
                     "113", "213", "123", "111", "212", "332"):
            vmin, vmax = bound(word+"2"*60)
            if (vmin > xmax if (len(a)+k+increase)%2 else vmax < xmin):
                phase = c[k%len(c):]+c[:k%len(c)]
                if seam(phase, word, b):
                    return k, word
    return None


def spectral(c):
    a, b, r, d = matrix(c*2)
    assert a*d-b*r == 1 and a+d > 2
    return a+d


def paired(x, y, w, b):
    assert not x[0] and not y[0]
    assert spectral(x[1]) == spectral(y[1])
    assert seam(x[1], "3", b) and seam(y[1], "3", b)
    vmin, vmax = bound("3"+"2"*60)
    L = [bound(digits(z, 60)) for z in (x, y)]
    least = min(a-vmax for a, h in L)
    greatest = max(h-vmin for a, h in L)
    s = matrix(w)[-1]
    assert least > 0 and 4*greatest < 9*s*s*least
    return [spectral(x[1]), least, greatest]


def prove_maxima(x, w, y, b):
    # Enough windows to include at least one complete period at either end.
    n = 2*RADIUS+max(len(h)+len(z) for h,z in (x,y))
    core = digits(x, n)[::-1]+"3"+w+"3"+digits(y, n)
    targets = (n, n+len(w)+1)
    for i in range(RADIUS, len(core)-RADIUS):
        if core[i] == "3" and i not in targets:
            assert height(core, i, 1) < b
    assert (x == y) == (w == w[::-1])


def check(raw, path=None):
    rows = raw.decode("ascii").splitlines()
    assert len(set(rows)) == len(rows)
    results = []
    stats = Counter()
    bysign = Counter()
    count = Counter()
    witnesses = []
    out = []
    for row in sorted(rows):
        key, x, w, y, b = decode(row)
        odd = len(w)%2 == 0  # odd peak separation
        loc = excess(x, w, y, b)
        if loc is not None:
            why, code = "higher", loc
        else:
            prove_maxima(x, w, y, b)
            changes = [transition(z, b, direction) for z in (x,y) for direction in (0,1)]
            assert all(changes)
            count[key] += 1
            witnesses.append((b, key, row, x, w, y))
            if not odd:
                why, code = "even", changes
            elif x == y:
                assert changes[0] == changes[2]
                why, code = "mirror", changes
            else:
                why, code = "both", [changes, paired(x, y, w, b)]
            out.append((b, " ".join(map(str, (b, *key, x[0] or ".", x[1],
                         w or ".", y[0] or ".", y[1],
                         *(f"{j}/{v}" for j,v in changes))))))
        stats[why] += 1
        bysign["odd" if odd else "even"] += 1
        results.append([row, b, x, y, why, code])
    assert len(count) == len({b for b, *_ in witnesses})
    text = "# b*10^18_floor A B C root left_head left_period between right_head right_period L- L+ R- R+\n"
    text += "".join(line+"\n" for _,line in sorted(out))
    if path is not None:
        assert Path(path).read_bytes() == text.encode()
    else:
        return text
    return dict(digest=sha256(raw).hexdigest(), count=len(rows), distance=bysign,
                retained=len(witnesses), distinct=len(count), multiplicity=Counter(count.values()),
                duplicates=sorted(z for z in witnesses if count[z[1]]>1),
                data=sha256(text.encode()).hexdigest(),
                reason=stats, examples=[z for z in results if z[-2] == "both"],
                actions=sha256(json.dumps(results, separators=(",", ":")).encode()).hexdigest())


if __name__ == "__main__":
    raw = Path(sys.argv[1]).read_bytes()
    if sys.argv[2:] == ["--list"]:
        sys.stdout.write(check(raw))
    else:
        assert len(sys.argv) == 2
        print(json.dumps(check(raw, Path(__file__).with_name("maxima.txt")), indent=2))
