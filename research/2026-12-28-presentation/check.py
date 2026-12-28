"""Finite sanity checks for the tree theorem, independent of path searches."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product


def bounds():
    a, b = Q(".263"), Q(".792")
    assert (3 + 6*a)**2 < 21 < (3 + 2*b)**2
    lo = {i: 1/(i+b) for i in (1, 2, 3)}
    hi = {i: 1/(i+a) for i in (1, 2, 3)}
    ratios = []
    for i, j in combinations((3, 2, 1), 2):
        gap = lo[j]-hi[i]
        assert gap > Q(".05")
        ratios.append((hi[i]-lo[i])*(1+lo[j])/(gap*(1+lo[i])))
    assert max(ratios) == Q(83582, 94043) < Q(".89")
    assert max(ratios)*Q("1.01") < Q(".91")
    assert Q(".05")*Q(".90")/(4*(b-a)*Q("1.01")) > Q(".01")
    assert Q(".92")/Q(".96") < Q(".96")
    assert Q(".99")/Q(".97") > Q("1.02")
    assert Q("1.02")*Q(".97") < 1
    assert Q(".99")*Q(".05")/4 > Q(".01")
    print("extreme diameter / gap <=", max(ratios))


# Leaf pieces are solid intervals. Store alternating positive widths, gaps.
def profile(word):
    gaps = word[1::2]
    data = []
    for r in sorted(set(gaps), reverse=True):
        parts = [word[0]]
        for g, w in zip(gaps, word[2::2]):
            if g >= r:
                parts.append(w)
            else:
                parts[-1] += g + w
        data.append((r, min(parts)))
    return sum(word), data


def test(a, b, num, den):
    wa, ra = a
    wb, rb = b
    if any(den*r > num*wb for r, _ in ra):
        return False
    if any(den*s > num*wa for s, _ in rb):
        return False
    return all(num*x >= den*s or num*y >= den*r
               for r, x in ra for s, y in rb)


def compare(words, num, den):
    @lru_cache(None)
    def recurse(a, b):
        if len(a) == len(b) == 1:
            return True
        for u, v in ((a, b), (b, a)):
            for i in range(1, len(u), 2):
                if (den*u[i] <= num*sum(v)
                        and recurse(u[:i], v) and recurse(u[i+1:], v)):
                    return True
        return False

    profiles = {w: profile(w) for w in words}
    yes, no = 0, 0
    for i, a in enumerate(words):
        for b in words[:i+1]:
            ok = recurse(a, b)
            assert test(profiles[a], profiles[b], num, den) == ok, (a, b)
            if ok:
                yes += 1
            else:
                no += 1
    assert yes and no
    print("factor", Q(num, den), "pass", yes, "fail", no)
    recurse.cache_clear()


if __name__ == "__main__":
    bounds()
    for digits, length in (([1, 2], 7), ([1, 2, 3], 5)):
        words = [w for n in range(1, length+1, 2)
                 for w in product(digits, repeat=n)]
        for num, den in ((2, 3), (1, 1), (3, 2)):
            compare(words, num, den)
