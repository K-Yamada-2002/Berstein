# From the smoothed lower bound to distinct heights

Use [the setup](codes.md) and [the resolution estimate](fine.md).
The parameter $T$ is real and large. For any $\epsilon>0$, take
$\kappa_0>0$ sufficiently small, in particular
$\kappa_0<\min(\sigma_0,2s-1)$. Outside a subset of Hausdorff
dimension strictly below 1 in
$$
                        k+F_A(K)+F_B(K)
$$
we have the following at **each** $t$ and for **all** sufficiently
large $T$. For each $T^{-1-\kappa_0}\le w\le 1/T$, on **each**
of the two intervals
$$
                    t\pm[w,2w]
$$
there are at least
$$
                         w T^{2s-\epsilon}                     \tag{15}
$$
distinct periodic heights $m$ from (4). We can require
$D\asymp T$, $N\le T$, and the exact coprimality in (2).
When the unmarked seams are also safe we have at least the
same number of distinct reduced rational companions $r$ in
that interval, with $|m-r|\asymp T^{-2}$. We can even choose
pairs with both columns separately distinct. The exponent
dependence for this result is only on the block system and
the prescribed loss, for fixed bounds on the alphabet.
Constants and starting scales may depend on the arms.
One can take $\epsilon$ arbitrarily small without decreasing
$\kappa_0$ once the system has been fixed.

## The exceptional set

Write $P_j$ for averages on half-open dyadic cells of size
$2^{-j}$. By [positivity on the image](../2026-12-29-zooms/copies.md#the-whole-image),
at all points of the image outside a set of Hausdorff dimension
strictly below 1, $\liminf P_j p_0(t)>0$. Indeed the compact-slice
proof there uses the measure with (3) and only the derivative
bounds of the maps. When necessary first subtract a constant
and divide the projection by a common positive factor. One may
use the standard grid in the actual coordinates by starting
in dyadic intervals at a fixed comparable scale, since the
proof on each such interval only uses its subdivisions. Here
is also a direct justification of uniformity of the dimension
bound over the fixed initial arms. Cut both arms in blocks at
comparable small projected sizes. In each of finitely many
resulting product pieces translate the sum and divide by this
size. The two derivative bounds and the second-derivative bound
are uniform, by the continuant formula. The conclusion for
adjacent standard dyadic cells of these normalized projections,
proved just below, implies the same for the original dyadic
averages: each small original grid cell about the point contains
a whole normalized grid cell of comparable size at bounded
grid distance. Multiply the conditional probability by its
fixed positive original mass.

For each fixed integer $b$, the neighboring cells satisfy
$$
    \|P_j p_0(\cdot+b2^{-j})-P_j p_0\|_1\ll_b 2^{-\gamma j}
$$
by the translation modulus of $p_0$. The difference is constant
on each level-$j$ cell. The set where it exceeds $2^{-\gamma j/2}$
in absolute value is covered by $O_b(2^{j(1-\gamma/2)})$
such cells. Thus outside another set of dimension $<1$ we
can take any fixed bounded number of neighboring cells in the
positivity statement.

Apply (12) with the size parameter $X=2^n$. Let
$\Delta_n=(c p_0-\phi_l*\rho_X^m)_+$. For levels
$j\le(1+\kappa_0)n+O(1)$, the points where $P_j\Delta_n$
exceeds $X^{-\xi/2}$ are covered by
$O(2^j X^{-\xi/2})$ cells. Include boundedly many neighbors.
For any dimension exponent $d'<1$ with
$(1+\kappa_0)(1-d')<\xi/2$, the resulting $d'$-costs are
summable over $j,n$. We only need $j\ge n-O(1)$.
Consequently, off a set of dimension $<1$, all the corresponding
dyadic averages of $\phi_l*\rho_X^m$ are bounded below by a
positive constant depending on the point for all large $n$.
Countable unions allow arbitrary fixed additive constants in
the levels and any fixed number of neighbors.

## Removing the convolution

Use the largest such $X=2^n$ with $C X\le T$, where $C$ bounds
$N/X$ in the construction. Then $X\asymp T$. For each $w$ take
a grid size between $w/32$ and $w/16$ and a full cell in the
middle half of the required interval. These cells are within
a bounded number of positions of the cell containing $t$
at the same level. The smoothing radius $l=X^{-1-\sigma_0}$
is $o(w)$ uniformly. All contributing atoms, and also their
companions by (1), are inside the required interval.
Consequently their total mass is $\gg_t w$.

Each atom before identifying equal words has mass
$O(T^{-2s})$ by [the prefix weights](local.md#the-weighted-pairs),
and the factorization multiplicity is bounded. For each
of the two heights the word multiplicity is $O_\epsilon(T^{\epsilon/2})$
by (2). Greedily retain a pair and discard all pairs sharing
either of its values, then repeat. This proves (15) with
the stated loss. Neither a finite multiplicity assumption on
unrestricted spectral fibers nor a conjecture on prime
continuants is used.

## A consequence for approximation exponents

Define the size of a periodic word to be the trace of the
product over its primitive period. At each of the above
nonexceptional points, there are infinitely many distinct
periodic maxima satisfying
$$
            0<|m-t|\le N^{-1-\kappa}
$$
on **each** side, for every $0<\kappa<\kappa_0$. This follows
by taking $w=T^{-1-\kappa_0}$ in (15). In the two-seam case
the same is true for reduced rational heights with $D$ in
place of $N$. Thus the conclusion cannot hold for all $t$
in that case: a fixed rational $t$ allows no different reduced
rational within $D^{-1-\kappa}$ once $D$ is large.

The upper bound for almost every target, in terms of the
dimension at the target, is given in
[the spectral application](spectrum.md). The sharp typical
approximation exponent falls outside our estimates.
