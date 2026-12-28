# A power bound for the number of gaps

Use a compact interval $J\subset I$ as in [the statements](README.md),
and the relative set $S$ of points of variation of $d$.
For positive constants $\kappa,\eta$ independent of $r$,
define the defect set by
$$
       D_r=\{t\in J\cap M: |[t-r,t+r]\setminus S|>r^{1+\kappa}\}.
                                                            \tag{1}
$$
It meets $O(r^{-1+\eta})$ grid cells of step $r$ as $r\downarrow0$.
The issue here is **uniformity at a single scale**. A Hausdorff
dimension bound for the limsup in the density theorem would not
give this estimate.

## Proof

Use the constructions of [the stopping argument](tree.md),
with any one fixed small tolerance. Recall the following facts.

* At depth $n=m(k_0+N)-6$ the grid step is $R=2^{-n}$.
  Apart from a set covered by $O(2^{.97n})$ cells, each point
  of $J\cap M$ has at least $\alpha n$ flagged ancestors in
  one of the three grids, with $\alpha=1/(60m)>0$.
  This follows from the count at **that** $N$. A cell of the
  exceptional cover can be converted to an ordinary grid using
  boundedly many cells. A possible all-4 height costs just one
  further point.
* A flagged cell $P$ has a law on $S$ with the uniform smoothing
  bound after normalizing $P$ to unit length. In the dyadic test
  starting there, if a path has not yet failed at relative
  depth $l>N_0$ (where $N_0$ denotes the initial test level in
  [compact.md](compact.md)), the level-$l$ average of its density
  at the address is at least $1/3$. This follows already from
  the initial lower bound and the $m=0$ partition in $E_n$
  of that proof. It holds for finite surviving paths.
* With $T_Q$ the total duration of completed attempts on the
  path to a completion cell $Q$, summing (1) of [tree.md](tree.md)
  over all completion numbers gives
  $$
                  \sum_Q |Q|2^{(1-s_0)T_Q}\le\theta/(1-\theta)
  $$
  per unit root. These counts are for addresses and include both
  descriptions of a boundary if needed.

Take the path to a depth-$n$ cell containing such a point in
a grid with the required flags. Launch on the first flag and
restart after each failure, just as before. All flags at depths
less than $n$ are counted in the completed attempts and the
elapsed part of a possible current attempt. There are two cases.

1. At least $\alpha n/2$ levels belong to completed attempts.
   The completion estimate bounds the combined length of the
   corresponding completion cells of depths at most $n$ by
   $C2^{-(1-s_0)\alpha n/2}$. Their descendants therefore cost
   $O(2^{n(1-(1-s_0)\alpha/2)})$ depth-$n$ cells.
2. An attempt is still active at relative depth $l\ge\alpha n/2$.
   It started at a cell $P$ of depth $n-l$. Normalize $P$ to
   the unit interval. Let $p$ be the probability density there,
   extended by zero, and write $\widetilde S$ for the image of
   $S$ in these coordinates. For each surviving address cell
   $A$ of length $h=2^{-l}$, $\int_A p\ge h/3$.
   Write $3A$ for the concentric triple. By [the translation bound](renewal.md) the sum
   over *all* level-$l$ cells satisfies
   $$
      \begin{aligned}
      \sum_A\left(\int_A p\right)|3A\setminus\widetilde S|
       &\le\int_{-2h}^{2h}\int p(x)
                      {\bf1}_{\{x+u\notin\widetilde S\}}\,dx\,du\\
       &\le\int_{-2h}^{2h}\|p(\cdot+u)-p\|_1\,du
          \ll h^{1+\gamma}.
      \end{aligned}
   $$
   Here $p=0$ almost everywhere off $\widetilde S$. In particular
   the estimate includes cells adjacent to the edges of $P$.
   If an original cell meets $D_R$, its triple misses at least
   $h R^\kappa$ in normalized length. Thus within $P$ at most
   $C h^{-1+\gamma}2^{\kappa n}$ cells can both survive and
   contribute. There are at most $C 2^{n-l}$ choices of $P$
   in a bounded region. Summing the resulting geometric series
   over $l\ge\alpha n/2$ gives
   $$
                    O(2^{n(1+\kappa-\alpha\gamma/2)}).
   $$

Take $\kappa=\alpha\gamma/4$ and
$\eta=\min(.03,(1-s_0)\alpha/2,\alpha\gamma/4)>0$.
Together the counts prove (1) on the designated grid scales.
For an arbitrary $r$ round up to the next designated $R$,
so $r\le R\le2^m r$. A contributing triple then misses at least
$2^{-m(1+\kappa)} h R^\kappa$ in the second case. The same
count works with a constant factor, and one level-$n$ cell
meets boundedly many cells of size $r$. This proves (1).
The proof is unchanged for any fixed positive multiple of the
threshold $r^{1+\kappa}$.

## Consequences

Let $S\subset E\subset M$ on $I$, with $E$ relatively closed.
In particular we may take $E=S,L,M$. Count complementary intervals
in $J$ using relative endpoints. At most two touch the boundary
of $J$. The left endpoints of the others of length at least $r$
are $r$-separated points of $M$ at which at least $r$ is missing
from $S$ in the radius-$r$ window. Therefore
$$
 \#\{U: |U|\ge r\}=O(r^{-1+\eta}),\qquad
      \sum_U |U|^{1-\eta'}<\infty\quad (0<\eta'<\eta).
$$
The second assertion follows by geometric summation. The first
also gives directly
$$
    \sum_{|U|\le r}|U|=O(r^\eta),\qquad
    |\{x\in J\setminus E:\operatorname{dist}(x,E)\le r\}|
                      =O(r^\eta).
$$
For the latter, each longer gap costs at most $2r$. Thus the
indicators on $J$ have an $L^1$ translation modulus $O(r^\eta)$
by summing $2\min(r,|U|)$ over gaps and accounting for the
two endpoints. These estimates control the total lengths of
the short gaps, even if the topological boundary has positive
measure.

Also the subset of $J\cap M$ on which the density defect in (1)
exceeds the threshold at **all** sufficiently small scales has
packing dimension at most $1-\eta$, by countably many uniform
starting scales and the box counts. The corresponding infinitely
often statement is a Hausdorff bound using the limsup cover
and rounding, with a fixed threshold factor allowed.

Neither exponent is given a useful numerical value here. For
example the power count has no new explicit upper bound on
the length of the largest gap. Excluding even one gap in $J$
requires an additional argument.

## A finite approximation in measure

Here is a consequence using only rational endpoints. On an
interval $J$ strictly inside $I$ with rational ends, consider the
full graph on words of length $2n$ on 1 through 4 with the
usual overlap. For each edge let $l_e$ be the minimum possible
central height when the two exterior fractions beyond the window
are independent and range in $[1/5,5/6]$. Thus the $l_e$ are
rational. Set $u_e=l_e+2^{2-n}$. Every actual height at that
edge lies in $[l_e,u_e]$ by the continuant bound.

For $t\in J$ keep the edges with $l_e\le t$. Define $A_n$
to consist of those $t$ with some retained edge $e$ satisfying
$t\le u_e$ on a bilateral path of retained edges. This only
requires reachability from and to cycles, separately, and gives
a finite union of closed intervals. Centered representations
show $J\cap M\subset A_n$. Conversely such a path has maximum
in the sense of supremum between $t-2^{2-n}$ and $t+2^{2-n}$.
So $A_n$ is within $2^{2-n}$ of $M$. The preceding tube estimate,
and the zero measure of $M\setminus S$ on $J$, give
$$
     |A_n\setminus S|=O(2^{-\eta n}),\qquad
     |A_n|\longrightarrow |J\cap S|=|J\cap L|=|J\cap M|.
$$
The same estimate holds for the difference between the length
of $A_n$ and that of the spectrum in any smaller subinterval,
when $A_n$ is restricted to it. This describes a finite
approximation in measure with exponential rate. The constants
are not made effective here, and no large graph computation
was used. The test does not decide membership for a point
in the finite approximant.
