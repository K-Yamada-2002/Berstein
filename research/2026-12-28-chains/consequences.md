# Splicing, pressure support and the Hall obstruction

Use the [two chain classifications](README.md).
All assertions in this page apply also to the classical alphabet.

## Limsup and the principal component

A one-sided word with infinitely many occurrences of a given finite
maximal chain and finite limsup has bounded digits after a finite
prefix. Translate to the marked positions and pass to a bilateral
limit. Each local coefficient of the limit is at most the limsup
by uniform decay of cylinder diameters. Since the chain and
nonextension conditions are local, the limit has that maximal chain.
This proves the lower bounds for the finite-chain limsups. For
unbounded finite lengths choose occurrences with both starting
positions and lengths tending to infinity. A limit at the initial
end gives a one-ended infinite chain and its lower bound.

Conversely, take the minimizing words and keep $j$ whole copies
of the outward terminal period on each side. Place longer and
longer runs of 2s between successive such finite blocks.
A fixed-$n$ construction keeps the stated chain length. For the
one-ended value take $n=j$. In the latter case the central
coefficients of interest are at the **ends** of the chains.

At the truncations of $231113$ every exterior 3 sees $11$ on
one side and a 2 on the other, including after transition to
the 2 padding. In the second construction, outside the marks,
each 3 has a neighbor at least 2, including at the padding of
$3132$. These bounds are strictly below the endpoint heights.
Inside each core the two changes to the exterior alter heights
uniformly by $o(1)$ as $j\to\infty$, including in the growing-core
case since the minimum distance to either cut tends to infinity.
Thus the limsup equals the claimed bound. Periodic repetition
already realizes the two unrestricted-length marked minima
$\sqrt{17}$ and $5\sqrt{629}/29$.

Let $d(t)$ be the one-sided dimension of the sublevel $X_t$,
$S$ the set of nonconstancy of $d$ in every neighborhood, and
$G(t)$ the irrationals of Lagrange constant $t$ in $(0,1)$.
Using [the principal component criterion](../2026-12-28-components/refinement.md),
the finite blocks just constructed with infinite 2 padding prove
$$
   A_n,B_n,A_\infty,B_\infty\in S,\qquad
   \dim_H G(t)=\dim_P G(t)=d(t)>11/20
$$
at every such value. Indeed the maxima of single padded blocks
converge to the corresponding numbers. This is a direct use of
the criterion and does not assume strict growth of $d$ on the
full target.

## Enlarging the simple-cycle ranges

We prove
$$
             S=L'\quad\text{on}\quad
       (4.082,A_2]\ \cup\ (4.217,B_1].
$$
Here $L'$ denotes the accumulation points of $L$.
The new right ends already belong to $S$ by the preceding
argument. Every point of $S$ in these ranges is nonisolated by
the [principal height proof](../2026-12-28-components/support.md#4-the-exceptional-height-sets).
We justify the converse on the open ranges.

Use the outer graphs $A(u,k)$ in
[the interpolation proof](../2026-12-28-components/interpolation.md).
Take $u$ inside the relevant open range and radius $k$ large
enough that $u+e_k$ stays in it. Every bilateral path has all
heights $\le u+e_k$. It uses only ternary digits.
In a nonsimple strongly connected component no finite word can
force a single periodic orbit among bilateral paths in the
component. One can retain that word and continue to a split with
two possible infinite extensions, or visit the split repeatedly.

On the lower range this excludes $131$ in every such component
by [the first classification](low.md). In its absence the largest
three-digit initial hull is that of $132$, whose upper bound
is below $.775$. Hence $2313$ and $3132$ are impossible since
$$
                 3+1/(2+.775)+\min F_{13}(J)>4.12578>A_2.
$$
Also $21323$ and $32312$ are impossible by
$3+\min F_{12}(J)+\min F_{23}(J)>4.127$.
Thus the five low bans of the
[long-bridge proof](../../theory/verified/2026-12-27-pressure-support/proof.md#better-cuts-in-restricted-ranges)
hold. On the upper range [the second classification](high.md)
excludes both $1313$ and $3131$ in every nonsimple component,
giving exactly the two high bans needed in that proof.

In each range the old bridge costs are unchanged, strictly
below the **lower** endpoint of the range. At any split a
direction with no possible cut forces one branch to share
every prescribed number of digits with a fixed extremal tail.
The existence of arbitrarily long safe bridges makes this
conclusion valid for each fixed outer graph. Such a branch
cannot occur in a nonsimple strongly connected component.
The two cuts in the interpolation proof therefore connect
every nonsimple component to the cycle of 2s. In particular
all nonprincipal recurrent components are simple cycles.

For $t\notin S$, apply the small-neighborhood argument of
[the support proof](../2026-12-28-components/support.md#4-the-exceptional-height-sets)
with these enlarged ranges. Its selected graph can be taken
arbitrarily fine and with threshold just above $t$. Only
nonprincipal components can give limsups near $t$. Hence in
some neighborhood of $t$ there are at most finitely many points
of $L$, all isolated and with only eventually periodic
generators. This proves the asserted equality.

## Consequence for product proofs

For $H\le B_1$, the only bilateral words containing $1313$ or
$3131$ are the periodic minimizer and the equality case at $B_1$,
including their shifts and reflections. The factor $21312$ is
impossible there directly. Accordingly in any Cantor set of arms
extendible to such words, the arms violating the three bans **inside
the arm** form at most a countable set. In fact there is a
cylinder avoiding the bans. A nonempty open subset of a Cantor
set cannot be countable, while violation is open. Thus every
one of these arms obeys the bans.

This applies also if the exterior height bound holds at all sites
sufficiently far into each arm with a fixed strict upper bound
below $B_1$, with the following qualification. A bilateral
limit can be the exceptional periodic orbit. If violations occur
arbitrarily far along an arm, all limiting words at violations
are then on this orbit. Consequently the arm eventually agrees
with that orbit: at sufficiently late violations there must be
agreement on, for instance, 40 places on either side, by
compactness. A further violation within eight places then
extends the agreement, iteratively. Otherwise the arm eventually
obeys the three bans. There are only countably many eventually
periodic arms, so the closed-set argument on
[the pair-elimination page](../2026-12-28-presentation/pairs.md)
still furnishes a supported restricted cylinder. In both settings
the product tree with $k=1.001$ is impossible.
