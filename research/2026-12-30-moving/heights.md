# Simultaneous height sublevels

Use the notation in the [statement](README.md).
Write $X_t$ for the two-sided shift on which every Perron height
is at most $t$, and $d(t)$ for its one-arm dimension (zero if
empty). By [Moreira, Theorem 1(i)](https://arxiv.org/pdf/1612.05782#page=3)
this is also the Hausdorff dimension of the Lagrange sublevel
$\lambda(x)\le t$ and is continuous. It is the quantity denoted by
capital $D$ there. For clarity, to compare the two definitions,
a projected arm of $X_t$ has $\lambda\le t$. Conversely at each
fixed word length every sufficiently late word in an expansion
with $\lambda\le t$ occurs in $X_t$. Otherwise a repeated
offending word gives a two-sided limit contradicting the bound
on heights. The digits are eventually bounded, and the difference
between a long finite past and any extension tends to zero.
Thus the Lagrange sublevel is covered by countably many finite
prefixes followed by paths in each outer word approximation.
Their dimensions decrease to $d(t)$ by the
[continuant pressure criterion](../2026-12-28-components/support.md#1-dimension-facts),
which also gives equality of upper box and Hausdorff dimensions
for compact forward projections. Moreira's identification of
the arm and spectral dimensions gives
$\dim_H(M\cap(-\infty,t))=\min(1,2d(t))$.

## A height bound at the cut

With $x=[0;a_1,\ldots]$, $y=-a_0-[0;a_{-1},\ldots]$, the
height at the cut is $u=x-y>1$. The [two-endpoint test](../2026-12-30-two-lattices/orbits.md)
can be used also when the cap $t$ is only 3 or greater.
Recall
$$
 m(x,y)=\sup_{(p,q)=1}\frac{|x-y|}{|(p-qx)(p-qy)|}.
$$
At the convergents on either side the corresponding values are
the Perron heights by unimodular change of cut. The row $q=0$
gives $u$. For $q\ge1$ take the nearer endpoint, say $x$,
and distance $v=|x-p/q|$. Outside the segment the value
is at most $1/(q^2v)$, so a violation above 3 must use a
convergent by Legendre's criterion. Inside, $v\le u/2$.
For $q\ge2$ and $v\ge 1/(2q^2)$ the value is at most
$2/(1-1/(2q^2u))\le16/7$. For $q=1$ an interior integer
is either 0, a convergent, or at distance greater than 1
from $x$, giving at most 2. Reflect and translate by
$z\mapsto-z-a_0$ to treat $y$. Thus a word in $X_t$ gives
$m(x,y)\le t$ when $t\ge3$.

For any two different irrational endpoints, both individual
Lagrange values are at most $m(x,y)$. Apply the row formula to
the ordinary approximants of one endpoint, taking $p/q$ tending
to it. The ratio between the row value and $1/(q|qx-p|)$ tends
to one. This direction requires no lower bound on $t$.

## Lower bound on the fibers

Fix $a,b$ with $d(a)+d(b)>1$. Both dimensions are positive
because each finite-alphabet dimension is strictly less than 1.
Thus both caps exceed 3 by Moreira's theorem. For each cap $t$
choose $v<t$ with $d(v)$ arbitrarily close to $d(t)$. For a
sufficiently long word list from $X_v$, the finite-type shift
allowing just these words lies in $X_{t'}$ for some $t'<t$ by
uniform contraction at a centered window. It has a strongly
connected component of dimension at least $d(v)$. Represent it
with a finite word graph using the appended digit as label.

At one vertex take all sufficiently long loops of a single even
length along a suitable subsequence. For $0<D<d(v)$ we can
ensure that their words $w$ give
$\sum_w (\min F_w')^D>1$ and that the same is true for their
reversals. Indeed [the loop count and continuant bounds](../2026-12-28-components/support.md#1-dimension-facts)
give exponential surplus at $D$, and reversing preserves
the continuant. Alternatively close paths by connectors of
bounded lengths, pigeonhole lengths and pair loops if necessary.
A loop from the specified state is determined by the word.
Use the probability proportional to $(\min F_w')^D$ in each
system separately. The reversed loops read outward in the
past. Independent choices of the two arms give valid bilateral
words because both paths meet at that vertex. The past endpoint
is obtained from the reversed fractions by $z\mapsto-1/z$.
Fix one initial loop on each side so all coordinate changes are
smooth embeddings of the whole parameter interval.

Apply the [simultaneous contact result](windows.md) to the two
pairs. Let
$$
                         e=d(a)+d(b)-1 .
$$
For every $\epsilon>0$ we can take the two block exponents
close enough to $d(a),d(b)$ and the loss $\zeta$ small enough
to get two independent contact sets of dimension at least
$e-\epsilon$. Their product gives ordered endpoints $(x,y)$
with $m(x,y)<a$ and $m(gx,gy)<b$ by invariance under the
two integer changes. The product has Hausdorff dimension at
least $2(e-\epsilon)$ by the product lower bound. Each first
endpoint satisfies $\lambda(x)<a,\lambda(gx)<b$. The loss
estimate holds off a parameter set of dimension strictly below
$p$, possibly depending on the specified tolerance.

## Upper bound in every varying family

For either choice of weak or strict caps write
$E_g=\{x:\lambda(x)\le a,\ \lambda(gx)\le b\}$ using weak
inequalities for the larger set. Rationals and poles are
excluded. Put $e_+=\max(e,0)$.
For a parameter $u$ at which the derivative of $g$ is nonzero
choose a first varying parameter $u_1$. At most two input
points are stationary in this direction, since the projective
velocity is a nonzero quadratic vector field. For the rest solve
$g(u)x=y$ for $u_1$ on countably many smooth charts. Use bounded
compact subcharts, writing $z$ for the other $p-1$ parameters.
Cover the two Lagrange sublevels as above by countably many
compact sets of upper box dimensions at most $d(a)+\nu$ and
$d(b)+\nu$ with $\nu>0$ arbitrarily small, using the same
prescribed tolerance on every chart.

The incidence set $(u,x)$ on each such piece is a Lipschitz
image of a subset of the product of these two sets and the
$z$-box. Its covering number at scale $h$ is at most
$O(h^{-p-e-3\nu})$. In a dyadic grid, the number of parameter
cubes over which at least $h^{-e_+-\epsilon}$ intervals in
$x$ are used is $O(h^{-p+\epsilon-3\nu})$. Take $3\nu<\epsilon/2$.
Outside the limsup the upper box dimension of that piece of
the fiber is at most $e_++\epsilon$ (rescale constants if needed).
The limsup has dimension at most $p-\epsilon/2$ for small
$\epsilon$. By countable stability the packing dimension of
$E_g$ obeys the same upper bound $e_++\epsilon$ outside an
exception of dimension strictly below $p$, adding the finite
stationary set. If $e<0$, even the projection of all nonstationary
pieces has dimension strictly below $p$ by taking $3\nu<-e$.

The ordered endpoint set with the two Markov bounds is a
subset of $E_g^2$. Its packing dimension is at most twice
the one-coordinate packing dimension by the product inequality.
This proves the claimed upper estimates. For exact dimensions
simultaneously at every pair of real caps, intersect the
full-measure sets for rational caps and a sequence of errors
tending to zero. Use continuity of $d$, monotonicity and strict
inner bounds. The dimension deficit of the exceptional parameter
set is asserted for fixed caps and tolerance only.

## What happens at the infimum

Assume that at every parameter a varying direction can be
chosen with no stationary irrational point having irrational
image. This holds for translations, nonzero dilations and
the full group. Write
$$
           \tau=\inf\{t:d(t)>1/2\}.
$$
At any $t<\tau$, choose $t<v<\tau$ and take an outer finite-type
approximation of $X_t$ inside $X_v$. It covers eventual expansions
with $\lambda\le t$ up to countably many finite prefixes, as
above. Each path eventually remains in a single strongly connected
component. All such components have dimension at most $1/2$.
Use the same implicit charts as before for $g(u)x=y$. At fixed
$z$, the two partial derivatives of the solution $u_1=f(x,y,z)$
in $x,y$ are nonzero by the implicit function theorem and the
nonzero derivative of a projectivity. Finite prefix changes
preserve this. A product with dimension sum below one has
null image on the line. At equality use the
[critical finite-graph lemma](critical.md), restricting to
cylinders within the chart. Thus for every fixed $z$ the bad
parameters in this chart form a null set on the line. Fubini
applies by taking compact pieces first. Countably many choices
including rational $t<\tau$ prove that almost surely no first
endpoint has both Lagrange values strictly below $\tau$.
We may make the direction choice locally from a countable
family by working on the incidence set at points where some
coordinate derivative at $x$ is nonzero.

For every $t>\tau$ the lower estimate gives simultaneous
ordered pairs with both Markov heights strictly below $t$ for
almost every parameter. By the preceding one-sided bound the
two infima in the [statement](README.md) coincide with $\tau$.
No assertion of attainment at $\tau$ is used.
