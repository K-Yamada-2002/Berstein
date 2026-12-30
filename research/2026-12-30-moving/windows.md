# Simultaneous contacts in moving families

Work on the projective line. For $i=1,2$ let $K_i^+,K_i^-$ be
two block Cantor sets of the type in the [slicing lemma](slices.md),
mapped by fixed smooth embeddings to real intervals. We may restrict
them to fixed initial cylinders. The minus interval lies strictly
to the left of the plus interval for each $i$. The exponents in the
Bernoulli bounds are $D_i$ for each sign and $D_1+D_2>1$.
Set
$$
 \mathcal P_i=\bigcup_{\gamma\in\Gamma}
           \gamma(K_i^+\times K_i^-),\qquad
 \Gamma=\mathrm{PGL}_2(\mathbb Z)
$$
using integer unimodular matrices and the diagonal action.

**Claim.** Let $g$ be a $C^2$ family of real projectivities on
an open subset of $\mathbb R^p$, with derivative of rank at
least one everywhere. For $0<\zeta<D_1+D_2-1$, outside a set
of Hausdorff dimension strictly below $p$, there are
$\gamma_1,\gamma_2\in\Gamma$ such that for **both** signs
$$
 \dim_H\{x\in K_1^\pm:\gamma_1^{-1}g\gamma_2 x\in K_2^\pm\}
                  \ge D_1+D_2-1-\zeta.                        \tag{1}
$$
In particular $\mathcal P_1\cap g^{-1}\mathcal P_2$ contains a
product after one common change of coordinates. The dimension
loss in the exceptional set can be taken uniformly on countably
many local parameter boxes for fixed $p$, systems and $\zeta$.

## Selecting a target for the orbit estimate

Use a chart
$$
 H(x)=b+a\,p_c(x),\qquad p_c(x)=x/(1+cx)
$$
with $c$ near zero, $a$ positive and bounded away from zero.
Choose independent $x\in K_1^+$, $y\in K_1^-$, $u\in K_2^+$,
$v\in K_2^-$ by their Bernoulli laws and an independent uniform
$c$ in a sufficiently small interval around zero. Put
$$
       a=\frac{u-v}{p_c(x)-p_c(y)},\qquad b=u-a p_c(x).
$$
Separation gives the bounds on $a$, and all parameters stay
bounded. This triple has an absolutely continuous law.
Given $x,u,c$, the two partials of $a$ in $y,v$ are bounded
away from zero. The [two-system smoothing estimate](slices.md#smoothing-including-two-different-systems)
gives absolute continuity in $a$. Thus the joint law in
$(x,u,a,c)$ is absolutely continuous relative to the product
of the first two laws and Lebesgue measure in $a,c$. For fixed
$a,c$ use the same estimate for $u-a p_c(x)$. This proves the
assertion without assuming independence of the two contact events.

For fixed $a,c$ and either sign set
$$
       L^\pm=K_2^\pm-a p_c(K_1^\pm).
$$
In a bounded interval containing both sets in its interior,
the complementary lengths have finite sum of $s$ powers for
some $s<1$. In fact if the middle half of a test interval $I$
misses the set, record it and continue on the two outer quarters.
Otherwise take a contact in the middle half and stop both codes
at scale $\epsilon |I|$ with fixed small $\epsilon$. The entire
difference image lies in $I$. After rescaling to $I$ the
parameter lemma with $m=1$ applies uniformly. The rejected
intervals have relative $s$-power sum at most $\theta<1$ and
the rest lies in $L^\pm$. Continue on the rejected intervals.
Increase $s$ to accommodate the two outer quarters if needed.
Infinite paths have length measure zero by geometric decay.
Each complementary interval is covered up to a null set by
recorded open intervals inside it. Use subadditivity of the
power and geometric summation.

Choose $\delta>0$ with $s(1+\delta)<1$. For Lebesgue almost
every $b\in L^\pm$ every point within distance $C_0r$ of $b$
is within $O(r^{1+\delta})$ of $L^\pm$, for all small $r$.
At dyadic $r$ those $b$ seeing a gap of length at least
$r^{1+\delta}$ cost $O_{C_0}(r^{1-s(1+\delta)})$ in length
by counting gaps and strips at their ends. Use Borel–Cantelli
and compare consecutive radii. We can require this for every
positive integer $C_0$. These tests are measurable by compactness
and continuity of the parameterized sets, equivalently by testing
distances at a countable dense set of offsets.

Our triple belongs to **both** contact conditions by construction.
By absolute continuity and Fubini there is a single triple with
the last estimate for both signs. Fix it and a determinant-one
representative $H_0$. For every $|q|\le C_0r$, $u_q H_0$, where
$u_q(x)=x+q$, has contacts up to error $O(r^{1+\delta})$ for
both tests. This is only an approximation at the translated target.

## From approximate contacts to a small cover of failures

Localize and lift $g$ to determinant one, composing on the left
with an integer reflection if needed. Use the
[controlled orbit lemma](orbit.md), renumbering coordinates
so that the varying direction is the first. For $T=R^B$ and
$r=R^{-\beta}$ choose $\beta>0$ so small that
$\beta(1+\delta)<\kappa$. On a good box about $z$ of side $r/T$
use coordinates $w=T(\,\cdot-z)$ with $|w|_\infty\le r/2$.
By (1) of the orbit lemma,
$H(w)=\gamma_1^{-1}g(z+w/T)\gamma_2$ has both contacts to
error $O(r^{1+\delta})$. On the input intervals $H(w)x$ has
bounded second derivatives, and its partials in $x,w_1$ are
bounded above and away from zero in absolute value. This uses
the choice of $H_0$ and the directional conclusion of the lemma.

Consider either sign. In **every** subcube of side
$h\ge C r^{1+\delta}$ in $w$ coordinates choose an approximate
contact at its center. Take $C$ large. Stop both arms at sizes
$\epsilon h$ about this contact and restrict the last $p-1$
parameters to a central cube of relative side $\epsilon$.
For sufficiently small $\epsilon$ the equation $H(w)x=u$
has a unique solution $w_1$ inside the middle half of its
range for all arguments in these cylinders and all restricted
parameters. At the central $w_1$ its residual is at most
$O(\epsilon h)+O(r^{1+\delta})$, less than one quarter of
$h$ times the lower partial bound. Use the mean value theorem.
This holds on the full cylinder intervals as well.

Normalize the output cube and the two input cylinders.
The implicit function now satisfies the bounds of the
[parameter lemma](slices.md#a-parameter-version).
For the first partials use the derivatives of the stopped
fraction maps comparable to $h$ throughout, and division by
$h$ in the output. The second derivative bounds follow from
bounded distortion. At fixed parameters the exact slice projects
bi-Lipschitzly onto its first coordinate, being in the graph of
a smooth projectivity on these cylinders. Failure of (1) is
therefore confined to the rejected cubes, with relative $s'$-power
sum at most $\theta'<1$ for some $s'<p$.

Repeat on rejected cubes down to side $C r^{1+\delta}$, stopping
immediately on smaller cubes. There is no infinite branch above
that size. The resulting cover has sum of $s'$ powers at most
$r^{s'}$ and maximal side $C r^{1+\delta}$. Use the union of
the two covers for failure of either test, taking the larger of
the two exponents.

## Dimension and uniformity

Cover all good centers in a bounded parameter box by
$O((T/r)^p)$ of the original boxes centered at good points,
by first partitioning at side $r/(4T)$. In the original
coordinates the sum of $(p-\eta)$ powers is therefore
$$
 \ll (T/r)^p T^{-(p-\eta)}r^{s'}
             (r^{1+\delta})^{p-\eta-s'}
       = (T/r)^\eta r^{\delta(p-\eta-s')}.                       \tag{2}
$$
For sufficiently small $\eta>0$ this tends to zero. The
periodic alternatives in the [orbit lemma](orbit.md) give the
same conclusion with their separate cover. All diameters tend
to zero, proving the dimension estimate.

To justify uniformity on a countable exhaustion, normalize each
local domain before using the orbit lemma. At its center let $M$
be the largest norm of a logarithmic partial derivative of $g$.
Use that direction as the first and divide all input increments
by $M$. Shrink the box as needed. Then all $Z_j$ have norms
at most 2 and $\|Z_1\|\ge1/2$ there. Use the same finite choice
of $L$ and the same leading bounds throughout. The $C^2$ error
in (1) of the orbit lemma only has to tend to zero with its
indicated exponent on each individual box. The rescaled bounds
for the implicit maps and $s'$ are now uniform. The Sobolev
and volume exponents and the target $H_0$ are fixed. Thresholds
for large $R$ may vary with the box. The same $\eta$ works
in (2) and the periodic alternative on all the boxes.
