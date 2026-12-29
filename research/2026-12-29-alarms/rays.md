# The largest languages and their attained ceilings

## A local rule at every threshold

Let $b$ be the exact value called `LOW` in
[positions.py](../2026-12-29-thresholds/positions.py). Use either
of the following choices.

* Observe the past through the **end** of the nine-edge path.
  Use $b\le t\le H$ and keep the 22 paths.
* Observe the future from the **start** of the nine-edge path.
  Use $U=4.31181\le t\le H$ and keep the two paths of the
  [maximum](cost.md#geometry-of-an-isolated-occurrence).

Call a kept location a site. No height elsewhere exceeds the
lower endpoint of the indicated range. This includes 1 and 2,
and all the paths outside the list of 149 by the
[earlier enumeration](../2026-12-29-thresholds/plateau.md).
For the first choice, all the 127 optional paths have height
at most $b$ at the mark, by [sites.py](sites.py). For the second,
the other 20 paths are bounded strictly below $U$ as well.

The score $\Phi$ at a site is the actual height there with the
unobserved tail replaced by its largest contribution in the ordinary
graph. The nine-edge path is kept in full. This score is a continuous
function of the path, equal to a constant depending on the site
type plus the fractional value of the whole observed arm. Give
nonsites score zero. The maximum and upper limit used below can
equivalently include the discarded optional tests with analogous
scores when above the lower endpoint. For the description on the
closed interval use just the sites.

**Claim.** In the stated range the largest language by inclusion
consists exactly of all paths with every score at most $t$.
Denote this shift by $Y_t$.

Sufficiency follows from the definition and the bound outside the
sites. For necessity, consider the first choice.
When an admissible path for any test family passes a site, replace
the future beyond the nine edges by a maximizing right graft with
no later occurrence from the list of 149. The same tests pass up to
and including the site. No subsequent test is triggered and the
height at the site becomes precisely the score. Thus any rule
guaranteeing the ceiling requires this score to be at most $t$.
The second choice uses the left graft and no earlier occurrence.

Here are the finite checks for the replacement. In the graph $G$
that avoids the list of 149, keep the possible pairs of entry and
exit vertices for the nine-edge path read allowing one hit on the
last digit, as in [the construction](../2026-12-29-thresholds/plateau.md#a-way-to-change-just-one-side).
On the hidden side maximize the contribution over all such endpoints
with continuations in $G$. The right maximum agrees with the full
one for **all 22** paths. The left maximum agrees on 17, including
the two needed here. Agreement is checked by the infinite strings.
The new right ray cannot create a later occurrence since such an
occurrence uses only the fixed nine edges and that ray.
The same observation holds on the left. In particular, no
assumption of independence of the two grafts is needed.
The five failures on the left do not prove any change of the
optimal rule outside the range asserted for future observations.

## Records

Use $I$ for the chosen range and put
$$
 V=\{t\in I:\text{some }z\in Y_t\text{ has a height equal to }t\}.
$$
One may include the actual nonsite heights in maxima of heights,
but the score at a nonsite is defined as zero. Above the lower
endpoint, $t\in V$ if and only if one site has score $t$ and all
scores are at most $t$. In one direction a height $t$ forces an
equal score. In the other use the maximizing graft at the site.
For $t=U$ the same proof works, since the other heights are strictly
lower. At $b$ the equivalence follows by using the exchanged pair
of the [isolated example for `LOW`](../2026-12-29-thresholds/plateau.md#finite-reduction-on-the-stated-range)
whose right arm is maximal for the observed nine edges. In fact,
this is the location from 18 with digits `121311233`, as checked by `sites.py`.
For this last endpoint only an actual attainment is needed below.

Compactness and shifting a witnessing position to the origin
show $V$ closed. Also $V\subset M_3$ by the ceiling condition.
If $Y_u\subsetneq Y_v$, a path in the difference has a score
greater than $u$. Maximizing the score at one position on the
compact shift $Y_v$ gives an element of $(u,v]\cap V$.
Conversely each such element gives a path in the difference,
since its height exceeds $u$.

For the remainder let $I=[U,H]$. Define $W$ by requiring a single
bi-infinite ordinary path on which the limsup of actual heights
and the limsup of scores at sites (zero elsewhere), towards positive
time, are both $t\in I$. This implies membership in $L_3$ by uniform
contraction of omitted continued-fraction tails. A limit of translates
at positions with heights tending to $t$ belongs to $Y_t$ and
attains $t$, so $W\subset V$. In particular $H\in W$ by concatenating
the isolated bridges with increasing numbers of the checked periods at
both ends. In the avoiding graph use vertex 37 as the all-2 loop.
All detected occurrences in these concatenations are the indicated
central ones, and both the scores and the actual heights there
converge to $H$.

Both sets are contained in the union of two translated ordinary
arm sets. In fact, in this range only the two specified sites can
realize the score of a record. The unobserved side contributes a
constant for each and the observed side is an ordinary arm.
