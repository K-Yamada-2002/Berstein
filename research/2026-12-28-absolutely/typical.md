# One-sided increment estimates on the spectra

Take $I=(4.082,4.52173)$, a compact interval $J\subset I$,
and fix $0<r_0\le1$ so $J+[-r_0,r_0]\subset(4,5)$. Write
$$
 \mathcal L(x)=\inf_{0<r\le r_0}
 \frac{\min\{d(x+r)-d(x),\,d(x)-d(x-r)\}}{r}.
$$
This is Borel by continuity, using rational radii. There are
$\sigma<1$ and $q>0$ such that
$$
 \dim_H\{x\in J\cap M:\mathcal L(x)=0\}\le\sigma,\qquad
                   \int_{J\cap M}\mathcal L(x)^{-q}\,dx<\infty .
                                                               \tag{16}
$$
We give the quantitative covering argument, including the
passage from frequent two-sided interpolations to the integral.

## 1. Preparing a marker with arbitrary four-digit exteriors

Use the [cut estimates](../2026-12-28-slices/checks.md#exact-comparisons)
and [successful blocks](../2026-12-28-slices/marked.md#successful-blocks).
To specify their exact role, take a bilateral representation of
a Markov value $t$ with $H=h_0=t$, which exists by shift and
compactness. Work separately below $4.49$ (ternary, except for
the single constant-4 value) and at or above $4.49$ (four digits).
At $r=B^{-k}$, $B=2^m$ fixed and large, stop both outward arms
at their first scales $\ell\le r$ and group by these prefixes
and the center digit. A success means that in each arm the path
in its group's continuation tree admits a cut before its next
stop at $r/B$, in the sense of the cited finite tests.
There are at most $C B^{.88}$ next prefix pairs from failing
paths in one group and $C B^{1.44}$ from all paths, with $C$
independent of $m$. The respective one-arm exponents there
are $.16$ for paths without cuts and $.72$ for all paths.

At a success replace both continuations at their cuts by the
indicated bridges and long pads of 2s. The following details
ensure the exterior and unique-center requirements of
[lower.md](lower.md), including possible ties at the original
maximum.

* The interpolated fraction after each cut stays at least
  $\tau>0$ from its two witness continuations, between them.
  Each position in a bridge stays strictly below the applicable
  threshold $4.082$ or $4.49$ by a uniform margin. These two
  assertions hold also with **four-digit** exteriors in the
  ternary case, after increasing the two pads by a fixed amount.
  Indeed after either long pad compare with a ternary extension
  by all 2s. The change in either cut value or any bridge-site
  height is bounded by $C2^{-p}$ for pad length $p$, since the
  paths to either exterior from the non-pad parts cross a whole
  pad. Use the strict finite margins and reduce $\tau$ if needed.
  Pad sites themselves have height $<4$.
* The interpolated center lies in $[t-2r,t+2r]$ since both
  stopped prefixes are preserved. At an original right site
  $j>0$ retained up to the cut, write the retained right prefix
  as $A_j D_j$, $|A_j|=j$. Use the witness on that side giving
  the larger outward term. The fall is at least
  $\tau\ell_{D_j}/4\ge\tau r/(4B\ell_{A_j})$ since the prefix
  is before the next stop. Its old height is $\le t+2r$ and the
  change in the opposite arm costs at most $r$ because the left
  stop is common. Hence this site's height is at most
  $t+3r-\tau r/(4B\ell_{A_j})$. Likewise on the left. Thus all
  retained sites with $|j|>j_0$ are below $t-4r$ for some
  fixed $j_0$. So are the bridges and pads for small $r$.
* On the remaining fixed number of sites near zero, write the
  heights as functions of the two exterior tails after the pads.
  Absolute derivatives in each tail are between $c r$ and $C r$,
  by the stop bounds and a bounded change of prefix lengths.
  For $j<k$ the left arm at $k$ is obtained from that at $j$
  by extra digits of derivative at most $25/36$ in absolute value
  on $[1/5,5/6]$. Thus for fixed right tail the difference of
  the heights has derivative of absolute value $\ge c' r$ in
  the left tail there. Take the right tail all 2s and a fixed
  list of distinct binary left tails, longer than the number of
  pairs of sites. For a fixed small $\xi>0$, each pair is within
  $\xi r$ at at most one list element by its minimum separation.
  At a remaining choice there is a unique maximum with gap
  $\ge c''r$ to every other old site. The winning value is
  between $t-2r$ and $t+3r$.
* Freeze sufficiently many of these binary digits on both
  sides, a fixed number, so the near-center heights vary from
  their chosen values by less than $\min(c''/4,1/4)r$ for
  arbitrary further four-digit exteriors. Added digits have
  height $<4$. Recenter at the winning site. The other sites
  in the word are all below the minimum possible winning height
  by a fixed positive multiple of $r$. Its two new arm scales
  remain comparable with $r$.

Use the three nested grids given by ordinary dyadic cells and
their translations by $1/3,2/3$, at nonnegative depths. Some
cell of length $64r$ contains $[t-4r,t+4r]$ in its interior
because the three boundary sets have mutual distance $64r/3$
at that level. Flag any such cell for which this construction
exists, fixing one marker for the cell. The winning height
is separated from the edges of that cell by at least $r/2$.
Thus the assumptions of [lower.md](lower.md) hold with common
constants. Take the starting level $k_0$ sufficiently large for
all estimates, including the size restriction from (14).


## 2. Frequency of flags

Use the [counting argument for slices](../2026-12-28-slices/tree.md#many-scales-or-few-prefix-pairs).
Over $N$ steps from $k_0$, the number of final pairs from paths
with $\le N/10$ successes is at most
$$
             C_1(2C)^N B^{(.88+.56/10)N}\le C_1 B^{.97 N}
$$
by first choosing $m$ sufficiently large. Here $C_1$ accounts
for the fixed initial groups. Each pair covers an interval of
heights of length $\le 2B^{-k_0-N}$. At depth $n=m(k_0+N)-6$,
except for $O(2^{.97n})$ cells of length $2^{-n}$ and the
single exceptional height, each point of $J\cap M$ therefore
has at least $\alpha n$ flagged ancestors in some one of the
three grids, with $\alpha=1/(60m)$ for all large $N$.
A covering interval can be replaced by boundedly many cells.
Remove the countable grid endpoints from the accounting.

## 3. Repeated trials

On each grid start from a unit root. At the first flag on a path,
apply the rejection rule of [lower.md](lower.md#3-a-dyadic-rejection-rule).
If it fails, start waiting again in the rejected subcell, including
a flag there. A never-failing trial in $P$ gives, by (11),
$$
                            \mathcal L(x)\ge c_7 |P|^2         \tag{17}
$$
at its point. In fact for radii up to $c'' |P|$ the bound
is $c'|P|^{2d(a)-1}$, and for larger radii use monotonicity
at $c'' |P|$ and $r_0\le1$, $d(a)\le1$.

Let $Q$ range over all cells at completion of the $j$-th failure,
and $T_Q$ be the total number of levels spent in these $j$ trials,
excluding the waits. First flagged cells during waits have disjoint
interiors. By (15) and induction, in each root
$$
                   \sum_Q |Q|\,2^{(1-s_*) T_Q}\le\theta^j.
                                                               \tag{18}
$$
We only need finitely many roots. In particular the sum in
(18) over every completion number is finite.

Suppose a point has no never-failing trial in any grid.
Apart from the limsup of the exceptional covers of Section 2,
there are infinitely many $n$ on a single grid with $\ge\alpha n$
flags before depth $n$. Include all trials begun before depth $n$
through their completions. Every flag at a depth $<n$ is charged
to a trial. At the last such completion $Q$ of depth $l$,
$T_Q\ge\alpha n$ if $l\le n$, and $T_Q\ge\alpha n+l-n$
if $l>n$. Thus $T_Q\ge\alpha l$. These give infinitely many
distinct completions. Summing (18) bounds the sum of the
$1-\alpha(1-s_*)$ powers of their lengths over all cells
satisfying this last condition. This proves the dimension
claim in (16) with $\sigma=\max(.97,1-\alpha(1-s_*))$.

For the integral we can work at **one** depth $n=m(k_0+N)-6$.
If $\mathcal L(x)<c_7 2^{-2n}$ then no trial launched before
depth $n$ in any grid survives forever, by (17).
If the point has $\alpha n$ flags before that depth on a grid,
the last of those trials completes at a cell with
$T_Q\ge\alpha n$, possibly at a depth much larger than $n$.
Their combined length is at most $C2^{-\alpha(1-s_*)n}$
by (18). Add the exceptional covers of length $O(2^{-.03n})$.
It follows by monotonicity between these depths (spaced by $m$)
that
$$
 |\{x\in J\cap M:\mathcal L(x)<z\}|
             \ll z^{(1-\sigma)/2}\qquad(0<z<1).
$$
Geometric summation proves (16) for every $0<q<(1-\sigma)/2$.
