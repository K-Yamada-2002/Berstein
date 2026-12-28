# From a positive fraction of heights to a dimension bound

Keep the thresholds, loops and stopping conventions in
[marked.md](marked.md), including the compact part of $(a,b)$
under study. All estimates are uniform on this part. Take
$\zeta=\epsilon/4$ in [the compact set lemma](compact.md).
At a successful interpolation, after rescaling to a suitable
interval, its conclusion produces a compact set $K\subset S$,
since every image height lies in $S$. At each $t'\in K$ the
strict fiber has dimension at least
$$
  2D-1-\zeta>2d(t')-1-\epsilon
$$
by $d(b)-d(v)<\epsilon/8$ and $D=d(v)-\epsilon/8$.
The tail-to-arm change at the fixed peak preserves dimension.
The compact set uses the *same* marker throughout and has a
positive common gap to other heights.

## Many scales or few prefix pairs

Choose $B=2^m$ sufficiently large. Apply the counts in
[the successful block argument](marked.md#successful-blocks)
from $r_k=B^{-k}$ to $r_{k+1}$, for $k\ge k_0$ large enough
to apply all the estimates. At each step the continuation trees
are taken from the full specified group at the current stopping
prefixes. During counting we may further restrict paths without
redefining success. In $N$ steps the number of final pairs of
prefixes reached by paths with at most $N/10$ successful steps is
at most
$$
 C_1 (2C_2)^N B^{(.88+.56/10)N}\le C_1 B^{.97 N}.
$$
Here $C_1$ accounts for the finite initial groups, $C_2$ is
independent of $m$, and the factor $2^N$ counts patterns.
First choose $m$ and only then $k_0$. Each final pair covers
heights in an interval of length $2r_{k_0+N}$.
The limsup over $N$ of these sets has dimension at most $.97$.
In particular, apart from this exceptional set, every centered
representation succeeds more than $N/10$ times for all large $N$.

## Three dyadic grids

Use the ordinary dyadic grid and its translates by $1/3,2/3$,
nested separately at nonnegative depths. At depth $n_k=mk-6$
their cell lengths are $64r_k$ and distinct-grid boundaries are
separated by at least $64r_k/3$. So a closed interval of radius
$4r_k$ about any successful height lies inside the interior of
a cell of one grid. Flag a cell if such an interpolation exists
with the whole interval inside it. Fix **one** such law per
flagged cell. The flag records the existence of the law, not
that each point in that cell is a successful representation.
Its output lies inside the cell. After affine normalization to
$[0,1]$ the compact set lemma applies with common constants,
since the output derivatives have the required bounds after
division by $64r_k$. This gives only countably many compact sets.
Take their union, using all grids, all finitely many threshold
choices, and the two alphabet cases.

Every point under study outside the preceding limsup has a grid
with a positive upper frequency of flags along its chain of cells.
More explicitly, at depth $n=n_{k_0+N}$ in at least one grid,
there are at least $\alpha n$ flagged ancestors of depths $<n$,
with $\alpha=1/(60m)$, for all sufficiently large $N$. The
grid may depend on $N$. Dyadic endpoints in the three grids
form a countable exception.

## Charging the whole duration

Work within one unit root in one grid. Wait until the first
flagged cell along a path. In such a cell $P$, start the dyadic
rejection rule from [compact.md](compact.md). On a path avoiding
all the compact sets, this attempt ends in a rejected subcell $U$
at a finite relative depth $l$, with $|U|/|P|=2^{-l}$. Ignore
every flag during the attempt and restart the waiting rule at
$U$, including a possible flag on $U$ itself. Waiting uses
disjoint first flagged cells with total length at most the
length available. Rejection uses
$$
       \sum_{U}\frac{|U|}{|P|}\,2^{(1-s_0)l}
                =\sum_U (|U|/|P|)^{s_0}\le\theta<1 .
$$
All intervals in this calculation are cells in the same grid.
If $Q$ ranges over possible cells at completion of the $j$th
rejection, and $T_Q$ is the total of the $j$ attempt lengths
excluding the waits, induction gives
$$
             \sum_Q |Q|\, 2^{(1-s_0)T_Q}\le\theta^j.        \tag{1}
$$
It is immaterial how many cells wait forever.

Suppose the path avoids the compact sets and has at least
$\alpha n$ flags before depth $n$ for infinitely many $n$.
Each flag is charged to one depth in an attempt, including the
launch depth and excluding the completion depth. At the end of
the last attempt counting these flags we have a cell $Q$ at
depth $q$ with $T_Q\ge\alpha q$. Indeed if the attempt ends
before depth $n$, this follows from $T_Q\ge\alpha n$. If it ends
after depth $n$, all the intervening extra depths also count as
attempt time. Infinitely many distinct completions occur, since
every attempt must terminate on the avoiding path. Sum (1) over
$j$ to get a finite sum of $|Q|^{1-\alpha(1-s_0)}$ over the
specified completions. Their limsup therefore has dimension at
most $1-\alpha(1-s_0)<1$.

This proves assertion 3 and the lower bound of assertion 2.
In particular long waits for failure cause no loss of the strict
inequality. Keeping only a fixed positive fraction of successful
heights in each flagged cell, with no control on the durations,
would not justify (1).

## Density at every fine scale

For any one normalized compact set $K$ just constructed,
extend its indicator by zero off $[0,1]$. Subtract the indicators
of the gaps from the indicator of the hull. The sum of gap
lengths to power $s_0$ gives
$$
 \|{\bf1}_K(\cdot+u)-{\bf1}_K\|_1
         \le2|u|+2\sum_U\min(|u|,|U|)\ll |u|^{1-s_0}
$$
for small $u$. Write $\Delta=1-s_0>0$, and take $0<\kappa<\Delta$.
On a grid of step $h=2^{-n}$ consider cells $P$ meeting $K$ with
$|3P\setminus K|>h^{1+\kappa}$, where $3P$ is the concentric triple.
For cells with $|P\cap K|\ge h/2$, integration of the translation
bound gives
$$
 \sum_P |P\cap K|\,|3P\setminus K|
 \le\int_{-2h}^{2h}\int {\bf1}_K(x)(1-{\bf1}_K(x+u))\,dx\,du
 \ll h^{1+\Delta}.
$$
There are $O(h^{-1+\Delta-\kappa})$ such cells. For a cell
meeting $K$ in measure less than $h/2$, if it meets a gap longer
than $h$, it contains or touches an endpoint or is within one
cell of it. This costs $O(1+h^{-s_0})$ cells, including the two
ends of the hull. The remaining cells of this type have at least
$h/2$ of gaps of length at most $h$ per cell, costing
$O(h^{-1}\sum_{|U|\le h}|U|)=O(h^{-s_0})$ cells.

Taking the limsup proves that outside a set of Hausdorff
dimension at most $1-\Delta+\kappa$, every small dyadic scale
has $|3P\setminus K|\le h^{1+\kappa}$ at the point. Round any
radius up to the next dyadic size. This proves assertion 1
for $K$, with constants allowed to change upon undoing the
normalization. Take countable unions, using the common $s_0$
from the finite choices and, for example, $\kappa=\Delta/2$.
Combining with (1) and the initial $.97$ bound gives the stated
exceptional Hausdorff dimension strictly below 1.
