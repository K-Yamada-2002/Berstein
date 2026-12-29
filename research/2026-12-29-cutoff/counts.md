# How many intervals survive the finite test?

Use the [one-arm description](branches.md), with $t_0\in
V\setminus S$, neighborhood $O$ and tail dimension $d=d(t_0)$.
Take a compact subinterval $O_0$ of $O$. Uniformly for
$s\in M'\cap O_0$, all large $Q$ and $C/Q^2\le R\le R_0$
for suitable constants $C,R_0>0$, let
$$
                         E=M[Q]\cap[s-R,s+R].
$$
Then
$$
           |E|\asymp R^d Q^{-2(1-d)},\qquad
        \#\{\text{components of }E\}\asymp (R Q^2)^d .           \tag{17}
$$
Here $|E|$ is ordinary length. In particular these accepted
intervals shrink in total length even locally at an accumulation
point. This is a conclusion **off** the variation set.

## Covering all solutions

Each finite solution has [an extension to $Y$](fixed.md#passing-to-a-fixed-graph)
within $O(Q^{-2})$ in both fractional coordinates.
The same proof applies throughout a smaller $O$, since the
uniform collar only requires a fixed margin below $u$. Ensure
also that the old central heights are uniformly above the high
threshold $\zeta$. Thus after a possible reflection the left
fraction is within $O(Q^{-2})$ of one of the fixed left arms.
The right fraction lies within $O(Q^{-2})$ of a continuation
in $Y$ in an interval of length $O(R)$, since the central
digit is fixed once we choose the central vertex.
By (16) in [the local dimension argument](branches.md#dimensions-and-the-arithmetic-consequence),
the pairs are covered by $O((RQ^2)^d)$ squares of side
$C_0/Q^2$, with one orientation and digit per square.

Within each square only a bounded number of
[Farey rectangles](farey.md) occur at order $Q$, by spacing.
Intersect each with the square. The projection of the solutions
in the intersection onto the height is empty or one closed
interval, by the same lemma, including after the restriction to
$[s-R,s+R]$. All heights in the projection lie within an
interval of length $2C_0/Q^2$. This proves both upper bounds.

In addition **every component** of the accepted set has length
$O(Q^{-2})$, even if many projected intervals overlap.
Indeed the same cover applies on any subinterval of $O$ of
length $h\ge Q^{-2}$, without centering at $s$. Its accepted
length is at most $C_1 h^d Q^{-2(1-d)}$, using only the
upper counting argument. A fully accepted interval then has
$h\ll Q^{-2}$ since $d<1$.

## Many intervals of that size

Take a representation of $s$ in (15) by $z_0\in K_w$ and
$f=f_{e_0}$. For $z\in K_w$ within $c_0 R$ of $z_0$, with
$c_0>0$ fixed small enough, all the values of $f$ lie within
$R/2$ of $s$. This set of arguments has regular measure
$\gg R^d$. Its image measure has the upper ball bound from
[the graph description](branches.md#dimensions-and-the-arithmetic-consequence).
Thus it gives $\gg(R Q^2)^d$ distinct values separated by
$4/Q^2$, by taking a maximal such subset.

We can ensure that **each** selected value $t$ has the full
interval $[t-\epsilon/Q^2,t+\epsilon/Q^2]$ accepted, with
$\epsilon>0$ fixed independently of $Q,s,R$. Here are details
near ties. In the crossing representation for the selected edge
only finitely many sites can approach the maximum, all at a
bounded distance from its position. All other sites have a
fixed height margin by the strict bounds on the two ends,
taking the interval $O$ with its closure separated from
$\zeta$. For two of those finitely many sites their height
difference has a simple zero if it vanishes, by the
two-center identity. The varying exterior has nonzero derivative
and the multiplier of its difference from the fixed value
is bounded away from zero. The possible points of equality
are finite, including in the full interval hull of $K_w$.
Discard arguments within $c_2 R$ of one of them, before
selecting the separated values. By regularity a sufficiently
small $c_2>0$ still leaves measure $\gg R^d$.

The selected $t$ therefore has a witness with one maximum
and margin $\gg R$ at each of the other finitely many sites.
Center at that maximum. Its denominator constraints for these
sites use bounded $q$, hence have slack $\gg R$ and change by
at most $O(\epsilon/Q^2)$ when varying one fraction by
$\epsilon/Q^2$ in either direction. The remaining constraints
have a uniform margin and change by $O(\epsilon)$ as in
[(3)](ties.md#uniform-room-for-the-other-constraints).
This proves the asserted inclusion. All constants can use the
finite union in (15), taking $R_0$ sufficiently small and $C$
sufficiently large in (17). Adding lengths gives the lower
length bound, and the upper bound on each component then
gives the required lower count.
