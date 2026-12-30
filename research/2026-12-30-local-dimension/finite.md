# An exact formula above a cut in a finite graph

Use [these definitions](notation.md). For arbitrary real $a$ define
$$
 \begin{aligned}
 B_L(Y,a)&=\max_{p_C>a} 2d_C,\\
 B_M(Y,a)&=\max_{\substack{C\leadsto D\\
               p_{CD}>\max(a,s_C,s_D)}}(d_C+d_D).
 \end{aligned}                                                   \tag{2}
$$
Empty maxima in (2) are zero. Use $U=(a,\infty)$.
For $T=L,M$ we have
$$
 \begin{aligned}
 \dim_H Z_{T,Y}^*(U)&=\dim_{\rm A} Z_{T,Y}(U)=B_T(Y,a),\\
 \dim_H h_0(Z_{T,Y}^*(U))&=\overline{\dim}_{\rm B}(T_Y\cap U)
                  =\min(1,B_T(Y,a)).
 \end{aligned}                                                   \tag{3}
$$
Here $\dim_{\rm A}$ is Assouad dimension and $\overline{\dim}_{\rm B}$
upper box dimension. All dimensions between the displayed extremes
also agree for both the strict and unrestricted sets. For instance
this includes packing dimension and existence of box dimension.
No Assouad assertion for the height projection is needed. The
[lower bound](products.md) uses two results of Moreira.

The distinction between a simple and a branching end in (2) matters.
An eventual simple end forces its periodic height into the supremum.
If the best possible supremum between these ends is just that height,
no variation in the other end can change it. The formula for $B_M=0$
agrees with the [countability test](../2026-12-29-countable/graphs.md#the-test)
when the graph is a full sublevel in a gap. Here we must also control
arbitrarily long transient visits, even arbitrarily close to the cut.

## A uniform count for arms

At an endpoint of a fixed central block, read the arm outwards,
recording the vertex path. Consider a family of arms for which each
cyclic component on that side is of one of the following types
with fixed $d\ge0$.

1. Its dimension is at most $d$.
2. Starting at **any** vertex of its visit, the labels up to the
   end of that visit are a prefix of a prescribed ray depending
   only on that vertex, direction and parity.

In both cases the visit can be infinite. A single arm may use
both types in different components. For every $s>d$, a ball of
radius $R$ in this set of arm values, $0<r<R\le1$, can be covered
by at most
$$
                         K_s(R/r)^s                            \tag{4}
$$
intervals of length $r$.

Indeed use prefixes stopped at scale $R$ as in
[the estimates](notation.md#dimension-facts-used-below). Only
boundedly many meet the ball. Fix such a prefix, then stop at
scale $r$, with the extra labels denoted by $v$. If already there,
no more than one interval is needed. Otherwise
$\ell(v)\asymp r/R$ by quasi-multiplicativity. For $s>d$ the sum of
$\ell(v)^s$ over all possible extra words, even with no stopping
condition, is uniformly bounded. To see this, follow the acyclic
graph of components. Inside a component of type 1 use (1).
Inside a component of type 2 there are boundedly many label words
of **each** length, even if the first vertex of the extra word is
in the middle of a visit. Exponential decay of $\ell$ with length
gives convergence. Each acyclic vertex contributes at most one
digit per visit and cannot recur. Multiply the sums, using
$\ell(uv)\le\ell(u)\ell(v)$, and add over finitely many component
lists and type choices. This proves (4). Reading the other way
does not change the dimension used in type 1.

For $Z_{L,Y}$ both arms belong to one common component $C$ with
$p_C>a$. Apply (4) to each arm with $d=d_C$ and take products.
There are finitely many components and central digits. This proves
the first upper bound for $L$. Projecting by the Lipschitz sum
gives its second upper bound, since upper box dimension does
not increase under Lipschitz maps on bounded sets.

## Which intermediate components can contribute for M?

Take a centered path with $h_0=H>a$. Use vertices of indices
$0,-1,-2,\ldots$ on the left and $0,1,2,\ldots$ on the right.
For each side separately call a visited cyclic component $C$
**improving** if some vertex in its visit allows the following
operation. Keep that vertex and everything toward and past the
center, and replace everything farther out with an infinite path
inside $C$, strictly increasing $h_0$. There is no requirement
on the other heights of this alternative path. The original
graph rules still hold at the splice.

If $C$ is not improving on this side it is of type 2. At a
vertex of the visit take the optimal infinite continuation
inside $C$ for the indicated direction of comparison at $h_0$.
The comparison depends only on the parity of the retained prefix,
by strict monotonicity of $F_v$. The rest of the visit, up to
but excluding a first vertex outside $C$, can itself be continued
inside $C$ indefinitely. If its labels differed from the optimal
ray before leaving, the first differing digit would decide the
strict comparison, even with the actual exterior. Replacing with
the optimal ray would improve $h_0$. Thus those labels agree,
also when the visit is infinite. This applies from any vertex
of the visit. The starting vertex label is already fixed.

Set $d_-,d_+$ equal to the largest $d_C$ over improving components
on their respective sides, or zero in the empty case. If either
number is positive, select on each positive side an improving
component realizing it. On a side of value zero keep the original
eventual component. Denote the two selections by $E,F$ in time
order. Make the chosen improvements on the positive sides.
They are compatible, even if both fix the central vertex, since
left and right paths are independent there. Hence
$$
                     p_{EF}> H>a.
$$
Any selected simple component was an original eventual end,
so its periodic maximum is at most $H$. Thus this pair qualifies
in (2), and
$$
                    d_-+d_+\le d_E+d_F\le B_M(Y,a).
$$
The outer inequality $d_-+d_+\le B_M$ is automatic if both
numbers are zero. This argument does not charge a simple cycle
just because a path spends a long finite time in it.

Group the centered paths by the finitely many possible pairs
$(d_-,d_+)$. On each side all components of larger dimension
are of type 2. Apply (4) on the two sides, with exponents
$d_-+\epsilon,d_++\epsilon$, to the projections of any ball in
the space of triples. Taking products, finite unions and then
$\epsilon\downarrow0$ proves the Assouad upper bound. As for $L$,
the height projection gives the upper box bound. Every height
is covered by some centered path, including a supremum approached
only at infinity on its original path.
