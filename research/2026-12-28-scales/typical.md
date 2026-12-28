# The critical covering exponent away from the special fiber

Let $J$ be any compact interval in $(4.082,4.52173)$. There
are constants $A_0,p_0>0$ with $p_0>1$, and functions
$U\ge1$, $0<H\le1$ outside an exceptional subset of $J\cap M$
of Hausdorff dimension strictly below 1, such that
$$
    \int_{J\cap M} (U^{p_0}+H^{-b_0})\,dx<\infty
                     \qquad\text{for some }b_0>0.
$$
For all $x$ in this part of $J\cap M$, and every interval
$[a,b]\ni x$ of length $0<w\le H(x)$,
$$
 c H(x)^{2d(x)-1} w^{1-2d(x)}
  \le N_w(\mathcal P^{\rm short}_{a,b})
  \le N_w(\mathcal A_{a,b})
  \le U(x) w^{1-2d(x)}.                                     \tag{13}
$$
Use the [cover notation](covers.md) with the further restriction
on $\mathcal P^{\rm short}$ of period at most
$A_0(1+|\log w|)$. Thus even witnesses with one maximum per
period and this period bound realize the lower order. This
removes the exponent tolerance in the
[earlier upper estimate](../2026-12-28-slices/README.md).
The exact maximum fiber has finite Hausdorff measure and finite
upper Minkowski content at dimension $2d(x)-1$ at every point
covered by (13). A positive critical measure is not asserted.

## Proof of the upper bound

Take $x=4+y$, $0\le y\le1$, center digit $i=3,4$, and use
the scaled functions $f(z)=z+i-4$, $g(z)=z$. This gives
$G=h_0-4$ when $z$ in each function is the corresponding arm.
Use the nonnegative cutoff of [the cover proof](covers.md) with
$K\ge4$ and the same kernel $\phi^-$. For $2^{-N-1}<w\le2^{-N}$
truncate the arms of every witness at first scale below
$2^{-N}/K$ (allow equality). All truncated pairs occur with
cap $u=b$ in $\lambda_{u,N}$, and their scaled output is within
$2\cdot 2^{-N}$ of $y$. Thus $w^{2d(x)-1}N_w(\mathcal A_{a,b})$
is bounded by a constant times
$$
 \sum_{i=3,4}(\phi^-_{2^N}*f_*\lambda_{u,N}*g_*\lambda_{u,N})(y)
$$
by the same counting argument and $w^{d(x)-d(u)}\asymp1$.
Take only sufficiently small $w$ that $[a,b]\subset(4,5)$.

Repeat the upper telescoping in [the cover proof](covers.md),
taking a fixed large $n_0$, $\pi(y)=4+y$, and a single empty
prefix on each arm. At $n_*=n_0$ the direct bound is a fixed
constant by bounded masses. Otherwise use truncation and
comparison to the longer fixed-length measure at $n_*-1$ as
there. The upper bounds throughout are a constant plus a sum
of dyadic cell envelopes $E_n$ with
$\|E_n\|_1\ll 2^{-\gamma' n}$ and $\|E_n\|_\infty\ll 2^n$.
These follow from [(10)](bands.md) and the
[rescaled version of (9)](../2026-12-28-absolutely/diagonal.md#extension-to-rescaled-intervals-and-safe-tails).
The envelope sum is in $L^{1+\gamma'/2}$, and it is finite
outside the limsup of the cells with $E_n>1/n^2$. This limsup
has dimension at most $1-\gamma'$ by summing the cell covers.
This gives the required $U$ even on the full ambient interval.

## Proof of the lower bound

Use the [repeated trials](../2026-12-28-absolutely/typical.md)
for compact $J$. Outside a subset of $J\cap M$ of dimension
less than 1 there is a never-failing trial. Let $h=h(x)$ be
the largest length of a cell with such a trial at $x$.
This choice is Borel by the closed survival tests and countably
many cells. The proof of (16) there shows that for some $\xi>0$
$$
                    |\{x\in J\cap M:h(x)<t\}|\ll t^\xi .
$$
Indeed the last-completion argument there bounds exactly the
event of no surviving trial launched before the specified
depth in any grid, with only bounded gaps between test depths.
Set $h=0$ when there is no success. The countable grid
endpoints may be excluded.

At every surviving point the [safe-word proof](../2026-12-28-absolutely/lower.md#4-all-small-scales-at-each-surviving-point)
gives, on each side, a lower bound by a positive uniform constant
on the normalized convolution for every width $4h2^{-N}$,
$N\ge l_0$. There is one fixed prefix pair with scales comparable
to $h$ and the remaining words have length $16N$ and pass
$++$ at the lower endpoint $u$ of the window. Their selected
pairs have total **residual** product weight $\gg2^{-N}$.
Repeating the corresponding markers yields the required unique
periodic maxima in the open window, at period
$O(1+|\log h|+N)$. As in [the lower count](covers.md#lower-bound)
a ball of radius $4h2^{-N}$ costs $O(2^{-2Nd(u)})$ in
residual weight. The resulting lower count is therefore
$$
          \gg (2^{-N})^{1-2d(x)}
             \asymp h^{2d(x)-1}(4h2^{-N})^{1-2d(x)} .
$$
Take $H=c_0 h$ for a sufficiently small fixed $c_0>0$.
For arbitrary windows down to this size choose a dyadic endpoint
window in the larger half as in (12), with rounding by a bounded
factor. Thus $A_0$ can be fixed once. The negative moment of $H$
follows from the tail estimate. This proves the claimed order
for each $x$, with quantitative control on the lower constant.
