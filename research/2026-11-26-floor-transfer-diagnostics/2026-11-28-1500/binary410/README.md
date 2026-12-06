# Exact binary fiber at 4.1 and an extra-3 witness just above it

This is a diagnostic for the Berstein interval project. It independently rederives the binary symbolic description from
[the earlier exact classification](../../../2026-11-24-near-4p1/binary-exact-fiber.md),
tightens its dimension bounds, and exhibits a neighboring actual point.
It proves **no new interval or gap of the full spectra**.

## Complete fiber within the binary product

Let $K_2$ be the regular continued-fraction Cantor set on digits 1 and 2,
and $F_w$ the usual continued-fraction prefix map. To solve $x+y=11/10$
for $x,y$ in $K_2$, maintain a projective matrix $m$ expressing the relation for the current two untranslated tails.
On the left digit (a), change (m) to (mF_a); on the right digit (a),
change (m) to (F_a^{-1}m). The next side is chosen by the current matrix,
and all digits 1 and 2 on that side are considered. The rational interval $J=[73/200,733/1000]$ is invariant under both maps and contains $K_2$.
Omit a child only if its relation cannot meet (J\times J). The checker
independently evaluates this feasibility at each rational endpoint and
linear breakpoint, and in each intervening open chamber.

The finite reachable graph has 52 states and 59 edges. There is one dead
state; the 51 live states have mirrored terminal components of 23 states.
No path consumes more than two consecutive digits from the same side.
Every actual binary solution therefore follows an infinite path. Conversely,
at each finite path take a feasible pair in its residual (J\times J) and lift
through the two prefix maps; the exact affine equation holds under the lift.
Both prefixes grow without bound along any live itinerary, so their
cylinders shrink and compactness gives the unique limiting solution to that
itinerary.

The two initial paired prefixes are (12,21) and (21,12). In the first phase
the exhaustive paired first-return words are:

| left | right |
|---|---|
| 12221 | 22112 |
| 1221122 | 2212211 |
| 122111112 | 221211111 |
| 122111212 | 221212111 |

The other phase swaps the columns. The certificate checks that all live paths
return to the chosen phase state and that these are all first returns. This is an alternative finite-automaton verification of the already
known full classification, not a new classification result. In the first
phase the left residual digits form the four-map CF IFS shown above. The
second projection is a bi-Lipschitz image by the root affine relation.
On ([1/3,3/4]) the maps are separated because return words are prefix-free.
Lower derivative pressure on all five-return cylinders and upper derivative
pressure on all six-return cylinders give
[
  55/384 < \dim_H \{x\in K_2 : 11/10-x\in K_2\} < 16/111 .
]
The pressure terms are bounded by exact integer comparisons, not by their
floating-point candidates. The upper test also bounds upper box dimension,
by stopping cylinders.

## A neighboring point which needs a second 3

Take outward prefix words `1212211112111111` and `2122121132111212`,
both followed by (\overline{2}), around a marked central 3. The marked
height is (4.100000338980218\ldots). An exact depth-15 outer search
excludes every strictly binary pair in a small open window containing it.
The independent checker visits 287 paired-prefix nodes and uses exact
rational bounds, not the dyadic search's floating midpoint. The displayed
two-sided sequence contains exactly two 3s; the other 3 is below 3.957733 and
all digits 1 or 2 have height below 4.1. Thus this is an actual Markov value.
An increasing all-2 spacer between copies of the same finite defect block
gives the same one-sided Perron limsup, hence the corresponding Lagrange
value.

Since this value is below 4.4, a Markov witness cannot contain any digit
at least 4: digits at least 5 are already too large, and at a digit 4 the
two tails with digits at most 4 contribute at least 1/5 each. If such a witness
used only one 3, its height would be a marked binary-product value in the
excluded window, impossible. The minimum number of 3s in a two-sided witness
for this particular point is therefore exactly two. The excluded window is
**not** a gap of the full Markov spectrum.

## Replay

```sh
python3 exact-fiber.py
python3 check-exact-fiber.py
python3 fiber-pressure.py
python3 verify-one-three.py
```

The final command reads the archived explicit witness and exclusion bounds
in `one-three-point.json`. `find-one-three.py` is just the optional discovery
script for that witness. `binary-outer.cpp` generates the original outward
dyadic search; the independent exact check does not run that binary.
