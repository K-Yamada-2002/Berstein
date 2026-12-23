# A sufficient single-band test for an interval around 4.1

This is a conditional reduction. Existence of the uniform band below remains **unproved**.
No size or location near 4.1 has to be prescribed for that band.

Use the [guarded arms](../2026-11-27-tight-4p1/README.md) with bans
131, 2132, 3132, 2312, 2313. A word avoiding them is called legal.
Take finite words $u,v$ for which $222u,222v$ are legal. Let $K_u$
be the continued fractions of all infinite continuations after $222u$
that keep the arm legal, with the prefix omitted from the value.
Define $K_v$ likewise. Put $P_a(t)=t/(1+at)$ and
$R_u=F_{\operatorname{rev}(u)}([0,1])$.

**Sufficient test.** Suppose some fixed signs $s_1,s_2\in\{-1,1\}$,
nonempty open interval $O\subset(0,\infty)$ and fixed compact interval
$E$ of positive length satisfy

$$
 E\subset s_1 P_a(K_u)+\lambda s_2 P_b(K_v)
 \quad(a\in R_u,\ b\in R_v,\ \lambda\in O).
 \tag{7}
$$

Then $41/10$ is interior to $L_3\cap M_3$. One may use smaller compact
sets of continuations in the test. A uniform band with continuously
varying endpoints and positive width at an accessible interior parameter
also suffices after shrinking to a box where it has a common subinterval
and ensuring the suffix ranges fit the box.

## Why a single box works

For a prefix $w$ with bottom matrix row $(c,d)$,

$$
 F_w(t)=F_w(0)+(-1)^{|w|}d^{-2}P_{c/d}(t).
$$

The shape $c/d$ is the reversed continued fraction. A suffix $u$
puts it in $R_u$ irrespective of earlier digits. In the
[pinned verifier](../../upstream/Markov_interior/old/PROOF.md) ratios
are measured at extremal tails. At tails $\xi_1,\xi_2$ their ratio is
$\lambda(1+a\xi_1)^2/(1+b\xi_2)^2$ when $\lambda$ is the ratio of
the absolute derivatives at zero. This conversion matters for (7).

Take the two pairs of seeds in [the density proof](README.md), one
pair for each side. Immediately after their left and right prefixes
($1212$ or $122$, and $2112$), respectively append

$$
 11\,1^i\,222u,\qquad 11\,2^j\,222v
$$

before the free tails. Both $i,j$ can independently be restricted to
a parity giving signs $s_1,s_2$. In the matched chart apply
$h=H_A^{2n}H_B^{2m}$ to both the left coordinate and the reflected
right coordinate. This inserts even-length binary blocks immediately
after $12$ and $21$ respectively, so it preserves both signs.
On each side the new physical displacement is still
$h(X)-h(Z)$ with the corresponding sign. In fact $F_{11}([0,1])$
lies in $J$, so the seed separation even holds at continuation zero.

Write $\lambda_A,\lambda_B$ for the attracting derivatives of the
squared returns. By the [independent unit calculation](../2026-11-26-relative-log-mesh/README.md)
they are $(18+5\sqrt{13})^{-4},(68+5\sqrt{185})^{-4}$ with irrational
log ratio. For $i,j$ fixed, dividing the displacement by
$D_{nm}=\lambda_A^n\lambda_B^m$ gives a limit in $C^1$ on the two
continuation variables in $[0,1]$, with nonzero partial derivatives
and strict fixed sign of the value. To see this, for any one of the
two increasing contractions $G$ with fixed points $p,p'$ (attracting
and repelling), set $k(x)=(x-p)/(x-p')$. Then
$G^n(x)=k^{-1}(\lambda^n k(x))$. The repeller is outside the interval,
and a repeller at infinity permits $k(x)=x-p$. Hence
$(G^n)'/\lambda^n$ converges uniformly to a strictly positive smooth
function. By the chain rule $h'/D_{nm}$ converges uniformly to the
product of the outer limiting derivative evaluated at the inner
attractor and the inner limiting derivative. Integrate from $Z$ to $X$
to get the asserted displacement limit.

In particular the limiting ratio of absolute continuation derivatives
at zero, right over left, is positive. As $i,j\to\infty$ it is

$$
 c_0\,\frac{(1+\sqrt2)^{-2j}}{((1+\sqrt5)/2)^{-2i}}\,(1+o(1)),
 \qquad c_0>0 .
$$

Indeed apply the same fixed-point computation to the two digit runs,
now taking absolute derivatives. The other fixed maps have nonzero
derivatives and their arguments converge. The logarithms of the units
have irrational ratio because a common positive power would be a
rational unit greater than one in two distinct quadratic fields.
By irrational rotation, even with the chosen parities, arbitrarily
large $i,j$ put this limit strictly inside $O$. Fix such $i,j$.

For all sufficiently large $n,m$ the actual ratio lies in $O$.
Apply (7) and the prefix identity. The normalized displacement set
contains the translate of $E$ by the normalized displacement at
$(0,0)$ after scaling $E$ by the normalized absolute left derivative
there. Both coefficients converge and the scale limit is positive.
Thus on the chosen side there is a fixed interval of absolute distances
$[a_0,b_0]$, $0<a_0<b_0$, covered after normalization for every
sufficiently large $n,m$.

The intervals $D_{nm}[a_0,b_0]$ cover all small positive distances.
Indeed, modulo $-\log\lambda_A$ a finite segment of multiples of
$-\log\lambda_B$, starting beyond the required threshold, has all
circular gaps below $\log(b_0/a_0)$ by irrational rotation. For every
large enough target logarithm, one of these residues works with a
sufficiently large $n$. Apply the construction on each side and include
the known central value $q$.

## Guard and gluing

The binary parts up to the runs of three 2s meet the legal suffixes
safely because none of the bans can cross the entire separator. All
noncentral 3s are at distance at least three from the mark. The
[exact radius-two check](verify.py) gives upper bound $139957/34155$
using $[5/19,19/24]$ on the unseen tails. This is below 4.097702,
so it suffices to shrink the resulting neighborhood. The other digits
are below 3.6. Any long legal arm can be followed by all 2s, inserting
a 3 after suffix 213 or 313 and a 1 after 231, with no insertion
otherwise. The check tests every legal three-digit suffix. Hence the
long-block gluing for $L_3$ also works, since radius-two windows at
the joins see legal arms or their reflections and long runs of 2s.
This completes the implication. Verifying (7) would still require
a genuine infinite cover, including closure and parameter coverage.
