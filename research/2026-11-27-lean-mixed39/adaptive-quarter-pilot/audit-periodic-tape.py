"""Independent matrix-arithmetic replay for the two periodic padding cases."""
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

spec = spec_from_file_location("tape", Path(__file__).with_name("audit-window-tape.py"))
tape = module_from_spec(spec)
spec.loader.exec_module(tape)
word, center, radius, cap = tape.word, tape.center, tape.radius, tape.cap

def audit(left, right, word=word, center=center, radius=radius):
    pL, pR = len(left), len(right)

    def digit(j):
        if j < 0:
            return left[j % pL]
        if j >= len(word):
            return right[j % pR]
        return word[j]

    def box(j):
        dirs = [[digit(j + k * i) for i in range(1, radius + 1)] for k in (-1, 1)]
        tails = [sorted(tape.cf(w, x) for x in (Q(1, 4), Q(4, 5))) for w in dirs]
        return tuple(digit(j) + a + b for a, b in zip(*tails))

    lo, hi = -radius, len(word) + radius
    near = [(j, box(j)[1]) for j in range(lo, hi) if j != center]
    far = [(j, box(j)[1]) for j in [*range(lo - pL, lo), *range(hi, hi + pR)]]
    for j in range(lo - pL, lo):
        assert box(j) == box(j - 19 * pL)
    for j in range(hi, hi + pR):
        assert box(j) == box(j + 23 * pR)
    return box(center), near, far, box

good = audit([1, 2], [2, 2, 1])
assert all(u <= cap for _, u in good[1] + good[2])
assert Q("4.37359157703839") <= good[0][0] <= good[0][1] <= Q("4.37359157703849")

pad = [2] * 64
pad[53:58] = [3, 1, 3, 1, 3]
bad = audit([2], pad)
assert all(u <= cap for _, u in bad[1])
assert [j for j, u in bad[2] if cap < u] == [55]
assert Q(454, 100) <= bad[3](55)[0]
assert bad[0][1] <= Q(438, 100) < bad[3](55)[0]

u = [int(i) for i in "11231323"]
v = [int(i) for i in "1211231323"]
hazel_word = u[::-1] + [3] + v
period = [1, 3, 2, 3]
hazel = audit([period[(-j-1) % 4] for j in range(4)],
              [period[(j-len(hazel_word)) % 4] for j in range(4)],
              hazel_word, len(u), 24)
assert all(u <= Q(422, 100) for _, u in hazel[1] + hazel[2])
sqrt_lo = Q("3.162277660168379331998893544432718533")
sqrt_hi = sqrt_lo + Q(1, 10**36)
assert sqrt_lo**2 < 10 < sqrt_hi**2
B = [(13369 - 452 * x) / 2769 for x in (sqrt_hi, sqrt_lo)]
assert Q(422, 100) < hazel[0][0] <= B[0] <= B[1] <= hazel[0][1]

print(json.dumps({
    "hazel_center_box": list(map(str, hazel[0])),
    "hazel_noncentral_windows": len(hazel[1]) + len(hazel[2]),
    "good_center_box": list(map(str, good[0])),
    "good_noncentral_windows": len(good[1]) + len(good[2]),
    "bad_near_windows_passing": len(bad[1]),
    "bad_far_windows_checked": len(bad[2]),
    "bad_far_failing_positions": [55],
    "bad_far_lower": str(bad[3](55)[0]),
}, indent=2))
