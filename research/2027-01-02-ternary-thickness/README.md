# Uniform thickness obstruction for every ternary continued-fraction subset

January 2, 2027. This is an elementary geometric strengthening of the
[short-return Hall obstruction](../2027-01-02-hall-sibling-obstruction/README.md).
No spectral gap or nonexistence of a sum interval is asserted.

Let C_3 denote the compact set of [0;a_1,a_2,...] with every
a_i in {1,2,3}. Consider a nondegenerate compact subset K of C_3,
or its image under an affine scaling and a continued-fraction
past-coordinate transformation with denominator proportional to
1+r x, 0<=r<=1. Then there is a bounded complementary gap G of K
whose distance from one of its endpoints to the corresponding endpoint
of the entire hull of K is at most

    (21931/24725) |G| < 0.887 |G|.

Consequently, every Cantor subset of C_3, also after any such
past-coordinate transformation, has Newhouse thickness at most
21931/24725. This uses only that for any presentation of the gaps,
each bridge adjacent to a particular gap cannot extend beyond its
corresponding endpoint of the whole convex hull. Thus the product
of the thicknesses of two such Cantor sets is strictly below 1.
The usual sufficient Newhouse thickness-product criterion cannot
establish a sum interval for these physical ternary tail sets,
no matter how they are restricted by forbidden words.

This is a limitation of a sufficient criterion, not an assertion
that the sum has empty interior. The distinction matters because
ternary-tail interval constructions are already known in this project.

## 1. A uniform rational hull

Every infinite ternary tail lies in [1/4,1], since
x=1/(d+x') with d in {1,2,3} and 0<x'<1.
The operation

    [a,b] -> [1/(3+b), 1/(1+a)]

preserves the property of containing all tails. Applying it three
times gives [a,b]=[5/19,19/24]. It also contains the image of each
of its own three one-digit maps. The three outer child intervals
I_d=[1/(d+b),1/(d+a)] are strictly disjoint and ordered
I_3, I_2, I_1.

## 2. All possible first-divergence pairs

In increasing tail coordinate order, consider two distinct children
[A,B] and [C,D] of this common hull, with B<C. After any
past-coordinate fractional-linear transformation with denominator
proportional to 1+r x, the adjacent ratios (in the corresponding
orientation) are

    left length / gap = (B-A)/(C-B) * (1+r C)/(1+r A),
    right length / gap = (D-C)/(C-B) * (1+r B)/(1+r D).

The left ratio is increasing in r on [0,1]. Its exact maximum at r=1
for the three choices of children is

| Increasing child pair | Upper bound on the left ratio |
|---|---:|
| 3, 2 | 21931/24725 |
| 3, 1 | 16147/77165 |
| 2, 1 | 16147/19565 |

Every bound is below 1; the largest is 21931/24725. The exact outer
hull even gives the sharper algebraic bound (9-sqrt(21))/5. Indeed,
by compactness its extrema m,M satisfy m=1/(3+M), M=1/(1+m), so
m=(sqrt(21)-3)/6 and M=3m. Substituting m,M into the same left-ratio
formula gives (9-sqrt(21))/5, (5-sqrt(21))/2, and
(4sqrt(21)-6)/15 respectively. The first is largest since
7sqrt(21)<33 and 3sqrt(21)>7, and it is below 1 since sqrt(21)>4.
The rational bound suffices for the proof. If narrower
subsets of the original intervals are used, their separation can
only increase and the width of the left interval can only decrease.
The same bound holds after a common finite prefix, because appending
one continued-fraction digit d changes the past parameter r to
1/(d+r), which remains in [0,1]. A reversal of orientation swaps
the two sides but does not change lengths.

## 3. A gap for an arbitrary compact subset

Take the longest common prefix of the unique infinite ternary CF
expansions of all the elements of the original compact set K.
It is finite because K has at least two distinct points. Strip this
prefix, absorbing it into the common past-coordinate transformation.
There are at least two occupied first-digit child intervals. Use the
leftmost occupied child and the next occupied child in the original
tail coordinate, regardless of whether the common prefix preserves
that orientation.

The maximum point of the compact set in the first child and the
minimum in the next child bound an actual bounded complementary gap.
No other occupied child can lie between them. Its length is at least
the separation of the two original outer intervals. The distance
from the first endpoint of this gap to the corresponding extremal
point of the entire set is at most the width of the first outer
interval. Formula (2), including common-prefix transformation
and possible orientation reversal, gives the stated bound. This
argument does not require K to be graph-directed, a finite-type set,
a union of full cylinders, or even perfect.

For a Cantor set, in any Newhouse gap presentation the adjacent
bridge on this extremal side is no longer than that entire distance
to the hull endpoint. Hence its bridge/gap ratio is bounded above
by the same constant. Taking the infimum over gaps and the supremum
over presentations preserves the upper bound. Affine scaling does
not affect any ratio.

## 4. Connection with the spectra and limitations

For a bi-infinite sequence of Markov height < 4.4, every digit is
at most 4 (the height is strictly larger than its central digit).
Each tail is at least 1/5 since all digits are at most 4.
A digit 4 would thus force a central height at least 4+2/5=4.4,
a contradiction. All such sequences are ternary. Accordingly,
on the still-unsolved low portion of Berstein's interval, this
thickness-product obstruction is independent of the particular
short or long forbidden-word language, for constructions using
these ordinary physical continued-fraction tail Cantor sets.

The theorem does not bound thickness after arbitrary coordinate
changes not covered above, or prevent interval constructions
by parameter-dependent coverings, crossing methods, non-Cantor
decompositions, or any other argument not requiring the classical
thickness-product hypothesis. It makes no claim about gaps or
endpoints of L or M. No Lean or interval-registry update.

## Exact check

The three rational comparisons are small enough to verify by hand.
The included ratio-check.py verifies them by the formula and by
direct normalized lengths at r=1 independently, checks the hull
and the order of child intervals, and compares the maximum with
887/1000. Reproduce with

    python3 -BS ratio-check.py | diff -u ratio-receipt.json -

A separate exploratory audit of the explicit 220- and 222-block
literal languages found every one-digit branch pair already had
optimistic ratio <1, with upper maxima <0.822 and <0.823 respectively.
The universal argument proves more than those finite state checks
and does not depend on them.

## Additional exact 12-label finite-chart control

At the original Q32/Z8192 resolution of the unconditioned fixed-grid
study, the last-return-conditioned 222 chart (12 last-return hulls per
arm, 9,216 rows) also vanishes. The exact direct matrix replay and
independent digitwise merged-interval replay from #210 agree after all
thirteen rounds, including the terminal zero. There are 7,563,328
exact sample-move records and both empty terminal sparse files are
byte-identical. This extra control is a statement about the specified
fixed-cell chart, not a consequence of the general thickness bound.
Replay from the sibling-obstruction directory with its existing
compiled direct and independent tools:

    ./direct 222.graph 32 8192 0 60 0 3 >direct32.sparse 2>direct32.log
    ./independent 222.graph 32 8192 1 60 0 3 >independent32.sparse 2>independent32.log

Compare the logs with the attached exact receipts. No interval claim.
