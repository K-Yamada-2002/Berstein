# Covering counts and the dimension of the measure

Work outside the single exceptional set of dimension less
than 1 from [(8)](local.md) and [terminal tests](visits.md).
Suppose $d'(t)>0$, so $M_t=W(t)d'(t)>0$. Normalize
$m_t$ by dividing by $M_t$ and denote the probability by
$\pi_t$. Write $\lambda=2d(t)-1$. For each dyadic
$r=2^{-k}$ use the partition by products of full
continued-fraction cylinders stopped at scale $r$.

## 1. Counts without exponent loss

If $E$ is any subset of $F_t$ with positive $\pi_t$ measure,
then the number of rectangles meeting $E$ is comparable to
$r^{-\lambda}$, with constants allowed to depend on $E,t$.
Indeed the upper bound holds already for $F_t$. For the
number $n$ of such rectangles the moment bound gives
$$
 \pi_t(E)
     \le n^{1-1/p}\left(\sum_{B\in\mathcal B_k}\pi_t(B)^p\right)^{1/p}
     \ll_t (n r^\lambda)^{1-1/p} .
$$
Thus the same estimates apply for covers by balls of radius
$r$, since each rectangle fits in one ball and each ball
meets boundedly many rectangles, by the side lengths and
disjoint cylinder interiors on each axis. Monotonicity gives
the bounds at all intermediate radii. Both coordinate
projections are isometries on the sum line for the maximum
metric, so they satisfy the same conclusion. In particular
the lengths of the $r$ neighborhoods of the projections
are comparable to $r^{1-\lambda}$, by maximal separated
sets. We do not claim a limit after this normalization.

## 2. Dimensions

For any $1<q\le p$, interpolation with total mass one gives
the same upper moment bound with $q$ replacing $p$.
The number of occupied rectangles gives the lower bound.
For $0<q<1$ the inequality from the count reverses and
gives the upper bound. The lower bound follows by log
convexity of the sums of powers at $q,1,p$. Thus
$$
                \sum_{B\in\mathcal B_k:\pi_t(B)>0}
                     \pi_t(B)^q\asymp_{t,q} r^{(q-1)\lambda}
                        \quad(0\le q\le p),                    \tag{16}
$$
including the count at zero and the identity at one.
The same estimates hold with an ordinary grid of spacing
$r$ since each partition meets the other with uniformly
bounded multiplicity, and splitting a mass into a bounded
number of parts changes its power sum by a bounded factor.

For any fixed $\epsilon>0$ the probability of a rectangle
of mass below $r^{\lambda+\epsilon}$ is in total
$O_t(r^\epsilon)$ by the count. For an upper bound on ball
mass, enlarge each rectangle by all those within distance
$r$ of it. The sum of the $p$-th powers of these enlarged
masses is still $O_t(r^{(p-1)\lambda})$ by bounded
multiplicity in both directions. The union of rectangles
with enlarged mass $>r^{\lambda-\epsilon}$ has probability
$O_t(r^{(p-1)\epsilon})$. Sum the two bounds along the dyadic
scales and take a countable sequence of $\epsilon$ decreasing
to zero. Almost surely the ball of radius $r$ contains the
point's rectangle and lies within its enlargement on the
support, giving
$$
        \lim_{r\downarrow0}\frac{\log\pi_t(B(x,r))}{\log r}
                               =\lambda .
$$
Consequently every positive-measure subset has Hausdorff
dimension at least $\lambda$. For an elementary proof take
a positive-mass subset where the upper ball estimate at
exponent $\lambda-\epsilon$ holds with a common starting
scale, and sum masses over any sufficiently fine cover.
Together with Section 1 this gives equality of Hausdorff,
packing and both box dimensions to $\lambda$ for such
subsets and for $F_t$ itself.

There are only countably many pairs in $F_t$ at which
another finite site attains $t$. Indeed by the
[cut identity](../2026-12-28-forms/criterion.md#1-all-denominators)
each gives $|(j-nx)(j-n(x-t))|=1$ for some integers
$j,n$ with $n\ne0$, using reflection for the other side.
These are nonconstant quadratics on the sum line.
As $\lambda>0$, $\pi_t$ has no atoms. Combining this with
[the height frequencies](visits.md#3-from-final-blocks-to-the-whole-arm)
shows that almost surely the maximum is attained at the
center alone, while both one-sided limsups are equal to it.
The subset with these properties and generic arms has all
the counts and dimensions above.
