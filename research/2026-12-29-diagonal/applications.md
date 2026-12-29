# What these estimates say about Berstein's problem

## Background sets with no high positions

Take the [nine exclusions](../2026-12-28-chambers/README.md)
giving the height bound
$(609-31\sqrt{26})/110<4.09999$ on the two-sided background.
Use $K_i$ at any recurrent state. The [finite checks](experiments.md)
give a primitive graph and show $d<2/3$. The free binary subsystem
gives $d>1/2$ by the [binary dimension test](../2026-12-28-bands/local.md#two-free-arms).
Thus for $g$ close to identity the tube count has a positive power
of $1/h$ even for translations, and there is an additional power
in the worst case over projectivities in [(6)](law.md).
For comparison, forbidding only `131` gives $d>2/3$, so that
the factor $B(a,h)$ is uniformly bounded for projective changes
normalized by coefficient distance.

For the nine-word graph, two facts hold **simultaneously** for
$K=K_i$, with $R$ sufficiently small.

* Any displacing projectivity at distance $R$ from the identity
  uses $\gg R^{-d-\kappa(2d-1)}$ distinct complementary intervals,
  by [(7)](law.md).
* In the coefficient ball of radius $R$ about identity, the volume
  fraction of displacing projectivities is $O(R^\omega)$ for
  some $\omega>0$. In fact on every line
  $g_t(x)=(A x)/(1+D x)+t$ with $|A-1|,|D|\le2R$ and
  $|t|\le R$, the total missing length is $O(R^{1+\omega})$.

For the second claim apply the
[local gap estimate](../2026-12-28-chambers/local.md#statement)
to $(X,Y)\mapsto Y-g_0(X)$ on $K^2$. The derivative bounds are
uniform. Each interval in $[-R,R]$ disjoint from this image has
length $O(R^{1+\kappa})$ by [(4)](law.md) for $g_t$.
The sum of their component lengths to some power $s<1$ is
$O(R^s)$. Multiply these bounds to get $\omega=\kappa(1-s)$.
The original coefficient chart has coordinates $(A+tD,t,D)$
with Jacobian of absolute value one, so integration proves
the volume claim.

By the [stability equivalence](../2026-12-28-boundary-fibers/criterion.md),
failure of the transfer hypothesis (H) for this graph would
nevertheless give displacing projectivities arbitrarily close
to the identity. A power estimate on each line and a lower bound
on the number of complementary intervals still permit such maps.
No verification of (H) is claimed.

## The complete marked arms for 4.1 and 4.3

For $q=41/10,43/10$ let $D_q$ be the set of **single** fractional
tails occurring next to a marked maximum $q$ in a bi-infinite
continued fraction. Write $\delta=\dim_H D_q$. The alphabet
is ternary and the central digit is 3. Reflection yields
$q-3-D_q=D_q$. The [marked arm calculation](../2026-12-28-double-430/mixed.md)
gives
$$
       T_q=3+D_q+D_q=q+D_q-D_q,
       \qquad T_q\cap[q-\epsilon,q+\epsilon]\subset L_3\cap M_3
$$
for some $\epsilon>0$. In particular all noncentral positions
of the independent combinations are bounded above by a common
$A_q<q$, and the Lagrange assertion uses explicit exits.
Here $\epsilon$ can be any sufficiently small positive number.
The values of $\delta$ satisfy
$$
 \begin{array}{rcl}
 0.24449384479379&<\delta(41/10)<&0.24449384479380,\\
 0.316859440881258&<\delta(43/10)<&0.316859440881259
 \end{array}
$$
by the earlier [4.1](../2026-12-28-scales/README.md) and
[4.3](../2026-12-28-rational-variation/README.md) bounds.
The [new replay](experiments.md) identifies a primitive system
after at most two transient digits. The formulas in
[the spectrum proof](spectrum.md) thus apply with $d=\delta$.

In particular near each $q$ the mixed heights have upper box
and Hausdorff dimensions exactly $2\delta<1$ and measure zero,
but have quasi-Assouad dimension 1 and Assouad spectrum 1
on a nonempty terminal interval of parameters. In **each**
$[q+R/2,q+R]$ and $[q-R,q-R/2]$ for small $R$, the largest
interval avoiding $T_q$ has length between constant multiples
of $R^{(1-\delta)/(1-2\delta)}$ from below and $R^{1+\kappa}$
from above. These are gaps of the mixed set only.

The full-dimension and two-scale conclusions persist when
prescribing **any fixed pair of prefixes from the same equality
witness**. Indeed the conditions define a relatively open and
closed subset of $D_q$ for a common equality code, by continuity
of $x\mapsto q-3-x$ and the disjoint prefix intervals. It contains
a whole arbitrarily small cylinder from the primitive presentation.
Use that cylinder on both copies in $q+X-Y$ for lower covering
bounds and the upper gap bound. Use the unrestricted $T_q$ for
upper covering bounds and the lower gap bound.

There are even examples with ordinary dimension below $2/23$.
Use the [two explicit loops at each rational](../2026-12-28-rational-dimension/examples.json)
and their [matrix verification](../2026-12-28-rational-dimension/checks.md#two-small-examples).
All four distinct length-12 words have continuants
$3931,3778,4211,3268$ in order of first occurrence.
Their squares exceed $2^{23}$. The two branches in either
projection thus give dimension below $1/23$ by the maximum
derivative bound and above $1/27$ by the earlier minimum
derivative calculation. Both spectra contain these mixed sets
near the mark. Taking two distinct blocks of length $n$ in
loop symbols as new branches gives nontrivial examples of
arbitrarily small positive ordinary dimension, still with
quasi-Assouad dimension 1. The power exponent need not stay
uniform as the branches change.

## General strict rational families

For any rational with positive-dimensional marked maximum fiber,
the [strict family theorem](../2026-12-28-rational-dimension/README.md)
gives paired loops with projection dimension arbitrarily close to
that of the fiber. Retain a long fixed common initial code on both
arms. Then independent continuations give a shifted difference
set as above inside $M$ near $q$. In fact at a noncentral site on
one arm compare to the original equality word with that same arm.
Only the opposite arm changes. At the mark the difference between
the two opposite fractions is uniformly small by the fixed prefix.
The effect at the noncentral site is no larger, by composing
$F_a$ on $[0,1]$. Use less than a quarter of the common positive
margin both here and in the central value. The initial code
does not change the two dimension conclusions.

For the [families with endings](../2026-12-28-rational-growth/families.md)
the same assertion holds inside $L\cap M$. Approximate the two
chosen codes by increasingly long initial pieces and use the
prescribed endings, concatenating these finite marked words
in order. Every noncentral position is bounded by the common
strict ceiling for arbitrary exteriors, and the central values
converge to the mixed height. Restrict to heights above the ceiling.
Consequently any positive lower bound furnished by the returning
families gives a source of these two-scale examples. No new
claim about which rationals have such families is necessary.
