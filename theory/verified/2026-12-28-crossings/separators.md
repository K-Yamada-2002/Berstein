# Short pasts at a split

This sharpens the previously verified ranges of $S=L'$ in the [basic dichotomy](../2026-12-28-component-dichotomy/proof.md).
Write $d(t)$ for the Hausdorff dimension of the fractional arm projection
of $X_t$, $S$ for the points of nonconstancy of $d$ in every neighborhood,
and $L'$ for the accumulation points of $L$. We obtain
$$
 S=L'\quad\text{on}\quad
 (4.082,4.127328)\ \cup\ (4.216371,B_1].
$$
As before, this leaves open whether the whole target lies in $S$.
We also give the cuts used in the [order result](README.md).


## Menu

Read the past in chronological order up to the cut. In reverse
arguments use the order appropriate to that direction. For a split
1,3 use $2^\infty$. For an adjacent split take the indicated
minimum on the smaller digit, or maximum on the larger digit,
under the actual height cap. More precisely the displayed periodic
value bounds all actual tails in that direction. The separator need
only satisfy the cap on the **new** part. In each row use the stem,
then any $q\ge16$ copies of the period, the ending and $2^\infty$.
Letting $q$ tend to infinity gives the separator itself.

For $H\le4.127328$ use the following choices.

| split | condition | chosen side | stem | period | ending | new heights below |
|---|---|---|---|---|---|---|
| 1,2 | past ends in 1 or 2 | min 1 | empty | `113231` | `1132` | 4.082 |
| 1,2 | past ends in 3 | max 2 | empty | `231113` | `2` | 4.082 |
| 2,3 | $H\le4.1255$ on the witnesses | max 3 | empty | `3313` | `3` | 4.082 |
| 2,3 | past ends in 2 or 3 | max 3 | empty | `3313` | `3` | 4.082 |
| 2,3 | past ends in `11,21,231,331` | min 2 | `2132` | `113231` | `1132` | 4.12519 |

Use the third row whenever the cap permits it. The fourth and fifth
rows handle the larger caps. A past ending in `131` admits neither
following digit 2 nor 3, since `1312,1313` are impossible. For two
pasts with common last digit 1, the fifth row works for both if
both allow the respective continuations. Every new height is
monotone in the inward fraction, so the same bound works between
the two pasts.

For the upper range use the exclusions `1313,3131` as in the
[verified high-chain threshold](high-threshold.md).

| split | chosen side | stem | period | ending | new heights below |
|---|---|---|---|---|---|
| 1,2 | max 2 | empty | `2313` | `2` | 4.216371 |
| 2,3 | max 3 | `3313` | `2313` | `2` | 4.216371 |

The first upper row requires that the incoming fraction be no smaller
than that of a past not ending in `313`. At a split in a graph with at
least three fixed past digits this is automatic as `3131` is forbidden.
In comparing two words with different pasts it suffices for this bound
to hold at the smaller of their two past fractions. Indeed **every**
new 3 in the first upper row is in an even position (counting from 1).
Its inward arm has an odd number of intervening new digits, so its
height decreases with the incoming fraction. The second upper row
allows arbitrary pasts.

## Rational verification

The [check](cuts.py) and [output](cuts.json) use the invariant
$J=[.263,.792]$ with three disjoint first-digit images.
For necessary exclusions start with two copies $R,Z$ of $J$.
Here $R$ encloses the previous fraction and $Z$ the as yet unread
tail allowed by all inequalities already imposed. On reading digit $d$
with upper cap $T$ update simultaneously by
$$
 R\gets F_d(R),\qquad
 Z\gets J\cap[1/\sup Z-d,1/\inf Z-d]\cap(-\infty,T-d-\inf R].
$$
This is necessary since the old $Z$ contains $F_d$ of the new
tail and the new height is the digit plus the previous fraction
plus the new tail. An empty interval excludes a word, also if
all extensions of length 12 lead to an empty interval.

For each possible first improvement of a lower-row separator the
script retains at most 20 digits preceding that improvement, including
the specified past when appropriate. It checks the resulting word
for exclusion. After 20 periodic digits the data repeat at each
period, since each period is even. A finite number of exclusions
therefore suffices for the infinite alternating lexicographic order.
The upper-row first improvements are excluded directly by the two
bans, as in the [earlier independent check](../2026-12-27-pressure-support/check_independent.py).

For safety compute the fractional hulls on both sides at every new
3 to radius 20, with any known past included up to that radius,
and 20 actual 2s after the ending. Positions 1 and 2 have height
below 4. In each case 16 periods contain at least $2\cdot20$ digits
plus a whole period, so every boundary window and every periodic
phase for every longer version is already included. For the first
upper row the six possible past suffixes excluding `313` are
`1,2,113,213,23,33`. The rational maximum in both upper rows is
$89341844494542423777/21189278922249661130$.
The infinite version inherits the bounds by convergence at fixed sites.


## The nonprincipal components

Use the [outer graphs and the two-cut lemma](../2026-12-28-component-dichotomy/proof.md).
For $4.082<u<4.127328$ take the radius large enough that
$u+e_k<4.127328$. When $u\le4.12519$ require additionally
$u+e_k<4.1255$. All new heights are strictly below $u$, using
the third lower row where necessary. For $4.216371<u<B_1$
choose $u+e_k<B_1$. In a nonsimple strongly connected component
the two upper bans hold by the [high-chain threshold](high-threshold.md).
The only exceptional periodic orbit cannot be forced by a factor
in such a component, since a path containing it can be continued
to two different infinite futures within the component.

In either direction at a split in a nonsimple component, the
designated branch has at least two distinct infinite futures.
One therefore differs from the limiting separator. The weak
comparison is strict for this choice, so a sufficiently long
finite version followed by 2s lies strictly between the two
continuations. In particular it is not necessary to exclude
a periodic sequence realizing equality at an extremum.
Both cuts exist, so every nonsimple component is principal.

For each $t$ in either open range outside $S$ use the
[neighborhood argument](../2026-12-28-component-dichotomy/proof.md)
with thresholds $u$ in the same range. Locally only finitely
many isolated values of $L$ are possible. For the converse, the basic theorem gives $S\subset L$, and the continuity of the nondecreasing dimension function on $(4,4.4)$ implies $S$ has no isolated point there: if one were isolated, the function would be constant immediately on both sides, with the two constants equal by continuity. This would contradict support membership. Finally $B_1$ is already in $S$ by the [padded chain construction](high-threshold.md), so the endpoint is included.
