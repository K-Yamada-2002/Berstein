# Sharp heights for independent combinations of two marked arms

Use $q=41/10$ or $43/10$. Let $D$ be the set of single fractional
arms in words attaining their maximum $q$ at a marked digit.
All digits are ternary and that digit is a 3. Reflection gives
the same $D$ on both sides, and $q-3-D=D$. Form
$$
    T=3+D+D=q+D-D,\qquad
    S=\{3+x+y:x,y\in D,\ h_i\le3+x+y\text{ at all }i\}.
$$
Here $h_i$ refers to the actual mixed word with arm fractions
$x,y$. No claim that this $S$ equals the variation support is
intended. Use $A$ for the lower endpoint of the determinant-100
gap containing $q$ ([4.1](../2026-12-28-double/README.md),
[4.3](joint.md)).

We show that **every** noncentral site of every mixed word
has height strictly below $A$, with sharp supremum $A$, even
when both arms have arbitrarily long prescribed admissible prefixes.
There are open gaps $(V,U)$ of $T$ and $(L,U)$ of $S$ containing
$A$, in both cases with both endpoints included in the respective
set. All elements of $S$ at least $L$ belong to $L_3\cap M_3$.
The letters $L,U$ on this page designate endpoints of a restricted
problem.

## Exact endpoints

Each entry `a / b` denotes $\langle a;b\rangle$ as in
[the joint calculation](joint.md). Add the two fractions to 3.

| $q$ | Endpoint | One arm | Other arm |
|---|---|---|---|
| $4.1$ | $L=V$ | `2122112221121121331333 / 121333` | `12123121231211121121331333 / 121333` |
| $4.1$ | $U$ | `2122111111211321121331333 / 121333` | `12123121231211322 / 111322211322` |
| $4.3$ | $L$ | `12113123121311321211111113312112112 / 31213113211211221331112112` | `112111131112111311111113312112112 / 31213113211211221331112112` |
| $4.3$ | $V$ | `121131231213 / 1132121111111331211211231213` | `112111131112111311111113 / 3121121123121311321211111113` |
| $4.3$ | $U$ | `121111111133 / 12211211222132213112211133` | `1121322131 / 12211133122112112221322131` |

For $q=4.3$ we get $2.08255\cdot10^{-25}<V-L<2.08256\cdot10^{-25}$.
The check uses the actual words and 140-digit enclosures, avoiding
a floating point equality test. See [code](arms.py) and [output](arms.json).

## Recovering the arms and bounding every competitor

Start at the affine relation $Y=q-3-X$ with the corresponding
necessary factors (39 or 137), using the [same reading rule](../2026-12-28-double/graph.md#the-two-graphs)
and discarding vertices without infinite continuation. It is
enough here to store future equalities. Both streams advance
on infinite paths by the finite graph and run test. Stop once
inside the two-sided part $C$ with both lengths at least 14
for $4.1$ or 10 for $4.3$. The latter differs from the
[previous fixed 24-edge stop](../2026-12-28-rational-variation/fiber.md).
The comparison with the principal part of the respective joint
graph is in [the earlier verification](../2026-12-28-double/check.py)
and [the new one](gap.py). Each is strongly connected.

Reject a stop only if a visible noncentral 3 in the full
two-sided prefix already has lower bound above $q$ for arbitrary
exterior tails in $J$. Use all other entrances and allow all
their continuations in $C$. Every true marked solution passes.
Let $K$ be the union of the two arm projections at these entrances.
For the reverse inclusion we check a stronger statement on **all**
independent combinations from $K$.

Construct a graph with a common root $o$. For each entrance and
each choice of arm, read its prefix then continue at the corresponding
vertex in a copy of $C$ for that projection. Steps on the other
stream are silent. The forward graph reads $K$. For inward
digits reverse it, add an edge labeled 3 from $o$ to a fresh
forward copy of $o$, and allow all paths in the fresh forward graph.
This accounts for the opposite arm as well as the central digit.
Silent runs are bounded. Allowing an infinite backward continuation
that never reaches $o$ can only enlarge the bound.

For each visible 3 of the first graph use the two greedy maxima
at its ends, as in [the lower edge calculation](joint.md#lower-edge-of-the-gap).
Keep the whole subset of possible vertices at each digit. A
passage through $o$ would have to appear in one of those subsets
because the first entrance edge is visible. The check tracks
subsets until the first repetition with parity, including the
entire eventual cycle.

| $q$ | Retained | Rejected | Visible 3s | Upper bound off four edges | Four exceptional maxima |
|---|---:|---:|---:|---:|---|
| $4.1$ | 202 | 4 | 823 | $4.0990652$ | $A$ |
| $4.3$ | 38 | 14 | 1,739 | $4.2999$ | $A$ |

For the four exceptions the exact greedy words equal the two
defining $A$, and **no** maximizing backward path goes through
$o$. Each actual site on a mixed word has finite distance to the
center, so has strictly smaller height. Digits 1 and 2 have
height below 3.6. This proves $K=D$, since on the original
paired continuations the central sum is exact. It also proves
the announced strict inequality for all mixtures.

To see sharpness, after any prefix on either arm one can go
to a specified vertex of $C$ in that arm's copy and read a
window from a maximizing path, with as many past and future
digits as desired. The maximum test has an edge of each
projection type. Repeating on successively longer windows
gives limsup $A$. This can be done in both arms independently.
It also follows that any fixed finite initial stretch of
noncentral positions has a uniform **positive** margin below
$A$ on all mixtures by compactness.

## Finding the two open gaps

A prefix of a projected arm leaves a subset of graph states.
Compute exact minima and maxima of the remaining arm by alternating
greedy digits, reversing the initial choice after an odd prefix.
At a pair of such subsets compare the two extreme sums with
$A$. If both lie on one side record the nearest extreme.
Otherwise split one arm into **all** possible next digits.
The chosen order of splitting is immaterial for coverage.

The tree in `locate` has 47 nodes at $4.1$, with 5 leaves below
and 15 above. At $4.3$ there are 48 nodes with 9 leaves below and
9 above. The last and first extremes are the displayed $V,U$.
Every tied leaf gives exactly those words up to exchange. At any
one leaf each coordinate must achieve its own indicated extreme
to realize the corresponding sum. Thus these endpoint pairs are
also unique up to order. At and above $U$ the competitor bound
already suffices.

For $q=4.3$ every site at the central 3 of `112312131132121`
or its reversal has height above $4.29949>V$ by the free
radius-seven test. A representation in $S$ below $A$ is at
most $V$, so both arms must avoid these factors internally.
Use a product with the automaton for these two words and trim
sinks. The number of vertices changes from 10,338 to 10,427.
The same comparison takes 48 nodes and finds $L,U$ with
uniqueness again. It rules out the whole open interval $(L,U)$
for $S$, including $V$. At $4.1$ use the raw result $L=V$.

## Exact realization and the two exits

At $L$ each row uses one common period on the two arms.
For $4.1$ every noncentral site is below $4.098$, and for
$4.3$ below $4.29946$. This is checked by all radius-24
windows through the two preperiods, the junction, and at
least a full period inside each periodic end, excluding the
center itself. Each period can be followed by all 2s at the
displayed phase with the same bound. The radius-24 check for
the exit uses 12 copies and 48 padding digits. Taking two
increasing numbers of complete periods and increasing runs
of 2s between successive marked blocks realizes $L$ as a
limsup. To justify this with the same finite windows, take
the periodic portions so long that a radius-24 window cannot
meet both a preperiod and the exit. The marked heights
converge to $L$. This proves the endpoint claim.

At every $t\in T$ with $t\ge U$, retain arbitrarily long
prefixes of both arms. From their terminal vertices go to
paths containing arbitrarily long stretches of 1s and 2s
only. The subgraph obtained by deleting all 3s and trimming
sinks has 387 vertices for $4.1$ and 1,459 for $4.3$.
Both streams advance on these paths. Cut deep in the binary
stretches and separate the successive blocks by increasingly
many 2s. Each limiting noncentral window is from an allowed
mixture or is binary. Thus the other limsups are at most
$A<t$ and the central heights converge to $t$. The Markov
realization is the original mixture itself.

In particular at $4.1$ this lowers the sufficient floor
$4.099131$ for [the earlier difference-set inclusion](../2026-12-20-fiber/README.md)
to $4.099014373787601\ldots$. Only the intersection with $T$
is asserted here. Neither $(V,U)$ nor $(L,U)$ is an exclusion
from the ordinary spectra.
