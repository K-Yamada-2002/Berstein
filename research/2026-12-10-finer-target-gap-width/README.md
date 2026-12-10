# A finer global upper bound for possible gaps in [4.1, 4.52]

There is no open subinterval of `[4.1,4.52]` of width at least
**2 × 10⁻⁹** disjoint from the classical Lagrange spectrum, and
hence none disjoint from the classical Markov spectrum. This strengthens
the previous `9.5 × 10⁻⁸` bound by a factor of 47.5. This does **not**
establish continuous inclusion or the left endpoint of the component
containing 4.52. It does not rule out an accumulation of narrower gaps. The fine pass exhibits 273,473,242 distinct points in
3,419 independently replayed shards.

The same method with ten million witnesses in each of two shorter windows
gives the stronger local bound **2 × 10⁻¹¹** inside
`[4.09995, 4.10005]` and inside
`[4.373373241262008, 4.373473241262008]`. This constrains the width
of a disjoint subinterval **contained in** either window, not a gap that
extends beyond its edges.

## Mathematical argument

Let `a=4.1`, `h=4.373473241262008`, and let
`g∈(h,4.373473241262009)` be the established left reach of the
continuous interval through 4.52. We use the
[B19 exact bracket](../2026-12-08-r7-prefix19-exact-guard/README.md) and
the inclusion already used in the
[previous width bound](../2026-12-09-target-gap-width/README.md).
The inclusion ledger and the component endpoints do not change.

1. Tile `[a,h]` on the exact `10⁻¹⁵` grid with contiguous windows of
   80,000 requested bins of mesh `10⁻⁹` (shortening the final window).
   Inside each window take the exact rational grid obtained by rounding
   up the window length divided by its prescribed number of bins; shorten
   the final bin if necessary. Every resulting bin has width at most `10⁻⁹`.
2. For each bin the certificate gives a finite word in `{1,2,3}`.
   Extend it with 2s indefinitely on both sides. The Perron maximum is
   the largest height at a 3 in the word, as all other positions are
   bounded by `18/5`. Two independent implementations verify that
   this maximum is strictly inside the assigned bin, including the
   final shortened bin. One result is recorded per bin, not per
   attempted word. Different bins have distinct points.
3. The exhibited maximum is a Markov value. Periodically repeat the
   same word with longer and longer separating runs of 2s. Every
   height at a 3 converges to its padded value, and separator
   positions stay bounded by `18/5`. Their periodic Lagrange maxima
   converge to the padded maximum. Closedness of the classical
   Lagrange spectrum gives membership there too.
4. A disjoint open interval between two occupied bins has width
   strictly smaller than the sum of the adjacent bin widths, even
   across a shard boundary. Use only the first bin at `a`. From the
   last assigned point to `g`, use the last bin width plus
   `4.373473241262009-h=10⁻¹⁵`. After `g` the known continuous
   inclusion applies. The receipt join checks the entire window
   partition and these inequalities with integers.

## Independent computation

The finder and the old dyadic verifier are unchanged from the pinned
main `083669d57547acfb40c0aeb1a02b257acd90ace1`. The finder is
not trusted: it outputs only bin indices and finite digit words.

The old verifier encloses `[0;overline(2)]` from consecutive
convergents and rounds every reciprocal outwards on the `2⁶⁰` grid.
The new verifier derives a rational bracket directly by squaring the
bounds for `sqrt(2)` at scale `10¹⁹`. Subsequent reciprocals on each
arm are evaluated as **exact rational numerator/denominator pairs**
without directed rounding at intermediate steps. For all marked 3s it
checks the upper bound by cross-multiplication; at least one 3 must also
pass the strict lower bound. Both implementations independently check
the index range, uniqueness, and completeness of each bin map.

For short words the rational verifier uses a checked four-limb
integer product/sum/scale, with a derived width bound and GMP fallback
for longer words. `audit-arithmetic.cpp` compares 100,000 product
cases and 100,000 sum-and-scale cases against GMP. The checker rejected
a missing bin and an altered word in independent controls. Neither
checker asserts a Lean result or a new interval inclusion.

## Reproduce

```sh
JOBS=6 bash replay.sh EMPTY_WORK_DIR fine
JOBS=6 bash replay.sh ANOTHER_EMPTY_WORK_DIR coarse
JOBS=6 bash replay.sh EMPTY_410_WORK_DIR near410
JOBS=6 bash replay.sh EMPTY_FRONT_WORK_DIR frontier
```

The exact deterministic words are regenerated, audited twice, hashed,
and then deleted shard by shard. `result-fine.json` pins the ordered
SHA-256 manifest and groups of 80 consecutive shards. Each manifest
line is the zero-padded four-digit shard index, a tab, the lowercase
SHA-256 of the finder output bytes, and a newline. The coarse pass
establishes the intermediate `10⁻⁸` upper bound independently, with
54,694,649 padded witnesses in 684 shards. The fine result, manifest
and replay are independent of any exploratory chart or chosen ban.
