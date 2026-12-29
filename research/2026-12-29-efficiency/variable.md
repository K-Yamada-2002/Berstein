# Allowing a growing ratio of cost to denominator

For $q=41/10,43/10$ write $s=d(q)$ for the dimension of the
one-sided tails with all heights bounded by $q$ and
$\delta=\dim_H\Gamma_q$. Use [the return definition](forms.md).
We count **all** returns in
$$
   R/2\le |r-q|\le 2R,\qquad N=\operatorname{den}(r)\le C/R,\qquad
                     D/N\le T,\qquad 1\le T\le1/R .
$$
With $E=2s+\max(0,2\delta-5s/6)$, their number is
$$
   \ll \log^2(2T)
     \left(R^{-\delta} T^E + R^{1-2\delta}T^{2+7s/6}\right).    \tag{1}
$$
All bounds here hold for sufficiently small $R$. The constant
can depend on the fixed $C$.

## The differences at the opposite ends

Use the 39 and 137 necessary bans at these two heights, respectively,
from [the common chart input](../2026-12-28-double-430/common.py).
They are reversal invariant and force a height strictly above $q$
with a common positive margin. The two long words $P,Q$ in
[the matrix argument](forms.md#forced-equalities) avoid these
bans internally except possibly at the start. Indeed the
complementation $y\mapsto1-y$ changes only a bounded initial
word and all actual heights are at most $q+2R$. Thus $P^*,Q^*$
avoid these bans after deletion of a bounded number of
**final** digits. A bounded further deletion allows them
to continue indefinitely avoiding the bans. In the finite
suffix automaton an arbitrarily long legal path contains
a vertex with infinite continuation within a bounded distance
of the end, by repetition. Both resulting values differ from
$F_{P^*}(0), F_{Q^*}(0)$ by $O(D^{-2})$, since finitely many
removed digits change the continuants by bounded factors.

By (1) of the matrix argument the two resulting infinite fractions
satisfy $x'-y'=p/10+O(R)$ in the order $Q^*,P^*$.
They lie within $O(R)$ of pairs in the same two one-sided
languages satisfying $x'-y'=p/10$ exactly. This follows from
[the finite-state rational proximity theorem](../../theory/verified/rational-fibers.md#general-rational-sum-automaton-analytical).
For the reduction to a sum, complement the second one-sided
language by the usual finite prefix replacements
$1b\mapsto(b+1)$ and $b\mapsto1(b-1)$ for $b\ge2$ in the
respective branches. The result is still a bounded-digit
regular language, allowing a 4 in this auxiliary step.

For these **exact differences**, run the simultaneous
[chart of two futures](../2026-12-28-double/graph.md)
with empty suffixes and the primitive residual
$\left(\begin{smallmatrix}10&-p\\0&10\end{smallmatrix}\right)$.
This maps stream 1 ($x'$) to stream 0 ($y'$). The future
rectangle test preserves every solution on the selected
side, so every solution gives an infinite path. The
[finite calculation](verify.py) follows all live edges from
that vertex. Within 23 or 24 edges, respectively, all these
paths enter the main component. For $41/10$ the two other
periodic components cannot occur. The main component is
identified vertex by vertex, including all labelled edges,
with that in the marked problem. Its stream 1 language from
any vertex is covered by the [deterministic presentation](../2026-12-29-tangencies/pasts.md#reading-one-stream),
by prepending paths as in [the bounded count](windows.md).
Hence at any scale $\rho\le1$ a cover by $O(\rho^{-\delta})$
intervals of length $\rho$ suffices for the first projection.
For the second use translation by $-p/10$. In particular
$F_{P^*}(0)$ is within $O(R)$ of a fixed set with that bound.
This step uses independent internal bans. The reversed ends
are not assumed to be an actual mark.

## Cutting and counting

In [the matrix identities](forms.md) write $g=D/N$,
$\xi=l/g$ and let $h$ be its reduced denominator. We have
$N\asymp1/R$, $D\asymp g/R$. Cut
$$
                         P=A W B^*
$$
by stopping from each end at the first continuant at least
$c R^{-1/2}$ for a small fixed $c>0$. The two stops do not
overlap and leave a middle word, since $d_P\ge1/(20R)$ and
otherwise $d_P\le 2(4c R^{-1/2})^2$. We have
$d_A,d_B\asymp R^{-1/2}$ and $d_W\asymp g$. There are
$O(R^{-\delta})$ choices of $A$ by proximity of the actual
mark to $\Gamma_q$ and regularity. For each $A$,
$$
       \xi=F_A(0)-p/10-F_{P^*}(0)+O(R).
$$
In a dyadic band $J\le h<2J$ the possible $\xi$ have spacing
at least $1/(4J^2)$. If $J\le R^{-1/2}$ use the preceding
cover at scale $1/J^2$. Otherwise use it at scale $R$,
counting $O(RJ^2)$ fractions per enlarged interval. This gives
$$
             O(J^{2\delta}+R^{1-\delta}J^2)
$$
choices for $\xi$. For each $A,\xi$ we get $O(1)$ possible
$B$ by the same identity and disjointness of comparable
stopped cylinders for $F_{P^*}(0)$.

Now fix $A,B,\xi=l'/h$ with $\gcd(l',h)=1$. The integral top
left entry of $[Q]=T_\xi[P]^{\mathsf T}T_{-\xi}$ implies
$$
          h^2\mid h(b-c)-l'D .
$$
This also follows by substituting $D=gN$, $h\mid g$ into
$b-c-D\xi=D\Delta$. The coefficient matrix for $[P]$
is $\left(\begin{smallmatrix}0&h\\-h&-l'\end{smallmatrix}\right)$
with determinant $h^2$ and coprime entries. Its transformation
for $[W]$ satisfies the same hypotheses.

The words $W$ occur in actual bilateral words of upper height
$q+2R$. They belong to a factorial family satisfying the count in
[the congruence estimate](lattice.md) with exponent $s$. Indeed
[uniform scale pressure](../../theory/verified/grid-pressure.md#5-uniform-sums-at-each-geometric-scale)
gives $O(L^{2d(q+2R)})$ for the words with continuant
$\asymp L$, uniformly. The same source gives
$d(q+2R)-s\ll R^{d(q+2R)}$. Thus $L^{2(d(q+2R)-s)}$ is bounded
for $1\le L\ll T\le1/R$. As $h\mid g$ we have $d_W\gg h$.
Summing the congruence estimate in geometric size bands up to
$O(T)$ gives
$$
                      O(T^{2s}J^{-5s/6}\log(2J))
$$
choices of $W$. Each fixes $P$ and there are at most three
returns. Summing over dyadic $J\le T$ proves (1).

## Most arithmetic neighbors require greater cost if they return

The upper bound in (1) is $o(1/R)$ for $T=R^{-\eta}$ if
$$
           \eta<\min\left(\frac{1-\delta}{E},
                           \frac{2-2\delta}{2+7s/6}\right).
$$
Use the [bounds on the exponents](pressure.md). We may take
$\eta=0.54759$ at $41/10$ and $\eta=0.47769$ at $43/10$.
For either sign there are $\asymp1/R$ solutions here to
$10k-pN=\pm1$ (take $C=1$), all reduced. Consequently a
proportion tending to one of these Farey neighbors admits
**no** such return with $D\le C_1 N^{1+\eta}$ for any fixed
$C_1$. Constant factors in $T$ do not affect the conclusion.
These are obstructions to short exact-translation witnesses,
not to spectral membership, to a nonreturning strict witness
or even to a longer exact return.
