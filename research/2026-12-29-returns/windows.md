# Small windows of exact intersections

Use a graph from [the return estimate](returns.md) with $d>1/2$.
Keep its $\sigma,b,\lambda,\mu$. In what follows $k$ is a fixed
number of returns, independent of the length of the padding in (2).
Put
$$
 a_k=\lambda(1-b^k),\quad
 v_k=a_k+b^k,\quad
 u_k=\mu(1-b^k).
$$
In particular $a_0=u_0=0,\ v_0=1$ and
$1\le v_k<\lambda$. We give a statement before the final
iteration in (8). This permits exact intersections after a small
translation.

## Proposition

Let $R=\|g-1\|>0$ be sufficiently small. For any fixed
$v_k\le\theta<\lambda$, consider $|p|\le R^\theta$.
At every vertex $i$ the following assertion holds for all such $p$
except for a set covered in the variable $p/R^\theta$ by intervals
of total $s$-power $O(R^\eta)$, with $s<1,\eta>0$.

There are $\gg R^{-u_k}$ pairs of cylinders from $i$, disjoint
and separated by $\gg R^{a_k}$ on both arms, with scales
comparable to $R^{a_k}$. Inside **each** pair the set
$$
              x,y\in K_i,\qquad g(x)+p=y                       \tag{10}
$$
has Hausdorff dimension at least $2d-1-\nu$ for any fixed
$\nu>0$. The exponent $s$ can depend on $\nu$.
In coordinates of that pair (10) is given by a projectivity
at distance $O(R^{b^k})$ from the identity. The collection of
candidate pairs can be fixed before $p$ is chosen, with at least
half successful after the exception. For arbitrary $p$ the distance
to the equation in each of the candidate pairs is
$O(R^\lambda (1+|\log R|)^C)$.

## Proof

Use (4) for $k$ stages with no discarding except to choose a
finite family at each vertex. The scale, number and separation
claims follow by multiplication as in (8), with constants
depending on $k$. Write $S,T$ for one resulting pair and
$j$ for their common final vertex ($i$ if $k=0$).
Then $F_T^{-1}gF_S$ has coefficient norm from identity
$O(R^{b^k})$. Translating by $p$ before applying $F_T^{-1}$
changes its values on $J$ by
$O(R^{\theta-a_k})=O(R^{b^k})$, using the derivative lower bound
on the enlarged interval. Three values again give the coefficient
bound. Applying (7) at vertex $j$ and restoring scale gives
$$
 \operatorname{dist}(p,P_{S,T})
   \ll R^{a_k+b^k\lambda}(1+|\log R|)^C
    =R^\lambda(1+|\log R|)^C ,
 \qquad
 P_{S,T}=F_T(K_j)-gF_S(K_j).
$$

Apply [the local gap and dimension estimates](../2026-12-28-chambers/local.md#statement)
to $P_{S,T}/R^{a_k}$. The two derivatives are bounded in absolute
value above and away from zero on $[0,1]$, and their Lipschitz
constants are bounded by distortion. For $k=0$ translate or divide
the test interval by an additional fixed factor if needed.
In the variable $p/R^\theta$ the sum of the $s_0$ powers of gaps in
$[-1,1]$ is $O(1)$ for some $s_0<1$. Their maximum length is
$O(R^{\lambda-\theta}(1+|\log R|)^C)$, by evaluating at each
midpoint. For the dimension lower bound there is an additional
exception of Hausdorff dimension at most $s_1<1$.
One common $s_1$ suffices by the uniform smoothing and slice
argument of that estimate. Choose
$\max(s_0,s_1)<s<1$. Then for every
$0<\eta<(\lambda-\theta)(s-s_0)$ the cost per pair is
$O(R^\eta)$, including the zero-$s$-measure exception.

We recall why the same bound works for failure on half of a
finite collection. Replace the intervals by dyadic covers at
bounded cost, giving each occurrence weight $2/N$ if there are
$N$ pairs. At each point in question the sum of the weights is at
least one. Choose a level uniformly in $(0,1)$ and keep a dyadic
interval if the level is crossed on adding its weight to that
of its strict ancestors. Use half-open intervals with a common
endpoint convention. Every level below one covers the desired set,
and the expected cost is at most the total weighted cost. This
argument also works for countable initial covers. It proves the
proposition.

If the transfer hypothesis (H) holds for this graph with the two
self-loops required in [the criterion](../2026-12-28-boundary-fibers/criterion.md#theorem),
then nonemptiness in every candidate product holds throughout
the window. The additional dimension conclusion above still
uses the exceptional cover.

## Application to both marked graphs

The two arms are ordered and we use maximum distance on pairs.
Take $q=41/10$ or $43/10$ and let $\Gamma_q$ be the compact set
of pairs with height $q$ at the center and all other heights
bounded by $q$. Write $\delta=\dim_H\Gamma_q$ and denote by $E_z$
the pairs with height $z$ and all other heights at most $q-1/50000$,
using digits at most 3. Use the nine-word graph for the return
estimate, so $K=K_o$ and $d>0.649110741755$.

Here is a version on intervals centered at **arbitrary** prescribed
heights $t$ close to $q$. Put $R=2|t-q|/3>0$,
$D=R^\alpha$ and $e=(R/D)^\beta$. Fix $k\ge0$,
$v_k\le\theta<\lambda$, and $\nu>0$.
Choose $\beta>0$ sufficiently small, then $\alpha>0$
sufficiently small. Work on
$$
           |z-t|\le H,\qquad H=R e^{1+\theta} .
$$

For every $z_0\in\Gamma_q$ we can fix at least
$$
              c e^{2-u_k}(D e/R)^\delta                       \tag{11}
$$
pairs of cylinders, each within $O(D)$ of $z_0$ and of scale
comparable to $R e^{1+a_k}$. They are separated on either
single side by $\gg R e^{1+a_k}$.
The heights on the designated parts of each product, obtained
by continuing the words independently in $K$, are strict maxima
in $S\cap L_3\cap M_3$, where $S$ is the support of variation of
the single-arm dimension function. They approximate **every** $z$
in the window with error at most
$$
                     C R e^{1+\lambda}(1+|\log R|)^C .         \tag{12}
$$
In the coordinates of each pair the projectivity for the height
equation is within $O(e^{b^k})$ of the identity. The pairs are
chosen before $z$ and can depend on $t,z_0$.

Except on a set coverable in the variable $(z-t)/H$ at $s$-cost
$O(R^\xi)$ for some $s<1,\xi>0$, **simultaneously for every**
$z_0$, at least half the pairs each contain a subset of $E_z$ of
Hausdorff dimension at least $2d-1-\nu$. The same lower bound
holds on each single arm. In particular
$z\in S\cap L_3\cap M_3$ off the exception. No exception is used
for (12).

### Derivation

Use [tuning after a given mark](../2026-12-29-tangencies/pasts.md#tuning-the-displacement)
and [the two periodic exits](../2026-12-29-tangencies/period.md#continuing-by-independent-tails).
For a tuning center $t_0$ with $R\le |t_0-q|\le2R$, they give
$\gg e^2(D e/R)^\delta$ pairs of prefix maps $f,g$ of scale
$h=Re$, with
$$
    \sup_J |3+f+g-t_0|\le C_1 R e^2 .
$$
The constants include the bounded rounding in the choice of the
integer $m$ in that proof. They are independent of $t_0$ in this
range. Choose $t_0=t+(C_1+2)R e^2$. This belongs to the required
annulus for $R$ small. Now
$$
              g^{-1}(t-3-f)
$$
is at coefficient distance comparable to $e$ from identity.
Indeed the absolute numerator error on $J$ is between $2R e^2$
and $(2C_1+2)R e^2$, and $|g'|\asymp h$ on $[0,1]$.
Use the same three evaluations as in (6).

The first-coordinate separation of the original pairs is
$\gg R/e$ by the tuning result. The same holds for the other
coordinate because their periodic continuations give sum $q-3$,
and each of the selected arms is within $O(R)$ of that periodic
continuation by the scale after the periodic runs.
Each pair is within $O(D)$ of $z_0$ by construction. The
[height and extension check](../2026-12-29-tangencies/period.md#guaranteeing-a-high-center)
applies to all continuations in $K$.

Apply $k$ stages of (4) on each pair. This gives (11).
For the resulting suffix words $A,B$, the projectivity
$(gF_B)^{-1}(z-3-fF_A)$ on $J$ has coefficient distance
$O(e^{b^k})$ from identity since $H/(h e^{a_k})\le e^{b^k}$.
The calculation is as in (10) with a translation in height
before the very last inverse. In particular (7) restores to
(12). The normalized heights
$(3+fF_A+gF_B-t)/(h e^{a_k})$ satisfy exactly the uniform
derivative hypotheses in the proof of the proposition.
That proof, with small parameter $e$, therefore gives the claimed
fraction at cost $O(e^\eta)$ for one original $z_0$.
Projection to either arm preserves dimension on a sum fiber.

Finally choose an $O(D)$-net of size $O(D^{-\delta})$ on
$\Gamma_q$ by its [Ahlfors regularity](../2026-12-29-tangencies/pasts.md).
Use the same pairs for all points assigned to a net point.
The total cost is $O(D^{-\delta}e^\eta)$.
Take $\alpha>0$ so small that
$(1-\alpha)\beta\eta-\alpha\delta>0$.
This proves the simultaneous assertion for an entire centered
interval with constants independent of its center.
