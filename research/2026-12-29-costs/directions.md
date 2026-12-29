# Exact dimension of the fast directions

Use the [two families](centers.md), either at a marked point
or on the diagonal, and write $\delta$ for the corresponding
dimension. Work in any nonempty open interval $J_1$ with closure
inside $(0,\infty)$. Take a compact range $J_0$ with $J_1$
strictly inside. The same formulas then hold locally throughout
$(0,\infty)$ by countable exhaustion. One may prescribe any
infinite subsequence of $M=2^j$ throughout.

## A limsup set of genuine centers

For any fixed $\lambda\ge 2-\delta$, the set of $\theta\in J_1$
such that
$$
             |\theta-\theta_W|<M^{-\lambda}
                   \quad\text{for some }W                         \tag{17}
$$
for infinitely many $M$ has Hausdorff dimension exactly
$\delta/\lambda$. For a marked point this uses actual heights
in $S\cap L_3\cap M_3$. For example with $\lambda=2$ the mark
is within $R^3$ of $q\pm R\theta$, with reduced denominator
comparable to $1/R$. This does not require the latter number
itself to belong to either spectrum.

The upper bound follows by summing the $\tau$ powers of the
diameters for any $\tau>\delta/\lambda$, using $O(M^\delta)$
centers. Here is a direct lower bound that also works for
**countable intersections** of these sets in a common $J_1$,
with possibly different exponents, signs, base points, graphs
and infinite subsequences. The dimension of the intersection
is the infimum of the individual dimensions.

Take $0<t$ below this infimum. Start with a smooth probability
density compactly supported in $J_1$. At each stage choose a
member of the family, scheduling each infinitely often. For
the member in use write $w(x)=c x^{-1-\delta}$ for the positive
local density in the [weak limit](centers.md#concentration-in-short-windows).
For the current continuous probability density $p$ replace
$p(x)\,dx$ by
$$
             c_M \frac{p(x)}{w(x)}\,d\mu_M(x)
$$
with the smoothing of [estimate (16)](energy.md#smoothing-at-a-much-finer-scale),
and normalizing constant $c_M$. This has continuous density
supported inside the old support and the union (17) at $M$.
It converges weakly to $p(x)\,dx$ as $M$ tends to infinity in
the prescribed subsequence, since smoothing preserves the weak
limit and $c_M\to1$.

Choose $t<s<\delta/\lambda$ for this step. With $p$ fixed, the
new measures have bounded $s$-energy by (16), since the multiplying
factor is bounded. Their $t$-energies thus converge to the old
$t$-energy. Indeed truncate the kernel continuously at height
$a^{-t}$ and bound the remainder by $a^{s-t} I_s$. We can
therefore take $M$ larger than every previous choice with the
increase in $t$-energy at step $k$ at most $2^{-k}$.
Any weak subsequential limit of this nested construction is a
probability measure supported in the required intersection and
has finite $t$-energy by lower semicontinuity. Its potential
$\int |x-y|^{-t}d\mu(y)$ is bounded by a finite constant on a
set of positive measure. On that set balls of radius $a$ have
mass $O(a^t)$, giving the claimed lower bound by covering and
letting $t$ increase. If the infimum is zero only the upper bound
is needed.

All the center limsup sets are dense $G_\delta$ sets by weak
convergence and positivity of the limiting density. Their
countable intersection also has packing dimension 1. Indeed a
countable cover by sets of upper box dimension strictly less
than 1 would be meagre, since the closure of each such set
has empty interior. Use the countable-cover definition of packing
dimension.

## Returns at the largest possible word scale

Fix a sign and let $G=C\pm R\theta N$, where $N_{12}=1$
and the other entries are zero. Use [condition (1)](cut.md)
in the [marked or diagonal setting](budget.md), with the graph
hypotheses of the respective [center construction](centers.md).
For $1-\delta/2\le b\le1$ set $u=R^b$ and require
$$
                        \ell_A\gg R u .                         \tag{18}
$$
By the cut lemma this is equivalent to $\ell_A\asymp R u$.
Allow arbitrary fixed constants and finite lists of rational
matrices in (1) and the cap condition. The directions admitting
such a return infinitely often have
$$
          \boxed{\displaystyle\dim_H=\frac{\delta}{2b},
                     \qquad \dim_P=1.}                         \tag{19}
$$
For $b>1$ there are no such directions by the
[integer restriction](grid.md). For smaller positive $b$ the
upper bound $\min(1,\delta/(2b))$ still holds, and the
center construction gives dimension at least $\delta/(2-\delta)$
when $b<1-\delta/2$.

For the upper bound use (6) at $S\asymp R u$ and take a
countable union over integer comparison constants and rational
lists. For the lower bound we show that (17) with $\lambda=2b$
suffices whenever $0<b\le1$. Thus (19) follows, and the
countable intersection statement holds for (19) as well.
The use of an arbitrary infinite subsequence costs nothing.

In case I take the [completed words](sharp.md#matching-lower-bounds)
of the actual mark $r=q\pm R\theta_W$. Their word scales are
comparable to $R^2$ and
$$
   (B')^{-1}(C\pm R\theta_W N) A'=T_{-(r-4)}.
$$
In case II take $A',B'$ from the first translation identity
in [the diagonal construction](centers.md#ii-diagonal-translations).
They have scales comparable to $R^2$ with
$(B')^{-1}(I\pm R\theta_W N) A'=I+O(R)$.
Thus in both cases the middle matrix is $F_0+O(R)$ for a fixed
rational $F_0$ of determinant one.

Remove suffixes $L,M'$ of scales comparable to $R/u$ to
obtain $A'=A L,\ B'=B M'$. Take empty suffixes for $b=1$.
The remaining scales are comparable to $R u$, and
$$
 \begin{aligned}
 B^{-1}G A
   &= M'F_0 L^{-1}+O(R/(R/u))+O(Ru^2/(Ru))\\
   &= M'F_0 L^{-1}+O(u).
 \end{aligned}
$$
The first error propagates the original middle error. The second
uses (17), that is, a translation displacement of at most $R u^2$.
For boundedness of the left side use the actual matching tails
at the center. Their two prefix fractions match under $G$ to
$O(R u)$, so all four cross determinants are bounded as in the
[cut lemma](cut.md#cut-lemma). Consequently $M' F_0 L^{-1}$
comes from a single finite rational list, including as $b$
varies, by bounded denominators. Nontriviality follows from
$\lVert B^{-1}(G-C)A\rVert\asymp1/u$. The guard for I is the
actual mark, which has height at most $q+C_3R$ for sufficiently
large fixed $C_3$. Both words in II start legal paths.
This proves the lower bounds.

The cap condition and the middle matrix test at the displaced
parameter have different roles. The first uses the bilateral
witness at the center. The second tests a return at $\theta$
without requiring the completed witness to have that displaced
height. Thus even a dense set of fast directions here does not
give a full interval near $q$.
