# Integer vectors near a minimum of an indefinite form

Take $t$ as in [the Poisson result](poisson.md), two arms
$x,y$ with law $\pi_t$ and $3+x+y=t$. Write
$$
        F(p,q)=(p-qx)(p-q(x-t)),\qquad (p,q)\in\mathbb Z^2 .
$$
These are real forms of discriminant $t^2$, with absolute
minimum 1 realized at $(1,0)$. We count $q>0$ only,
so the overall change of sign of a vector is not counted
twice. All other primitive vectors have absolute value
strictly above 1 almost surely. This last assertion uses
the two vectors $\pm(1,0)$ as the distinguished pair.

## 1. Limiting law and almost sure bounds

As $Q\to\infty$ consider the points
$$
             \left(\frac{\log q}{\log Q},
                       (|F(p,q)|-1)\log Q\right),
                \qquad q>0,\ p\in\mathbb Z.                    \tag{17}
$$
On bounded rectangles of the nonnegative quadrant, these
give a Poisson point process in the limit, of intensity
**$4t d'(t)$** times area. Moreover the four choices of
nearest root ($x$ or $x-t$) and sign of $F$ give independent
limiting processes, each of intensity $t d'(t)$.
In particular, with
$$
       U_Q=\min_{1\le q\le Q,\ p\in\mathbb Z}(|F(p,q)|-1),
                 \qquad \Gamma=4t d'(t),
$$
the law of $\Gamma(\log Q) U_Q$ tends to the unit
exponential distribution. Almost surely,
$$
     \liminf_{Q\to\infty}
       \frac{\log(\Gamma(\log Q) U_Q)}{\log\log\log Q}=-1,
     \qquad
     \limsup_{Q\to\infty}
       \frac{\Gamma(\log Q) U_Q}{\log\log\log Q}=1 .             \tag{18}
$$
For comparison with fixed thresholds, for every fixed
$u>0$ almost surely the number of $q\ge2,\ q\le Q$ and
$p\in\mathbb Z$ with $|F(p,q)|\le 1+u/\log q$ is
asymptotic to $\Gamma u\log\log Q$. This statement can
be made simultaneous in $u$ by monotonicity.

## 2. Correspondence and denominator time

On every fixed bounded range of the second coordinate in
(17), for large $Q$ one has $|F|\le 11/10$. Such a vector
is primitive by homogeneity. By
[the cut identity and Legendre's criterion](../2026-12-28-forms/criterion.md#1-all-denominators),
$p/q$ is a convergent to $x$ or $-3-p/q$ is a convergent
to $y$. Use $0/1$ for the empty prefix in each case.
The possibilities are disjoint, with respective nearest
roots $x$ and $x-t$. Convergents of one infinite continued
fraction are distinct even when the first two denominators
are both 1. For a site at distance $j\ge1$ on either
side take the convergent of the preceding $j-1$ digits
on that arm. Its denominator is denoted $q_{j-1}$,
with the arm understood. The corresponding absolute value
and sign satisfy
$$
        |F|-1=\frac{g_{\pm j}}{t-g_{\pm j}},\qquad
                 \operatorname{sgn} F=(-1)^j.                 \tag{19}
$$
In fact the convergent error $p-qx$ has sign $(-1)^j$,
and the second factor is positive. For the other side
substituting $p=-3q-p'$ gives the same formula in $y,p'$.
By the absence of ties at the maximum these equalities
also imply the uniqueness assertion above.

By [genericity of both arms](../2026-12-29-fiber-mass/visits.md)
for almost every pair on the fiber we have
$$
                       \frac{2\log q_{j-1}}{j}\to B(t)
                   \qquad\text{on both sides}.                \tag{20}
$$
Indeed the continuous potential
$2\log(a_1+[0;a_2,a_3,\ldots])$ has mean $B(t)$,
and its sum over a prefix differs from twice the
log denominator by at most $\log4$ by the derivative
identity. Define $n_Q=2\log Q/B(t)$. Then uniformly over
$j\le C n_Q$ for fixed $C$,
$$
               \frac{\log q_{j-1}}{\log Q}
                      =\frac{j}{n_Q}+o(1)
$$
almost surely, by bounding the finite initial segment
separately. All denominators with bounded first coordinate
come from $j\le C n_Q$ for sufficiently large $C$, by
continuant growth.

## 3. Applying the peak law

First use the deterministic times $j/n_Q$. On a bounded
interval of the second coordinate, the threshold $v$
for (17) corresponds to $g_{\pm j}\le tv/(\log Q+v)$.
The count result [(14)](poisson.md) with parity selection
applies to the four classes, with index bound a sufficiently
large integer multiple of $\lceil n_Q\rceil$. In a time
interval of length $l$ and second-coordinate interval of
length $w$ the mean in each class therefore tends to
$$
                 \frac{n_Q l}2\,B(t)d'(t)
                           \frac{t w}{\log Q}
                                = t d'(t) l w .
$$
The errors for bounded endpoints are $o(1)$. Replacing
deterministic times by the actual times is justified by
(20) and tightness of the counts on compact rectangles.
More explicitly the error for any fixed set of rectangles
is bounded by the probability of a time error exceeding
$\epsilon$ plus the probability of a point in the
$\epsilon$-strips at their vertical edges. The first tends
to zero and the limiting second probability is $O(\epsilon)$.
This proves (17), including joint independence. The
exponential limit is the no-hit probability for the
rectangle with first coordinate through 1 and bounded
second coordinate.

For (18), the largest site distance tested on each arm
is asymptotic to $n_Q$. For fixed $\epsilon>0$ and
large $Q$ it lies between
$\lfloor(1-\epsilon)n_Q\rfloor$ and
$\lceil(1+\epsilon)n_Q\rceil$. The overall minimum
tends to zero by (16), so (19) applies to the minimizer.
It is monotone in the gap. Squeeze $U_Q$ between the
transforms in (19) of the two-sided minima at the larger
and smaller distances. Use
$2a n_Q=\Gamma(\log Q)/t$ and
$\log\log n_Q\sim\log\log\log Q$ in
[(16)](envelopes.md). Both bounding distance sequences
take all sufficiently large integer values, since their
unrounded increments at integer $Q$ tend to zero and
they increase to infinity. Let $\epsilon$ decrease to
zero. This gives (18).

Finally, for the moving threshold $1+u/\log q$ take
$q$ sufficiently large to have $|F|\le11/10$.
Using (19) and (20), the prescribed width in $g_{\pm j}$
is asymptotic to $2tu/(B(t)j)$. Enclose it between
two deterministic sequences with relative factors
$1\pm\epsilon$. Use [(13)](returns.md#2-a-counting-law-for-arbitrary-shrinking-widths)
and the same bounds for the last index on each arm.
After sending $\epsilon$ to zero the two harmonic sums
give $4t d'(t)u\log\log Q$ as asserted.
