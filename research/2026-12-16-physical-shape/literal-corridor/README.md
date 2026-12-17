# Literal corridor repair below the current left endpoint

2026-12-16. The old branch misses the closed band
`W = [4.34369025529755, 4.34369025529785]`. A **single different
literal prefix pair** `1221111332322 / 1113211322323` is uniformly
within `10^-18` of every point of W, using actual attained heights
in both classical spectra and the same 17 bans. In particular, any
spectral gap wholly contained in W has width at most `2*10^-18`.
There is no interval inclusion or left-endpoint extension.

## What changed

The search does not seed a complete abstract mask. It first forms
a sparse dyadic-style lattice projection (decimal outward bounds,
48 places) near W by splitting the wider physical cylinder, discarding
pairs disjoint from W. It then tests neighborhoods of the **attained
greedy endpoints** rather than the convex hulls. Only uncovered
neighborhoods are refined further, retaining the actual prefix
matrices and absolute target. Segment-tree lookup picks nearby literal
cylinders; it does not affect soundness. A second implementation,
`verify_cert.py`, uses Fraction arithmetic, no search code and 72
suffix digits for every retained endpoint. It verifies both arms
extend the single alternate donor and never return to the old pair.
At each proper suffix context at least one legal digit continues;
invariance of [1/4,4/5] and separation of the three first-digit
cylinders give attainment by greedy continuation. An outward
enclosure [a,b] for a witness guarantees radius-e coverage on
[b-e,a+e]. The check sweeps the union of these intervals across W.

The direct single-donor replay visited 56,555 coarse nodes (36,367
surviving outer rectangles). Its coarse endpoint neighborhoods left
43,322 components at the target error. Further searches visited
2,545,758 nodes, selected 163,811 candidate pairs and closed those
finite approximation deficits. The greedy endpoint cover uses
204,845 witness pairs, SHA-256
`85294cda0a14223aba35f81c0845db3ad143ff44c0609236a0728e4ef92a868e`.
Its ~11 MB text certificate is regenerated, not checked into Git.
A separate search allowing all A descendants outside the failed pair
also passed, with 204,310 witnesses. Truncation fails the independent
checker. Use `bash replay-donor.sh` here; clean elapsed 30.082 s,
including the truncated negative check. Do not run with `-O`.

All these witnesses inherit the original 17-ban marked-root guard
`12211 / 11132` from the audited
[menu projection](../../2026-12-16-menu-thresholds/README.md#spectral-witnesses).
The two pinned checkers were rerun at radius 30, with unrestricted
[1/4,4/5] residuals and ceiling 4.343461952988399153: 60 noncentral
positions, 278 / 1,274 ordinary visits, 4,096 legal padding joins.
Even W's bottom minus 10^-18 exceeds the ceiling. The Markov and
Lagrange arguments are the same guarded mark and padded limsup,
not consequences of the finite approximation check by itself.

## Why direct descent still fails and what can be repaired

The literal donor sits at refined geometry 10638, bin −31, slice 2,
atom 41. W lies strictly inside the exact physical atom, as verified
by rational inequalities. A nearby reciprocal candidate shares the
geometry but uses bin −30, slice 11, atom 42. Whole-bin worklist trials
terminate on geometry 12248 (bins −85 / −86) after 56 / 53 rows.
Restricting **only the first step** to the physical slice accepts the
entrance but still stops later, after 55 / 51 rows (bins −84 / −86).
Every adopted child still uses whole-bin coverage, so acceptance of
the first step is not a proof. In the first restricted trace, exact
prefix/ratio and target-intersection propagation reaches just three
literal requests: three logged choices are outside the actual child
bin, two are disjoint in absolute height, and the chosen failing
template has no matching request in this logged partial traversal.
One of the actual requests has not been processed at all. This
diagnoses only this trace, not every route through the chart.

Even when carrying the literal height band, a greedy widest-right-
endpoint policy with total append ≤4 and the wider arm advancing
passes six levels then chooses a bad descendant
`122111133232231131131 / 11132113223231213`. Its projection at
absolute word length 22 leaves
[4.343690255297551, 4.343690255297645] completely empty.
Independent Fraction checks of all 344 cylinder rectangles establish
this exact **branch-local** exclusion. The older depth-five negative
control independently excludes W (1,475 rectangles after extending
both prefixes to length 22).

Trying alternate physical prefixes before bisecting the target repairs
that greedy failure. With at most four appended digits in total, both
arms growing each step, a six-choice beam and at most six target splits
along a path, it certifies seven finite rounds using 58 moves and 31
leaves. The [tree](nested7.json) is independently audited with exact
arithmetic including that successive bands cover the parent and both
arms grow. Eight and nine rounds failed under the same policy. Presplitting W into
16 equal pieces before searching certifies eight rounds (351 moves,
166 leaves). A nine-round run presplit into 64 reached its 20,000-call
cap. The eight-round tree has 11 leaves matching an internal side-pair
label, only four also matching its ratio bin, and none of those four
matching an internal target band even with outward endpoint tolerances.
Thus reuse by geometry/bin label alone would not close this tree. A step
certifies coverage by **inner hulls**, not membership in the sums;
the maximum final outer hull width was about 5.75e-14. This small
literal tree is a starting point for a true recursive closure,
not an alternative proof of the stronger finite distance bound.

## Shorter-ban control

Keep the same two physical prefix pairs but replace the 17 bans with
`111312, 1313, 213111, 21312, 3131`. Both pairs are legal; both
finite-window guard implementations pass at 4.34 (16 positions, 256
joins). The 34-state chart is
`8e6ee23026d34bc48d901b461077e150748fd5732fa131edcd3e4f4c9b5f97a7`.
The donors are in geometry 572, bins −31 and −30 (slices 1 and 10),
atoms 41 and 42 respectively. The first whole/slice-only paths still
stop at the **same two side labels** in both languages:
`(context 3, odd, recent 23) / (context 3, even, recent 23)`, atoms
30–34. The five-ban version is geometry 978; the 17-ban version is
geometry 12248. This equality of failure labels is not a spectral gap
and does not identify the two languages.

The five-ban literal tree with the same 16-way presplit also verifies
eight rounds (352 moves, 164 leaves); the nine-round probe hit its cap.
Deleting each failed provisional set from the five-ban seed forced
alternate proof routes: after eight attempts the reachable check
processed 1,512 rows before another failure (initially 54). The
deletions are search controls, not mathematical exclusions and not a
closed mask.

## Next

Keep the literal target intersections after the first step, and try
to hand the finitely many leaves to reusable closed rows. W is in the
precision range where another blanket dense search would again
spend most of its effort outside the physically needed set. The
distinct slice-0 atom 36 question is still open: a 24-pair literal
probe failed to isolate a new exclusion in atoms 36 and 50. No claim
about true gaps of either spectrum or the entire conjectural window.

### Chart replay details

Use the parent draft's pinned recipe to make `narrow.dat` and `cuts16`.
Use the existing `2026-12-14-left-guard-branches/reachable.py` transform
on `2026-12-12-adaptive-bins/verify.cpp` to obtain `local.cpp`, then
apply `physical-root.py local.cpp > physical-root.cpp`. For tracing,
`trace-root.py physical-root.cpp > trace.cpp`. Compile the resulting
files with C++17. The provisional seed is the little-endian word
`0x7ffffffffffffffe` repeated for every geometry and bin. Run the
first fine-slice trace as:

```sh
./trace narrow.dat cuts16 edge-seed.bin 10638 -31 41 7500 trace.bin 2 \
  > trace.status 2> trace.hops
# Expected exit status 2: an uncovered row, not success.
python3 trace_physical.py narrow.json trace.hops trace.status
```

For the shorter-ban graph use the stock chart generator and the same
64/155/509:500 parameters (memory 2, depth 4, spine 10, shape steps
12, balance 3/2), with the two literal pairs as seeds and no length-six
restriction. Regenerate the independent shape and ratio receipt with
`CORRIDOR_BANS=./five.json python3 donor_chart.py graph/five.json ...`.
`cut_failed.py five.dat 34 572 -31 1 41 8` reproduces the first
eight five-ban feedback trials. Neither script is part of certifying
the endpoint and finite tree proofs.

Resuming the five-ban feedback pilot from its eight deletions for a
further 18 attempts did not close. It repeatedly shifted the missing
cells to adjacent ratio bins and finished before an uncovered row
after processing 1,057 rows. The final heuristic seed (not a proof)
has SHA-256
`c26529a9b1f99c2bf9549c8299e0fe8d38942c7e4b741f5a359238767fb7e4de`.
This plateau favors carrying literal target intersections over further
whole-bin exclusions.

## December 17 continuation

[Target-first rollback](target-first-rollback.md) verifies nine finite rounds over W in both languages and a full chart-bounded nine-round path cover for the 17-ban language. Neither closes an infinite certificate.
