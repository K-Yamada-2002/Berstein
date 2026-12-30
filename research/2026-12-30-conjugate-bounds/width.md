# Counting separated groups of high positions

Use the assumptions and the finite graph $Y$ of
[the covering proof](scales.md). Give each orbit of
$X_b\setminus X_a$ its orientation. Its two tails are eventually
periodic, and its early and late ends follow cycles of $Y$ that
contain no marked edges. Use the overlapping **word** graph so
the edge path of a word is unambiguous.

Permit a transition $A\to B$ if some word of $X_a$ goes
from the late periodic word of $A$ to the early periodic word of
$B$, following the indicated phases up to translation on its
two respective ends. Equivalently there is a directed path of
**unmarked** edges from the late cycle of $A$ to the early cycle
of $B$. A common vertex suffices, using the actual word graph
of $2k$-digit states. Indeed a connector is completed by its
given cycles on both sides, and avoiding the marked windows
is equivalent to membership of $X_a$. Thus the transition
itself does not depend on the chosen marker radius. Let $K$ be the largest number of vertices in
a walk of orbits under this rule, counting a singleton as 1.
Even when infinitely many orbits are available the number $K$
is well-defined and at most $J$. Indeed join the paths using
the indicated connectors and parts of the cycles. Each orbit
contributes at least one marked edge. This is a **necessary**
test on a connection. We allow an arbitrary unmarked intervening path
and do not test the sign of a change in height. In particular
$K$ need not coincide with the longest path in
[the exact formula under (E)](../2026-12-29-bridges/rate.md).

For $a<c<b$ fixed and large $Q$, let
$R_Q=\max\{b-t:t\in M[Q]\cap[c,b]\}$. Then
$$
                Q^{-2}\ll R_Q\ll Q^{-2/K}.                      \tag{8}
$$
In particular when $K=1$ this is sharp irrespective of odd ties.
For the stopped model of (6) we have
$$
 N_r\big(P(r)\cap(I\times\mathbb R)\big)
          \ll (1+\log(R/r))^{\,2K-2+\epsilon_b},                 \tag{9}
$$
where $\epsilon_b=0$ if no centered word at $b$ has a second
maximum, and $\epsilon_b=1$ otherwise. One can always use the
smaller of the exponents in (6) and (9).

## Compactness at widely separated marks

For finite words with all included heights $\le b+r$, $r\to0$,
there is a fixed integer $T$ such that among all marked sites
at distance $\ge T$ from either end at most $K$ can be chosen at
pairwise distances $>T$. Otherwise take $K+1$ selected sites whose
mutual distances and distances from the ends tend to infinity,
and pass to a subsequence with a fixed number of all marks
(at most $J$). Make every consecutive distance, including to
the two ends, either fixed or tending to infinity. Form blocks
by fixed distances. Discard blocks at fixed distance to an end.
At least $K+1$ blocks remain, since the selected sites are in
different such blocks. Take simultaneous shifted limits about
one site in each remaining block. They lie in $X_b$,
and have a mark at zero, so each is a translate of one of the
orbits just considered. Take a fixed, sufficiently far positive
cut into the late cycle of the first limit and a fixed negative
one in the early cycle of the next limit. The path between these
cuts in the approximants gives the required transition in $Y$,
since the vertex words at the cuts eventually agree with the
limits. Take the cuts beyond all marks in their respective
blocks. The path is then unmarked, since there is no other
block in between. This contradicts the definition of $K$. The same proof
works with infinite ends.

Discard the two terminal collars of length $T$. Group consecutive
marks together while their distances are $\le T$. The remaining
groups have bounded span $\le JT$ and there are at most $K$ of
them. For small $r$ one group contains the central position since
the stops tend to infinity. A group at the center thus has bounded
positions on either side. All other groups are on a single side.

## The entire upper residual

The lower bound follows from the
[finite slack argument](../2026-12-29-cutoff/transient.md).
Suppose the upper bound fails. Take finite solutions
$t\in[c,b)$ with $\delta=b-t$ and $Q^2\delta^K\to\infty$.
By compactness $t\to b$. Stop at the first continuant $>Q$
on each side. The [stopped-word argument](../2026-12-29-cutoff/left.md#a-long-segment-from-any-finite-solution)
gives bounded digits through the stops, with the actual exterior
fractions retained, and all included heights $\le t$. Apply the
preceding grouping.

Read from the central group towards the right end. The intervening
blocks between consecutive groups, including the last block up to
the terminal collar, number at most $K$. The product of their
continuants is $\gg Q$ by the product bounds, since the groups and
the terminal collar have bounded total length. Therefore some
block has continuant $D$ with $D^2\delta\to\infty$ after taking
a subsequence. The same holds on the left.

In the chosen block on each side retain all but a fixed number
of digits next to its far end. There are only unmarked windows
centered in the block. Use repetition of a vertex within its final
part to continue by an unmarked cycle forever. More explicitly,
start at the vertex whose last digit is $2k+A^{2k}+3$ places
before the last digit of the block. Follow the next $A^{2k}+1$
edges, with centers still inside the block. Repeat the cycle
between two equal vertices. On the left use reversal. Thus all
markers of the modified word are retained ones between the two
chosen blocks. The change at any such mark, including the center,
is $O(D_{\rm left}^{-2}+D_{\rm right}^{-2})=o(\delta)$ by the
common digits through each block except for bounded deletions.
The center stays above $a$, all markers have height $\le b-\delta/2$
and every other height is $<\theta$. This contradicts the gap,
proving (8).

## Fewer recorded scales

To prove (9) repeat the [two tests for a run](scales.md#scales-to-be-recorded).
The marks within $T$ of an end have $\rho_i\ll r$ for a stopped
word and can be ignored by taking $t/r$ large enough there.
For each noncentral group record the largest $\rho_i$ and the
smallest $\ell_i$ of (7) in their truncated bins. The different
$\rho_i$ in a group are comparable by the bounded span. Also
record the side, the number of marks, all relative offsets and
which one gives the smallest $\ell_i$. These data have bounded cost
apart from the two bins per group. For the central group the
positions have bounded cost and only the smallest $\ell_i$
among marks other than zero needs a bin, if any. When there is
no tied centered word all these latter $\ell_i$ are bounded
away from zero for small $r$, by taking limits at bounded offsets,
so no bin is needed.

Enlarge the exclusion factors on the dyadic scale line by the
fixed comparability constant of a group. In every remaining run
each whole group is either in the fixed prefixes or beyond the
digits needed to repeat an unmarked cycle after the stop at $t$.
For an included group, its smallest recorded slack scale either
pins a fraction through the selected position or ensures room
at every position in the group. These are exactly the two
alternatives in the proof of (6). There are at most
$2(K-1)+\epsilon_b$ bin choices to specify, proving (9).

## A second rank bound

For the exact centered words of (5) we also have
$$
                         E^{(K+\epsilon_b)}=\varnothing.          \tag{10}
$$
Indeed if a singly peaked point belongs to $E^{(j)}$, we can
find a word in $E$ with $j+1$ marks at pairwise distances
exceeding any prescribed $T$. Start at that point with its
central mark. At each step take a nearby, distinct singly peaked
point in the preceding derivative, avoiding the finitely many
tied words. It copies all the original marks. Since the
approximated point is singly peaked, an additional mark goes
arbitrarily far away, by the splice proof of (5). Choose it
farther than $T$ from all previously retained positions.
This gives the assertion after $j$ steps. Take $T$ as in the
compactness argument above, on infinite words. Thus $E^{(K)}$
contains only tied words, proving (10).
