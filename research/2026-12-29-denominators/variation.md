# From rational exclusions to the derivative of arm dimension

On $J=[4,4.39]$ put
$$
    F_N(t)=N^{4(1-d(t))}|S_N(t)|,\qquad
    W(t)=\frac{D(t)^2 B(t)}{a_t}\,t^{2d(t)} .
$$
Here $S_N(t)=K_{t,N}\cap(t-K_{t,N})$ with addition modulo
one, and $D$ is [(11)](exits.md#3-the-boundary-constant).
The factor $W$ is positive, bounded away from zero and
Hölder continuous, by [the root proof](root.md#2-regularity-of-the-constant)
and the fixed-length results used there. We claim for some
$c>0$ and $p>1$
$$
       \boxed{\quad
       \|F_N-W d'\|_{L^p(J)}=O(N^{-c}).\quad}                  \tag{15}
$$
The derivative in this statement is that of the dimension
of **one arm**. Its Stieltjes measure $\nu$ has a density in
$L^{p_0}(J)$ for some $p_0>1$ by
[the ceiling comparison](../2026-12-28-ceiling/README.md).
No continuum of stable intersections is used.

## 1. Two convolution masses on a short interval

Write $I=(a,b]\subset J$, $w=b-a>0$ small, and $s=d(b)$.
Let $\xi_j$ denote the distribution of $3+x+y$ with the two
independent finite measures $\eta_j$ of [one root](root.md)
at $j=a,b$. On $I$ the projection modulo one, lifted back
to $I$, has exactly this form. In fact $\kappa_j$ is
supported on ternary fractions since digit 4 fails even
the free-minimum test on the four-digit alphabet.
Thus the fractional sum lies strictly between $0.39$ and 2.
The only possible central digit on $I$ is 3.

First,
$$
  \left\|\left(\xi_b-\frac{t^{2s}B(b)}{a_b}\,\nu\right)
                  \bigg|_I\right\|_{\rm TV}
             \ll w^{2s}\log(e/w).                             \tag{16}
$$
To see this take $x,y$ independent of law $\kappa_b$ and
put $t=3+x+y$. On $I$ the central test at ceiling $b$
holds. In the [exact two-arm formula](../2026-12-28-ceiling/arms.md)
for the one-site law $\rho_b$, with no fixed prefix on either
side, the initial fraction for testing $x$ is $1/(3+y)$,
which is $p_t(x)$. For $\xi_b$ the test uses $p_b(x)$.
These differ by $O(w)$, and similarly on the other arm.
The remaining tests in both expressions use ceiling $b$.

Take $l=\lceil 4\log_2(1/w)\rceil$. Beyond the first $l$
sites a violation on either arm costs $O(2^{-s l})$
under the product law, uniformly over these initial values,
by [the end-law tail bound](../2026-12-28-ceiling/arms.md#2-passing-the-constraints-to-the-limit).
All initial values lie inside the four-digit hull.
For a switch in the first $l$ positions of $x$ the height
computed with $p_b(x)$ at one such position is within $C w$
of $b$. This event, depending only on $x$, costs $O(w^s)$
per position, by the derivative argument of [one root](root.md)
and the cylinder upper bound on $\kappa_b$ after summation
of the prefix weights. Given $x$, membership of $t$ in $I$
costs a further $O(w^s)$ in $y$. The same works on the
other arm. Thus, restricted to $I$, $\xi_b$ is within
the error in (16) of $t^{2s}\rho_b/a_b$ in total variation.
Apply [the single-ceiling theorem](../2026-12-28-ceiling/README.md)
to obtain (16).

Second, we need only the mass comparison
$$
                 |\xi_a(I)-\xi_b(I)|
                     \ll w^{2s}\log(e/w).                     \tag{17}
$$
Couple the $2l$-digit prefixes of $\kappa_a,\kappa_b$ with
disagreement probability $O(w^s\log(e/w))$ by
[the end-law bound](../2026-12-28-ceiling/arms.md#4-a-quantitative-change-of-the-two-end-laws),
extending by the respective conditional laws. Use independent
couplings on the two arms. In case of disagreement on one,
the possible band on the other still costs $O(w^s)$,
since $w^{d(a)}\asymp w^s$ by Hölder continuity of $d$.
If both agree, the two sums differ by $O(2^{-2l})$.
Crossing a band endpoint costs $O(2^{-2l s})$ using
one variable in the $b$ law. The tail bound above applies
also at $a$. In the first $l$ positions any change in the
tests requires an individual $b$ height within $C w$ of
$b$, including the change of ceiling and the $O(2^{-l})$
error of the tails. Use the same separate estimate as in (16)
with a slightly enlarged central band. This proves (17).

## 2. A monotone comparison before taking the limit

For $j=a,b$ let
$$
        f_{j,N}(t)=N^{4(1-d(j))}
                      |K_{j,N}\cap(t-K_{j,N})|
$$
on the circle, lifted periodically. By [(14)](bands.md#4-total-variation-for-sums)
we have
$$
        \|f_{j,N}(t)\,dt|_I -D(j)^2 \xi_j|_I\|_{\rm TV}
                              \ll N^{-c_1}.                    \tag{18}
$$
The shift is $t$ throughout. Since the holes shrink when
their parameter increases, for $t\in I$ we have
$$
       e^{-u} f_{a,N}(t)\le F_N(t)\le e^u f_{b,N}(t),
       \qquad u=4(d(b)-d(a))\log N .
$$
Partition $J$ into intervals of comparable length $w\asymp
N^{-\epsilon}$ with $0<\epsilon<c_1/2$. Then $u\ll
w^{11/20}\log N$. On all cells together the upper functions
differ from $W d'$ in $L^1$ by a negative power of $N$.
Indeed use (16) and (18), sum $O(w^{-1})$ errors with
$2s\ge11/10$, and use the Hölder bounds on the factors
against the bounded total mass of $\nu$. The total mass
difference of the upper and lower functions is also bounded
by a negative power, using (17), (18), and the Hölder bound
on $D$. The sums of the masses of $\xi_b|_I$ are bounded
by (16), so factors $e^{\pm u}$ preserve these conclusions.
This proves (15) in $L^1$.
Finally $F_N=O(N^4)$ and $W d'\in L^{p_0}$. Interpolate
the difference with its $O(N^4)$ bound in $L^{p_0}$, choosing
$p>1$ close enough to 1. This proves (15).

## 3. All orders outside a single exceptional set

There is a set $Z\subset J$ with $\dim_H Z<1$ and some
$\alpha>0$ such that at every $t\in\operatorname{int}J\setminus Z$
the derivative exists and
$$
         F_N(t)=W(t)d'(t)+O_t(N^{-\alpha})
                         \quad\text{for all real }N\to\infty.  \tag{19}
$$
The corresponding suprema of the weighted errors for $N\ge1$
are bounded in some $L^{p'}$, $p'>1$, up to null sets.

Here are the details. On each $[2^k,2^{k+1}]$ take a mesh
with $O(2^{\sigma k})$ points, including endpoints, of relative
spacing at most $2^{-\sigma k}$ for fixed small $\sigma>0$.
For the dyadic anchor $2^k$, compare $F_{2^k}$ with
$F_{2^{k+1}}$, all mesh values, and
$$
           W(t)\frac{d(t\pm 2^{-k})-d(t)}{\pm 2^{-k}} .
$$
Use the difference quotients only on compact interior
subintervals once $k$ is large. Their errors from $W d'$
are exponentially small in $L^1$ by the power translation
modulus of $d'$ in the
[ceiling theorem](../2026-12-28-ceiling/README.md).
For the others use (15). Thus each comparison has $L^1$
error $O(2^{-\tau k})$ for fixed $\tau>0$. All compared
functions are Hölder of a fixed positive exponent with
constants $O(2^{C k})$. For $F_N$ this follows from
Hölder continuity of $d$ and the elementary finite formula.
There are $O(N^2)$ hole endpoints varying Lipschitzly with
$t$ before or after reflection. Length of a Boolean combination
changes by at most the sum of the endpoint movements.

Choose $\sigma,\alpha$ small enough that
$\sigma+\alpha<\tau$. At mesh size $2^{-C' k}$ in $t$, with
fixed sufficiently large $C'$, every cell meeting an error
$>2^{-\alpha k}$ has that error $>2^{-\alpha k}/2$ throughout.
Enlarge the compact subinterval slightly if needed. By the
integral bounds at most
$O(2^{(C'+\sigma+\alpha-\tau)k})$ cells are needed for the
union of all these comparisons. The limsup has dimension
strictly less than 1 with a common upper bound over a compact
exhaustion. Elsewhere the dyadic anchors converge at rate
$O_t(2^{-\alpha k})$, and all mesh values have the same limit
and rate. At fixed $t$, $|S_N(t)|$ decreases with $N$.
Thus every intermediate value of $F_N(t)$ lies between the
neighboring normalized bounds with multipliers
$1+O(2^{-\sigma k})$. Decrease $\alpha$ if necessary.
The derivative exists outside a further set of dimension
less than 1 by the
[pointwise differentiation result](../2026-12-28-ceiling/comparison.md#4-a-pointwise-derivative-outside-a-set-of-dimension-below-one),
so the difference quotients identify the limit.

For the supremum assertion apply (15) to all mesh values
directly against $W d'$. The $L^p$ norm of the maximum
error is $O(2^{(\sigma/p-c)k})$ by summing $p$-th powers.
Pass to all intermediate $N$ as above, adding
$O(2^{-\sigma k})\|W d'\|_p$. Take $\sigma$ small, decrease
$\alpha$ again, multiply by $2^{\alpha k}$ and sum in $k$.
The finitely many small orders are harmless.

By [positivity outside an exceptional set](../2026-12-28-absolutely/README.md)
one can enlarge $Z$ within any compact subinterval of
$(4.082,4.39)$ so that on $M$ there the main term in (19)
is strictly positive. The exceptional dimension estimate
does not exclude a specified real number from $Z$.
