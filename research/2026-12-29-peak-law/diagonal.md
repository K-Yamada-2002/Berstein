# From the site law to a prescribed maximum

Use the fiber measure $m_t$ from
[the conditional length argument](../2026-12-29-fiber-mass/conditional.md),
including its version at individual heights. It is concentrated on
pairs of fractional tails of sequences with $h_0=t\ge h_j$
for all $j$. Write $M_t=W(t)d'(t)$ for its mass. We use
$\pi_t=m_t/M_t$ when $M_t>0$. Denote by $a_j$ the digit at
$j\in\mathbb Z$, and keep the notation of
[the marked estimates](bands.md).

## 1. Uniform approximations as the ceiling moves

For $R=2^k$ divide $J$ into $2^{\lfloor\sigma k\rfloor}$
cells, each open on the left and closed on the right.
Take $\sigma>0$ sufficiently small, fixed throughout.
Write $b=b_k(t)$ for the upper endpoint of the cell of $t$.
For fixed $T$ of type (1) set
$$
              H_k^T(t)= C(b)(\phi_R*\rho_b^T)(t).
$$
There is $c>0$ such that
$$
       \|H_{k+1}^T-H_k^T\|_{L^1(J)}
                    \ll 2^{-c k}\quad (L\le k^3,\ E\le e^{\gamma k}).             \tag{4}
$$
First change the frequency to $2R$ with the original cells.
The cost is $O(2^{\sigma k-\eta k})$ by (2). Then change
to the finer cells. Apply (3) at frequency $2R$ on each
new cell $I'$ with $I$ its parent and $a,b$ the new and
old ceilings. As $2d(b)\ge11/10$, the sum of the errors
over $O(1/w)$ cells is a negative power of $R$.

We explain the cost for the factors $C$. The unmarked
masses of $\rho_b$ on their own cells sum to $O(1)$ by
[the single-ceiling theorem](../2026-12-28-ceiling/README.md)
or (16) of the order calculation. Smoothing at $R$ or
$2R$ increases this bound by at most
$O(2^{\sigma k} R^{-11/20})$ by the one-arm estimate.
The same bounds suffice for every mark. Hölder continuity
of $C$ completes (4).

For any fixed $T$ of type (1) we have, outside one set
of heights of dimension strictly less than 1,
$$
                     \lim_{k\to\infty}H_k^T(t)=m_t(T).          \tag{5}
$$
The set can be taken common to all fixed finite tests.
Here and below we include partition endpoints in exceptional
sets. To see this, first take a single cylinder pair $B$
of arbitrary but fixed word lengths and allow the central
digit to be 3. Other central digits contribute zero on
$J$ in the limit and for $t$ in the interior eventually
give no contribution after smoothing. Let $N=2^k$.
Then with the rectangle function
[(1) from the length argument](../2026-12-29-fiber-mass/conditional.md)
we have
$$
             \|f_{N,B}-H_k^{1_B}\|_{L^1(J)}\ll 2^{-c'k}        \tag{6}
$$
for a fixed $c'>0$. Indeed Section 2 there compares the
first function to the piecewise density on each cell
of $D(b)^2(3+x+y)_*(1_B\eta_b\otimes\eta_b)$, with a
power error after summation when $\sigma$ is small.
On the cell, the difference between that measure and
$C(b)\zeta_b^{1_B}$ costs $O(w)$ times the same unmarked
mass since $(b/(3+x+y))^{2d(b)}=1+O(w)$. The sum of
the unmarked masses is bounded as in (4) by
[the short-interval comparison](../2026-12-29-denominators/variation.md#1-two-convolution-masses-on-a-short-interval).
Use (3), then (2), at the same costs as for (4).

In (6) each function has a fixed positive Hölder exponent
on each cell and constant at most $O(2^{C_1 k})$ for some
fixed $C_1$. For $H$ use the kernel derivative bound
$O(2^{2k})$. For $f$ use the moving endpoints as in
[the pointwise proof](../2026-12-29-fiber-mass/conditional.md#3-a-pointwise-version-for-fine-partitions).
On intervals of size comparable to $2^{-C_2 k}$ inside
the cells, for fixed sufficiently large $C_2$, an error
exceeding $2^{-c'k/2}$ somewhere forces at least half
that error throughout. The integral bound therefore covers
that error set with $O(2^{(C_2-c'/2)k})$ such intervals,
and the limsup has dimension less than 1. These exponents
are uniform over cylinder pairs. On the remaining heights
$f_{N,B}$ tends to $m_t(B)$ by the construction of the latter,
since $B$ can be refined into a fixed finite union of stop
rectangles, apart from rational boundary points of mass zero.
Take the union over countably many pairs and use finite
linear combinations to get (5). The identification in
(5) is at the specified heights, without selecting a new
Lebesgue-almost-everywhere version for each test.

## 2. Digit statistics away from zero

For each positive integer $m$ choose any family $\mathcal T_m$
of pairs $(S,T)$ with $0\le S,T\le1$. Let $S$ use sites
$|j|\le m/3$, and $T$ use only the two segments
$$
     -m^2\le j\le-m,\qquad m\le j\le m^2 .
$$
Suppose $\#\mathcal T_m\le e^{\epsilon m}$ and that
$S,ST$ both admit (1) with $E\le e^{\epsilon m}$, for
$\epsilon>0$ sufficiently small. Denote by $\Omega_t$
the product of the negative and positive half-line
marginals of $\omega_t$, leaving out site zero. Then
outside a set of heights of dimension below 1 in the
interior of $J$, at heights of positive mass,
$$
       \sup_{(S,T)\in\mathcal T_m}
            |\pi_t(ST)-\pi_t(S)\Omega_t(T)|\ll_t e^{-\tau m}    \tag{7}
$$
for a fixed $\tau>0$. The choice of test families is
made **before** excluding heights. The exceptional set
can depend on the chosen families but its dimension bound
is independent of them.

Fix a sufficiently small $\delta>0$ and
$k_0=\lfloor\delta m\rfloor$. For each $k$ compare
$H_{k+1}^U,H_k^U$ for every $m$ with $k_0\le k$ and
$U=S,ST$ for $(S,T)\in\mathcal T_m$, and also for $U=1$.
For large $k$
their lengths are bounded by $((k+1)/\delta)^2\le k^3$.
Take $\epsilon<\gamma\delta/2$ to satisfy the other length
condition in (4). The number of comparisons is at most
$O_\delta((k+1)e^{\epsilon(k+1)/\delta})$. Choose
$\epsilon$ so small that the maximum absolute error in
(4) still has integral $O(2^{-c k/2})$. This maximum
has a uniform piecewise Lipschitz constant $O(2^{2k})$
on the finer partition, regardless of the number of
tests. By the same mesh argument as for (6), decreasing
the exponent, we can telescope pointwise using (5), with
error $O_t(2^{-c k_0/4})$ uniformly over $\mathcal T_m$.

In $H_{k_0}^{ST}$ and $H_{k_0}^S$ truncate the height at $\lfloor m/3\rfloor$
digits on each side. The pointwise error is
$O(2^{2k_0-m/3})$. By
[exponential absolute regularity](../2026-12-28-periods/mixing.md)
the law of the three blocks, consisting of the negative
segment, central truncated block and positive segment,
differs from the product law by $O(e^{-c_3 m})$ in total
variation. Apply the estimate first to the negative segment
and everything after the gap, then to the other two blocks.
This costs $O(2^{k_0} e^{-c_3 m})$ after smoothing.
Thus for sufficiently small $\delta$,
$$
        H_{k_0}^{ST}(t)
              =H_{k_0}^S(t)\Omega_b(T)+O(e^{-c_4 m}),
                   \qquad b=b_{k_0}(t).
$$
By [continuity of the marginals](../2026-12-28-periods/limits.md#2-dependence-on-the-dimension-parameter),
$\Omega_b(T)$ differs from $\Omega_t(T)$ by
$O((m^2+k_0)2^{-11\sigma k_0/20})$ using
$d(b)-d(t)\ll|b-t|^{11/20}$. As $H_{k_0}^S(t)\le H_{k_0}^1(t)$ and the latter is
bounded for these $t$, dividing by $M_t>0$ proves (7).

## 3. Simultaneous consequences

There are constants $\theta,\tau'>0$ such that on this
same range of heights, enlarging the exceptional set by
a set of dimension less than 1, the following holds.
For **every** subset of at most
$\theta m/\log(e m)$ sites of the two segments in
Section 2, the marginal of $\pi_t$ is within
$O_t(e^{-\tau'm})$ of the marginal of $\Omega_t$ in
total variation. Indeed take $S=1$ and all the specified coordinate
indicators. Their number is at most
$\sum_{j\le\theta m/\log(e m)}(8m^2)^j\le e^{\epsilon m}$
for small $\theta$. Summing over digit values for any
given subset costs only $4^{\theta m/\log(e m)}$.

For two windows of length at most $\theta m$ at arbitrary
locations in the two segments the same conclusion holds,
taking $\theta$ smaller. Now there are at most
$O(m^6)4^{2\theta m}$ indicators, and $\theta$ can be
chosen with $2\theta\log4<\min(\epsilon,\tau/2)$.
In particular even the joint distribution of windows at
opposite positions converges to the independent one,
although the full arms satisfy an exact sum constraint.
