# Two closures in the Berstein range

Let $J=[4.1,4.52]$. Use [the dimension conventions](notation.md).
Set $d(t)=d(X_t)$ and let $S$ be the support of variation of $d$.
Define a countable set $A$ of Markov values by the following words.

* One end is eventually all 2s. The other is eventually periodic.
* $H$ is strictly larger than the two limiting periodic maxima.

Either end can be the one of 2s. Put $R=\overline A$. All members
of $A$ are heights at finite sites with quadratic arms and hence
have degree at most four. The closure is in $\mathbb R$ before
intersecting with $J$. We have $R\subset M$ by closedness.

## Three possibilities

Take $t\in J$. For triples write $B_T(t)$ as in
[(11)](local.md#the-local-formulas), and for the values use local
dimensions $\delta_T(t)$. They include local packing and local
upper box dimensions.

* If $t\in S$ then $t\in R$,
  $B_L(t)=B_M(t)=2d(t)>1$ and $\delta_L(t)=\delta_M(t)=1$.
* If $t\in R\setminus S$ then
  $$
        \delta_M(t)=B_M(t)=d(t)+q(t),\qquad
        d(t)>11/20,\qquad 0\le q(t)<1/25.
  $$
  The local Hausdorff and packing dimensions of $R\setminus L$
  and $M\setminus L$ have this same value. Also $\delta_L(t)<.08$.
* If $t\notin R$ then $\delta_M(t)=B_M(t)<.08$.
  In particular
  $$
                   \dim_P((M\setminus R)\cap J)<.08.            \tag{13}
  $$

Off $S$ we always have $\delta_L(t)=2D(t)$ with $D(t)<1/25$.
The open support test and the finite pressure bounds used here
come from [the component proof](../2026-12-28-components/support.md)
and [the split computation](../2026-12-28-split-bounds/README.md).
Thus the present argument requires those earlier estimates for
the stated numerical constants.

## Proof on S

For $t\in S$ the principal component criterion gives periodic
maxima approaching $t$ with unboundedly long runs of 2.
Cut each period in such a run and continue at both ends with
all 2s. Sites with a digit other than 2 agree with their
periodic versions in windows of uniformly increasing radius,
and 2s have height below 4. This gives $t\in R$. The argument
also works on the ambient interval $(4.082,4.52173)$.
The level dimension on $S$ is $D(t)=d(t)>11/20$. Thus
$B_L(t)=2d(t)$, whereas $B_M(t)\ge B_L(t)$ by inclusion of
triple sets. The graph bounds (2) give $B_M(t)\le2d(t)$ since
the arm dimensions of nested outer graphs decrease to $d(t)$.
This proves the first case. Moreover $\delta_S(t)=1$, since
$\delta_L(t)=1$ and in the ambient interval $L\setminus S$ has
[packing dimension strictly below one](../2026-12-28-components/README.md).
Hence $R$ also has local Hausdorff dimension one there.

## Fixed windows off S

The same ambient packing bound for $M\setminus S$ and the
[upper inclusion](../2026-12-28-period-cap/README.md) ensure
that $t\in J\setminus S$ is below $4.31158$, with points
$b\notin M$ arbitrarily close above it. Choose $b$ sufficiently
close and use an overlap graph of large enough radius presenting
$Y=X_b$ **exactly**, with $\max_Y h_0<b$. Use the four-digit
version of [the principal component argument](../2026-12-28-components/support.md#2-principal-heights).
Four symbols suffice for these thresholds, and in fact all
bilateral paths are ternary. In this graph, for the component
$P$ containing the constant 2 cycle, we can require
$$
       p_P<t,\qquad d_P=d(t)>11/20,\qquad
       d_E\le\sigma<1/25\quad(E\ne P).                         \tag{14}
$$
The last bound has **one** $\sigma$ for this entire application.
For $t\in[4.127328,4.216371]$ take the slightly decreased exponent
in the [stopping estimate](../2026-12-28-split-bounds/README.md#stopping-costs).
For the other ranges the nonprincipal components can be required
to be simple cycles. These conclusions hold on sufficiently fine
graphs at arbitrarily close thresholds, as in that proof. Choose
such a threshold off $M$, then enlarge the radius until exactness.
An edge graph and its one-step recoding by central windows give
the same component shifts. The middle equality in (14) also
follows from $P\subset X_t\subset Y$ and maximality of $d_P$.

For any $p_P<a<t$ write $U=(a,b)$. Apply the exact window
formula (3). Call a pair eligible if it occurs in the maximum
for $B_M(Y,a)$ in (2). Then
$$
 U\cap R\ne\varnothing
 \quad\Longleftrightarrow\quad
     \text{an eligible pair has one end }P .                   \tag{15}
$$
Indeed the left side gives a witness in $A\cap U$ by openness.
It belongs to $Y$, its all-2 end is in $P$, and its strict
inequalities give eligibility. The pair $P,P$ cannot qualify
since $p_P<a$. Conversely use the
[product construction](products.md) with ends $P,E$ in either
order. Every constructed height lies in $U\cap R$. To see this,
replace the $P$ tail farther and farther out, connecting within
$P$ to the all-2 orbit, and make the other loop tail eventually
periodic using the same family in $E$. A simple end can be
left unchanged. The graph still gives heights below $b$.
The retained site has height strictly above $a,p_P,q_E$ for
long enough truncations, with $q_E$ the bound in that construction.
Thus these new maxima belong to $A$. They converge to the
prescribed maximum. Bounded sites converge by continuity,
and sites escaping toward either end have subsequential limits
in $P$ or the chosen loop system of $E$, of heights at most
$p_P,q_E$ respectively. This proves (15) and places the entire
product image in $R$.

When (15) holds, let $q_U$ be the largest $d_E$ among these
partners of $P$. By (14) the pairs without $P$ contribute at
most $2\sigma<d_P$. Consequently on this exact window
$$
 \dim_H(R\cap U)=\dim_H(M\cap U)
 =\overline{\dim}_{\rm B}(M\cap U)
 =B_M(Y,a)=d(t)+q_U .
$$
There is no truncation at one, for example by the
[absolute bounds](../2026-12-28-split-bounds/README.md)
$d_P<.685$, $q_U<.04$. Only components other than $P$ can
contribute to $L\cap U$, of dimension at most $2\sigma$.
Removing $L$ therefore preserves the dimension of both sets.
If (15) fails, the upper box dimension of $M\cap U$ is at
most $2\sigma$.

For $t\in R\setminus S$ take windows shrinking to $t$ and
$q(t)=\lim q_U$. The equalities just proved give the limit and
its independence of the choices. For $t\notin R$ take a window
disjoint from the closed set $R$. A countable subcover with the
uniform $2\sigma$ proves (13). The remaining level assertions
follow from (11) and the same bounds.

## Consequences for the conjecture

In $J$ the set $R$ is exactly where $\delta_M(t)\ge.08$, or
equivalently where $\delta_M(t)\ge d(t)$. On the
[previously separated ranges](../2026-12-28-bands/README.md#results)
one has $R=M'$ and $q=0$ on $R\setminus S$, by the established
local dimension there. Throughout $J$, $R\subset M'$.

Berstein is equivalent to $J\subset R$, and thus to density
in $J$ of the indicated approximations by $A$, allowing approach
to endpoints from either side. Indeed $J\subset L$ implies
$J\subset S$ by the small exceptional dimension. Conversely
$J\subset R\subset M$ gives $\delta_M=1$ everywhere on $J$,
including both endpoints, and hence $J\subset S\subset L$.
The [return criterion](returns.md) gives a version with no
eventual periodicity hypothesis. None of these equivalences
establishes the required density.
