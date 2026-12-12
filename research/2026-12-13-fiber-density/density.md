# Density with many representations

This extends the [annulus argument for 4.1](https://github.com/K-Yamada-2002/Berstein/blob/b52b46361234d844a249608472da77a87c3586a5/research/2026-12-12-density-41/README.md)
in two ways. The [new loop estimates](README.md#the-exceptional-fiber-at-317)
give measures for the exact fiber at $31/7$ and for a common family
of independent tails at every center. A conditional measure estimate
below gives a lower bound on the dimension of the set of realizations
at the resulting heights. The analytic argument uses a
transfer-operator result and does not assume an interval in a Cantor sum.

## 1. Two estimates for digit codes

Let a finite prefix-free family of at least two nonempty ternary
words of even length act on $J=[5/19,19/24]$ by their continued
fraction maps. Choose strictly positive probabilities with sum one.
We may group any fixed number of consecutive symbols with product
weights. Below the two return generators are individually squared
before assigning probabilities. For the loop measures we justify the
orientation convention separately at the end of this section.

**Renewal.** For an increasing system write $f_w,p_w$ for a finite
composition and its probability, $\pi$ for the stationary law,
$\sigma_w(x)=-\log f_w'(x)$. After passing to a suitable fixed
generation, for tests supported in a fixed bounded $u$-interval,

$$
 \sum_w p_w G(f_w(x),\sigma_w(x)-t)
 =\chi^{-1}\iint G(y,u)\,du\,d\pi(y)
 +O(e^{-\kappa t}\|G\|_{1,N}).
 \tag{1}
$$

The sum includes the empty word. Here $\chi$ is the stationary
mean of the one-step $\sigma$, $\chi,\kappa>0$, and the norm uses
at most one spatial derivative and $N$ time derivatives including
mixed derivatives. The estimate is uniform in $x\in J$, $t>0$.

We apply [Algom, Rodriguez Hertz and Wang, *Polynomial Fourier decay and a cocycle version of Dolgopyat's method*, conditions (9)–(10) and Theorems 2.8 and 3.1](https://arxiv.org/pdf/2306.01275).
Here is the check for these codes, including very long return words.
Images are disjoint compact subintervals of the interior of $J$.
For two distinct generators $A,B$, the infinite repetitions of
their reversed digit strings give distinct points. Equality would
give equal digit strings by irrationality and uniqueness, hence
equal finite powers after taking a common multiple of the lengths.
Reversing back contradicts prefix freeness. For a long fixed
generation take two pairs of words, with first letter $A$ in the
first pair and $B$ in the second. The remaining letters in each
pair are all $A$ versus all $B$. Their bottom-row ratios $c/d$
converge to the two distinct reversed points. The logarithmic
derivative gradients $-2(c/d)/(1+(c/d)x)$ thus have separation
bounded below uniformly on $J$ within each pair. They are bounded
by 2 for **every** composition, while the largest derivative tends
to zero. This verifies (10) after affine rescaling, and all images
are disjoint as required in (9).

For clarity, apply the resolvent formula to
$P_s v(x)=\sum p_i e^{-s\sigma_i(x)}v(f_i(x))$. It has pole term
$v\mapsto\pi(v)/(\chi s)$ in $(1-P_s)^{-1}$ and an analytic remainder
of at most polynomial growth on a small vertical strip. Invert
$\widetilde G(y,s)=\int e^{su}G(y,u)\,du$ on a line with small
positive real part, using $e^{st}(1-P_s)^{-1}\widetilde G$.
The geometric series gives the left side of (1), since the order
of summation over finite codes may be reversed. Integrate by parts
in $u$ more times than the growth degree plus two. Shifting to
$\Re s=-\kappa$ then gives (1) by the residue. In particular, the
sum of the weights in a fixed bounded window of $\sigma_w(x)-t$
is uniformly bounded by using a smooth majorant.

**Uniform smoothing.** Let $\mu$ be a product-code probability
from [the loop construction](README.md#measure-used-for-either-loop-family)
with ball bound $O(h^s)$, $s>1/2$. For independent $x,z\sim\mu$ let
$\nu$ be the law of $g(x)+j(z)$, with uniformly bounded $C^2$ norms
and absolute derivatives uniformly bounded below on $J$. For a
smooth nonnegative probability kernel $\phi$ supported in $[-1,1]$,
$\phi_a(x)=a^{-1}\phi(x/a)$, there is a $\beta>0$ such that

$$
 \|\nu-\nu*\phi_a\|_{\rm TV}\ll a^\beta,\qquad 0<a<1.
 \tag{2}
$$

In particular $\nu$ has a density. The constants may depend on
the code, the bounds on the maps and the kernel. This uniformity
is important when conditioning on small cylinders. We give details
of the [smoothing argument](https://github.com/K-Yamada-2002/Berstein/blob/b52b46361234d844a249608472da77a87c3586a5/research/2026-12-12-density-41/regularity.md)
in this setting. The frequency averaging is inspired by
[Algom, Rodriguez Hertz and Wang, *Absolutely Continuous Convolutions and Projections of Fractal Measures*](https://arxiv.org/abs/2609.36035).

A uniformly bi-Lipschitz image $\omega$ of $\mu$ has
$\int_{-T}^T|\widehat\omega|^2\ll T^{1-s}$ by majorizing with
a Gaussian and using the ball bound in physical space.
Let $K$ be Schwartz with Fourier support in $1/2\le|\xi|\le2$.
We bound $\|\nu*K_R\|_1$ for $K_R(x)=R K(Rx)$ at large $R$.
Set $T=R^\epsilon$, $h=T/R$, $\Delta=T^{-2}$, with small
$\epsilon<1/3$. Stop each independent code at maximum derivative
$\ell_w\le h$ for the first time. The stopped derivatives are
comparable to $h$. Split the first stopped code as $ub$ by taking
the shortest suffix $b$ with $\ell_b\le\Delta$. This exists since
$h<\Delta$. Bounded distortion gives $\ell_b\asymp\Delta$,
$\ell_u\asymp h/\Delta$. These suffixes are prefix-free in reverse
order and their weights sum to at most one.

For a fixed $x_0\in J$ put $x_b=f_b(x_0)$, $y_u=f_u(x_b)$,
$l_u=\sigma_u(x_b)-\log(\Delta/h)$, and denote the other stopped
word by $v$. Subtract the value at $x_0$ on each arm and divide by
$h$. The frequency is now $T$. Put

$$
 A_b(x)=(f_b(x)-x_b)/\Delta,\quad
 B_v(z)=(j(f_v(z))-j(f_v(x_0)))/h .
$$

These maps are uniformly bi-Lipschitz with bounded images.
The first normalized summand is
$g'(y_u)e^{-l_u} A_b(x)+O(\Delta)$ by Taylor expansion and
$\sup|f_u''|\ll\ell_u$. The error in integral norm after convolution
is $O(T\Delta)$ by the derivative of $K_T$. All the $l_u$ lie in
a fixed compact interval. For fixed $b,v$ take the nonnegative test

$$
 G(y,l)=\psi(l)\int_{T/2\le|\xi|\le2T}
 |\widehat{(A_b)_*\mu}(g'(y)e^{-l}\xi)|^2
 |\widehat{(B_v)_*\mu}(\xi)|^2\,d\xi ,
$$

where $\psi$ is smooth, compactly supported and one on that interval.
Plancherel bounds the squared integral $L^2$ norm of the approximate
filtered density by a constant times $G(y_u,l_u)$. Enlarge the
sum over $u$ to all words. The norm in (1) is $O(T^{N+2})$ by
bounded supports. Integrating in $l$ first costs $O(T^{-s})$ for
the first factor by the Gaussian estimate and a change of variable.
The second factor integrates to $O(T^{1-s})$. Consequently the
weighted sum of squared norms is

$$
 O(T^{1-2s}+R^{-\kappa(1-3\epsilon)}T^{N+2}).
$$

The bound survives summation against $p_b p_v$. For small enough
$\epsilon$ both terms decay by a power of $R$. Cauchy–Schwarz in a
fixed bounded spatial interval containing all normalized supports
with unit margin, then in the stopped probabilities, gives power
decay in average $L^1$. Outside that interval Schwartz tails cost
$O(T^{-2})$. Adding the approximation cost $O(T^{-1})$ and taking
the triangle inequality over the original translated pairs proves
$\|\nu*K_R\|_1\ll R^{-\gamma}$ for some $\gamma>0$.
Use a smooth low-pass cutoff and its dyadic differences to sum
in $L^1$. Translating a frequency piece by at most $a$ costs
$O(\min(R^{-\gamma},aR))$ by the derivative of its kernel.
Splitting at $a^{-1/2}$ proves (2).

**Orientation of loop systems.** The free loops have even length.
For the $31/7$ system the left loop length can vary. Before choosing
probabilities take all concatenations of two loops having matching
left parity. The sum of their minimum derivative powers at $1/2$ is
at least half the square of the original sum, hence exceeds one
since the original sum exceeds $8/(2\sqrt2)$. These maps are increasing
and retain prefix freeness. Use this subsystem for (1)–(2) and for
both independent exact sequences below.


## 2. Size of almost every nonempty slice under the law

For $\nu$ in (2) let $f$ be its density. For $\nu$-almost every
$t$ the set of first coordinates $x$ in the support of the input
with $g(x)+j(z)=t$ for some allowed $z$ has Hausdorff dimension at
least $2s-1$. Here is a proof that keeps track of the small cylinders.

The estimate (2) implies $\int_{\{f>M\}}f\ll M^{-\beta}$ for large
$M$. Indeed take $a=2\|\phi\|_\infty/M$ so the smoothed density is
at most $M/2$ everywhere. Use the same stopping rule on each side
at dyadic $h\downarrow0$. Given a pair $u,v$ of stopped cylinders,
subtract the two initial values and scale by $1/h$. The conditional
sum has a density $f_{uv}$ with the same tail estimate uniformly:
the input tails are again independent with law $\mu$ and the new
coordinate maps have uniform $C^2$ bounds and lower derivative bounds.
For any $\xi>0$, the probability that the density of the normalized
pair at the sampled normalized value exceeds $h^{-\xi}$ is
$O(h^{\beta\xi})$ after averaging in $u,v$. The sum over dyadic
scales is finite.

Disintegrate the product law given the unscaled sum $t$. For almost
every $t$ we have $0<f(t)<\infty$ and a conditional probability
on the exact slice. By the density formula for each of the countably
many pairs, its mass in a pair with translation $t_{uv}$ is

$$
 \frac{p_u p_v}{h f(t)} f_{uv}((t-t_{uv})/h).
$$

By Borel–Cantelli and disintegration, almost every conditional
point therefore lies, at all sufficiently small dyadic scales, in
pairs of conditional mass at most $h^{2s-1-\xi}/f(t)$. Restrict
to a positive-mass subset with a common starting scale. An interval
of length $h$ on the first coordinate meets only boundedly many
pairs on this slice, since the second coordinate is a Lipschitz
function of the first and the two sets of stopped intervals have
bounded overlap at that scale. The projected restricted measure
thus gives dimension at least $2s-1-\xi$. Let $\xi$ decrease through
a countable sequence to zero. Bi-Lipschitz changes of either
coordinate preserve the conclusion. In the free system
$2s-1>2(16/25)-1=0.28$.

## 3. Two ways to produce signed displacements

For each of the following constructions and each sign $\tau$ we
have a fixed prefix map $H$, an increasing digit system to which
(1) applies, and smooth bi-Lipschitz seeds $X,Z:J\to J$ with
separated images. For any sufficiently long product $f_w$ the
heights are

$$
 q+H(f_w(X(x)))-H(f_w(Z(z))) .
 \tag{3}
$$

The sign of the displacement is $\tau$, and the arguments $x,z$
can be chosen independently in the support of the relevant loop
measure. The first fractional arm value is $H(f_w(X(x)))$.

**Free continuations.** Use the [certified words](../2026-12-13-rational-returns/pairs.txt)
$u,v,p_i,r_i$ for $q$. Put $H=F_u$, $T=F_v^{-1}(q-3-\cdot)H$,
$P_i=F_{p_i}$ and $Q_i=F_{r_i}$. The checks give
$T P_i=Q_i T$ projectively. Use $P_0^2,P_1^2$ as generators,
with corresponding doubled blocks on the right. The two left
words start with different digits. The attracting fixed points
$a_0,a_1$ are distinct, interior to $J$, and $T(a_i)$ is the
attracting fixed point of $Q_i$ by conjugacy. Each matched block
restores the appropriate suffix state.

Choose $i\ne j$. For $X$ take $P_i^k$ applied to a pad, four 2s
and a free tail. For $Z$ take $T^{-1}$ applied to $Q_j^k$ of a
right pad, four 2s and a free tail. More explicitly these are
$X=P_i^k F_{\text{pad}_L\,2222}$ and
$Z=T^{-1} Q_j^k F_{\text{pad}_R\,2222}$ as functions on $J$.
Use the [suffix pads](../2026-12-13-rational-returns/verification.json)
for F or S as appropriate, with S for X-type rows. As $k$ increases
the two maps converge uniformly to the distinct $a_i,a_j$. In
particular the inverse is regular on the indicated cylinder for
large $k$. Fix such a $k$. Exchange the indices as needed for the
sign after applying $H$. The right prefix followed by the matched
returns gives fractional value $q-3-H(f_w(Z(z)))$. This proves
(3). The height difference tends to zero uniformly in the inputs
as the product length increases. The [free-tail guard](README.md#a-large-independent-family-of-free-tails)
then gives membership in $S$ with strict central maximum.

**Exact continuations at $31/7$.** Take $H$ to be the fixed left
prefix leading to the loop vertex. Use the increasing subsystem
from Section 1 and let $X,Z$ be two different generators of that
subsystem. Take $f_w$ from the same system. Both left values are
then in $D$ and their complementary right values are available.
One may interchange the two seeds. This gives (3) in
$(q+D-D)\cap S$ once the displacement is below $0.01$.

## 4. Filling length in an annulus

Fix $\tau$ and put $\delta=\sqrt r$. Choose a power $b$ of one
generator in (1) by stopping at maximum derivative $\le\delta$.
Then $b'\asymp\delta$ uniformly, $|b''|\ll\delta$. Insert $b$
between $f_w$ and the seeds in (3). For fixed $x_0\in J$ put
$y=b(x_0)$, $D_r=(b(X(x))-b(Z(z)))/\delta$ and
$t=\log(\delta/r)$. In a fixed bounded window of
$l_w=\sigma_w(y)-t$, Taylor expansion gives

$$
 Y_w=\frac{\tau}{r}\big[H(f_w(b(X(x))))-H(f_w(b(Z(z))))\big]
 =e^{-l_w}\tau H'(f_w(y))D_r+O(\delta).
$$

Indeed $f_w'(y)=(r/\delta)e^{-l_w}$ and $|f_w''|\ll f_w'(y)$.
For $v\in J$ put $C_r(v)=\tau H'(v)D_r$. It is bounded above
and away from zero, with bounded first derivative. Each of the
two true summands in $Y_w$, after centering at $H(f_w(y))$ with
the appropriate sign and scale, has uniformly bounded $C^2$ norm
and absolute derivative bounded below. Thus (2) and Section 2 apply.

Choose a smooth nonnegative compactly supported cutoff $\psi$ equal
to one on all $\log(C_r(v)/a)$, $1/2\le a\le3$. Form the measure

$$
 \rho_r=\sum_w p_w\psi(l_w)\operatorname{Law}(Y_w).
$$

It has bounded mass by (1), so (2) gives a smoothing error in total
variation $O(h^\beta)$ at scale $h$. Each component is carried by
normalized heights of the required type. In the free case Section 2
ensures that, up to a null set for that component, the actual left
values have dimension above 0.28 on the corresponding slice. For
fixed $r$ the sum has finitely many terms because the cocycle grows
at least linearly.

At $a\in[1,2]$, replace $Y_w$ by its leading term in the smoothed
density, at cost $O(\delta h^{-2})$. Conditional on the seeds,
use (1) with $G(v,l)=\psi(l)\phi_h(a-e^{-l}C_r(v))$.
Its mixed norm is $O(h^{-N-2})$. Substitution $u=e^{-l}C_r(v)$
gives uniformly in the seeds

$$
 (\rho_r*\phi_h)(a)
 =\frac1\chi\int_0^\infty\phi_h(a-u)\frac{du}{u}
 +O(\delta h^{-2}+e^{-\kappa t}h^{-N-2}).
$$

Take $h=r^\theta$ with $0<\theta<\min(1/4,\kappa/(2N+4))$.
The smoothed density is bounded below by a positive constant on
$[1,2]$ for small enough $r$. A full $\rho_r$-measure subset of
the required heights therefore misses at most $O(h^\beta)$ of the
normalized length, by total variation. Equivalently one may take
a Borel full-measure subset from the disintegration argument and
bound the outer length of its complement. Rescale and sum over
both signs and dyadic annuli of radii $r/2,r/4,\ldots$. This gives
the bounds with $\eta=\theta\beta>0$. Take the minimum exponent
over the finite list. A gap starting at distance $d$ cannot have
width $\ge d$ for small $d$, by applying the bound at radius $2d$.
It is then wholly inside that radius, giving the claimed width
estimate.
