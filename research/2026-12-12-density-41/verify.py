"""Exact checks of the IFS hypotheses and spectral seeds. Run without -O."""
from fractions import Fraction as Q
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Enable assertions")

J = (Q(1, 3), Q(3, 4))
identity = (1, 0, 0, 1)


def multiply(m, n):
    a, b, c, d = m
    e, f, g, h = n
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)


def inverse(m):
    a, b, c, d = m
    return (d, -b, -c, a)


def cf(word):
    m = identity
    for digit in word:
        assert digit in "12"
        m = multiply(m, (0, 1, 1, int(digit)))
    return m


def value(m, x):
    a, b, c, d = m
    return (a*x+b)/(c*x+d)


def ends(m, interval):
    a, b, c, d = m
    assert (c*interval[0]+d)*(c*interval[1]+d) > 0
    return tuple(sorted(value(m, x) for x in interval))


def conjugate(m, n):
    return multiply(m, multiply(n, inverse(m)))


def determinant(m):
    a, b, c, d = m
    return a*d-b*c


def check_system(maps, domain, pairs):
    # Affine normalization scales all logarithmic derivative gradients equally.
    spans = []
    rho = distortion = Q(0)
    for m in maps.values():
        a, b, c, d = m
        assert determinant(m) > 0
        lo, hi = ends(m, domain)
        assert domain[0] < lo < hi < domain[1]
        spans.append((lo, hi))
        for x in domain:
            rho = max(rho, determinant(m)/(c*x+d)**2)
            distortion = max(distortion, abs(2*c/(c*x+d)))
    assert rho < Q(1, 2)
    assert all(b < c or d < a for (a, b), (c, d) in combinations(spans, 2))
    assert len(set(sum(pairs, ()))) == 4
    margins = []
    for i, j in pairs:
        c, d = maps[i][2:]
        e, f = maps[j][2:]
        lower = abs(2*(c*f-e*d)) / (
            max(abs(c*x+d) for x in domain)*max(abs(e*x+f) for x in domain))
        margins.append(lower-4*distortion*rho)
    print(len(maps), "maps, rho <=", rho, "minimum margin", min(margins))
    assert min(margins) > 0


for digit in "12":
    lo, hi = ends(cf(digit), J)
    assert J[0] <= lo < hi <= J[1]
mass = Q(0)
for w in product("12", repeat=2):
    a, b, c, d = cf(w)
    mass += 1/(c*J[1]+d)
print("binary pressure sum at 1/2", mass)
assert mass == Q(6476, 6435) > 1
binary = {"".join(w): cf(w) for w in product("12", repeat=4)}
check_system(binary, J, [("1111", "2222"), ("2111", "1222")])

left = cf("12")
right = multiply((-10, 11, 0, 10), cf("21"))
I = ends(left, J)
single = {}
for name, p, q in [("A", "12221", "22112"), ("B", "1221122", "2212211")]:
    h = conjugate(left, cf(p))
    a, b, c, d = multiply(h, inverse(conjugate(right, cf(q))))
    assert b == c == 0 and a == d != 0
    assert determinant(h) < 0
    single[name] = multiply(h, h)
paired = {i+j: multiply(single[i], single[j]) for i, j in product("AB", repeat=2)}
check_system(paired, I, [("AA", "AB"), ("BA", "BB")])

z = ends(multiply(right, cf("12")), J)
for sign, word in [(1, "1212"), (-1, "122")]:
    x = ends(cf(word), J)
    assert I[0] <= min(x+z) <= max(x+z) <= I[1]
    diffs = [sign*(a-b) for a, b in product(x, z)]
    assert min(diffs) > Q(1, 300)
    print(word, "vs reflected 2112, signed distance", min(diffs), max(diffs))
assert 2 + Q(8, 5) < 3 + 2*J[0]


# Guard and cap seams for the optional interval criterion.
bans = ("131", "2132", "3132", "2312", "2313")
ternary = (Q(5, 19), Q(19, 24))


def legal(word):
    return not any(ban in word for ban in bans)


def upper(word):
    # Exactly two outward digits give an increasing map.
    x = ternary[1]
    for digit in word[::-1]:
        x = 1/(int(digit)+x)
    return x


for a in range(1, 4):
    assert ternary[0] <= 1/(a+ternary[1]) < 1/(a+ternary[0]) <= ternary[1]
windows = ["".join(w) for w in product("123", "123", "3", "123", "123")]
cap = max(3+upper(w[1::-1])+upper(w[3:]) for w in windows if legal(w))
assert cap == Q(139957, 34155) < Q("4.097702")
seams = {"213": "3", "231": "1", "313": "3"}
for w in map("".join, product("123", repeat=3)):
    if legal(w):
        assert legal(w+seams.get(w, "")+"222")
print("guard", cap, "all legal suffixes can reach 222")
