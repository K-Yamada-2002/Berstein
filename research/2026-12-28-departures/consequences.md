# Returns and the component of the constant 2 word

Use $D_\pm,P_\pm$ as in [the statement](README.md) and
$C=\max(D_+,D_-)$. Assume the least period of $w$ is at most 16.

## Long finite matches

Suppose $C\in[4.1,4.312]$. A finite maximal match is a block agreeing
with a phase of $w^\mathbb Z$ with a disagreement at each neighboring
position. Require unbounded lengths of such blocks in a one-sided
sequence. Both their left and right boundary positions must tend
to infinity along a suitable subsequence, since an unbounded sequence
of lengths at a bounded left position would force an infinite match
in a single phase.

If the Lagrange constant is finite, the digits are eventually bounded.
Take a bilateral limit at each kind of boundary with phases fixed.
Each limit has height supremum at most the Lagrange constant. This
uses convergence of the coefficients with their increasing finite
pasts at every fixed position. The limit at the right boundary is
a departure to the right and that at the left boundary a departure
to the left. Each first disagreement survives in the limit. Thus the
constant is at least $C$.

Conversely, for each $\epsilon>0$ take departures to the two sides
with outer tails eventually all 2 and both height suprema at most
$C+\epsilon$, by [the departure proof](departure.md). Join at
the matching phases with an arbitrarily long string of copies of
the period in between. At every site the resulting height differs
from that of the nearer boundary model by a quantity tending
uniformly to zero as the middle length grows. This follows from
the continued-fraction diameter bound since the farther boundary
is at distance at least half that length. The two mismatches are
unaltered. At least one model has supremum at least $C$, so a site
with height above $C-\epsilon$ in that model is preserved within
$\epsilon$ by choosing the middle sufficiently long. We obtain
two-sided words with 2 exteriors, arbitrarily long finite maximal
matches and maxima tending to $C$. Hence $C\in S$ by the
[padding characterization](../2026-12-28-components/refinement.md).

Finally take such words with $\epsilon\downarrow0$, retaining the
two mismatches and a near-maximal site in each finite part. Concatenate
the parts with runs of 2 of lengths tending to infinity. Away from
the initial prefix, compare each coefficient with its model up to the
midpoints of the two neighboring runs. The common radius tends to
infinity even at those midpoints. This gives limsup $C$ while preserving
the required matches. The minimum is attained.

## Nonprincipal components

On $[4.1,4.312]$ write $S$ for the support of variation of arm
dimension. At any $t$ in this range outside $S$ there is a finite
graph as in the [principal component result](../2026-12-28-components/support.md#2-principal-heights)
with the following properties.

* Its bilateral paths have heights at most $u+e_k$ and it contains
  $X_u$ for some $u>t$. The maximum on the principal component
  is less than $t$.
* Every recurrent nonprincipal component with a periodic orbit
  of least period at most 16 is a **simple cycle**.

Indeed the [exceptional set estimate](../2026-12-28-split-bounds/README.md)
and the upper interval imply that $t<4.31158$ and there is a point
outside the closed set $M$ arbitrarily close above $t$. Choose $u$
there, still below 4.312, and $k$ large enough for
$[u,u+e_k]\cap M=\varnothing$. The principal maximum condition
persists when reducing a previous threshold and enlarging the radius,
by nesting. The path shift is now exactly $X_u$. In fact every path
has $H\in M$, so all paths have $H\le u$ and even have a common
strict upper bound $t_0<u$. Choose $t_0\ge t$ by increasing it if
necessary.

A nonsimple strongly connected component containing such a short
period has paths agreeing with the period forever in one direction
and differing in the other, for **each** direction. Follow a cycle
to a point where a different edge can be taken, using the reversed
graph for the opposite case. The overlap graph labels specify the
full word, so this yields an actual digit mismatch. It follows that
$D_\pm\le t_0$. By (1) in [the statement](README.md), there are
two departures ending at the 2 cycle in their respective directions
with $H<u$. They are paths of the same graph, linking the short
period to the principal component in both directions. This proves
the claim.

The conclusion gives a restriction on a graph chosen near $t$.
A shift can have nonsimple components in which all periods are
long. This argument does not eliminate them.
