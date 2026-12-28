# Review boundary and checks

Base `3fe543edb39a189293b68fd0aa4f3702b45d13bb`, pinned upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The [two-step determinant argument](matrix.md) and the identity
for the derivative of the periodic sum were inspired by the
[periodic-sum proposal](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/periodic/README.md).
The [variable-length proposal](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/profile/length.md)
asks for end distributions independent of the middle length.
Here the test uses the full length from each site out to both
ends and the alphabet bound can be any integer at least 4.
The proof keeps a fixed ordinary length and sums the corrections
to the two-block model. In particular no periodic normalization,
mixing theorem for the shift or estimates involving a limit
of variable block lengths are assumed from those proposals.
No external PR code was run.

The [earlier word bounds](../2026-12-28-absolutely/words.md)
in this draft supply (2), the branch and safety estimates, and
continuity of the pressure zero. The analytical steps including
the uniform summability of all failed tests, the cyclic closing
error and the passage to arbitrarily long distinguished blocks
require mathematical review.

## Finite test

Python 3.12.2, one local process at a time, 30 CPU seconds per
command. Both comparisons completed exactly.

```sh
set -eo pipefail
ulimit -t 30
p=research/2026-12-28-periods
v=theory/verified
time python3 -BS "$p/check_cuts.py" | diff -u "$p/cuts.json" -
time python3 -BS "$v/check-binary-pressure.py" | diff -u "$v/binary-pressure.json" -
```

[check_cuts.py](check_cuts.py) uses counting measure on the
block values and exponent 1 on the word weights, with an
extra factor $3/2$ at every 12 including across cuts. This
tests the finite identities outside the pressure normalization.
The two-letter test still crosses at most one link even with
one-letter blocks. The ceiling is $41/10$, with four-digit
extremal exteriors in $\mathbb Q(\sqrt2)$. At this ceiling a
4 digit fails even the singleton test.

* Enumerate ternary strings with the nine block layouts
  $1^k$, $1\le k\le6$, and $(1,2,1),(2,1,2,1),(2,2,2)$.
  The 2,631 cases include 425 with all adjacent pairs passing
  but the concatenation failing, and 2,519 nonzero corrections
  of length at least three blocks.
* Compare the product of all link and longer interactions to
  the exact weight, the first-segment recursion to the direct
  alternating sum, and the two cyclic sums in (12).
  For the six ordinary layouts independently form matrices
  for each segment followed by a link. Sum traces over
  compositions with coefficient $k/j$ and compare to the
  wordwise cyclic expression. [Output](cuts.json) records the
  rational sums for these checks. They are approximants of
  the circular expansion at small block size, with no claim
  that the omitted terms are already small for these layouts.

The next questions are how accurately a cap fixed at one end
of a short interval controls the variation throughout it and
whether the leading coefficient at $4.1$ is common to both
sides. No interval of the spectrum is certified by the finite
sign and multiplicity checks.
