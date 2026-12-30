# A finite-prefix criterion for attaining the arm dimension

Use the notation of [the arithmetic bound](arithmetic.md) and put
$$
                 b_* = E_{11} = \frac{87886987}{19977326}
                    -\frac{\sqrt{10}}{547324}-\frac{\sqrt{165}}{146}.
$$
For this part suppose $b_*<t\le4.52$. Use $F_t^\circ$ for the
fiber with a **strict gap** to the supremum over all noncentral
sites. All assertions below apply also to either arm projection.

Consider any central digit $j\in\{3,4\}$ and any two finite words
$P,Q$ on $1,\ldots,4$, with matrices $B,H$ of opposite determinant.
Put $L=B^{-1}G H$, $D_*=\|L-I\|$, $R=\ell_P$. Use the following
finite test.

* Require $0<D_*<1/100$ and $L^{-1}([1/3,1/2])\subset (0,1)$,
  with no pole in that interval.
* For every $\xi\in[1/3,1/2]$ take the arms
  $x=B\xi,\ y=H L^{-1}\xi=w-x$. Require the heights at **all**
  the sites in $P,Q$ to be strictly below $t$.

This uses a bounded interval of real inputs even when their
continued fractions terminate. A height at a fixed site is
evaluated by the real tail remaining there. Endpoint tests
suffice. Indeed at site $i$ of $P$ its two fractions are
$$
   F_{P_1\ldots P_i}^{-1}(x),\qquad
   F_{P_{i-1}\ldots P_1 j}(w-x).
$$
The absolute first derivative in $x$ of the first fraction is
at least 1, and that of the second is at most $1/j^2$. Thus the
sum is strictly monotone on the interval. For $Q$ interchange
$x,y$. The same monotonicity holds between **any** two pairs
with the same prefixes and central equality, since cylinder
intervals are convex and the two coordinates vary affinely in
opposite directions.

Let $\beta(t)$ be the nonnegative limsup
$$
     \limsup_{R\to0}
             \frac{\log(1/D_*)}{\log(1/R)}
          \quad\text{over passing triples }(j,P,Q),               \tag{14}
$$
taking zero if there are no triples with $R\to0$. By (2) this
is at most $1/2$. For arbitrary prefix scales $R=\ell_P$ the
proof of (2) is unchanged. The bounded-quotient word estimates
apply to any such $P$.

**Claim.** For $F_t^\circ\subset E\subset F_t$,
$$
 \begin{split}
       \dim_A^\theta E=s
           &\quad\Longleftrightarrow\quad 1/\theta-1\le\beta(t),
                                                    \quad 0<\theta<1,\\
       \dim_A E=s
           &\quad\Longleftrightarrow\quad
                  \inf_{\rm passing}D_*=0 .                     \tag{15}
 \end{split}
$$
An empty infimum is $+\infty$. More precisely, for a fixed
$\theta$, if $\dim_A^\theta F_t=s$ then
$\dim_A^\theta F_t^\circ=s$. The same implication holds for
Assouad dimension. The exponent is determined by a limsup,
so each individual test is finite but there is no claim of a
finite algorithm deciding (15).

## Sufficient conditions and the size of a single patch

We use the following two consequences of the
[11-rule cover](../2026-12-29-reserved/README.md).
Let $K$ be the forward set on digits $1,2,3$ from its state
$16$ with no pending ban.

1. For any projectivity $S$ sufficiently close to $I$,
   $S(K)\cap K\ne\varnothing$. Indeed put $p_a(x)=x/(1+ax)$,
   $a=\sqrt2-1$. From the 2 self-loop we have $a\in K$.
   By [the application to arbitrary coefficients](../2026-12-29-reserved/applications.md)
   the value $p_a(a)-p_a(a)=0$ is a stable interior value of
   $p_a(K)-p_a(K)$, since both paths are all 2s. Near $I$ write
   $p_a(Sx)=c+A p_b(x)$ with $(c,A,b)$ near $(0,1,a)$, by
   dividing by the constant denominator coefficient and
   subtracting the value at zero. Stability gives $-c$ in
   $A p_b(K)-p_a(K)$, proving the assertion.
2. Extending any such path by a past of 2s gives height at most
   $b_*$ at all its sites. The [noncentral bound](../2026-12-29-reserved/README.md#中央以外と-lagrange-値)
   applies to every continuation after the fixed entry.
   From there reach 16, insert arbitrarily many twos and then
   the given path. Take the limit centered at each chosen site.

For $t>6\sqrt{1495}/53$ there is also a shorter independent route.
Use the [three forbidden factors](../2026-12-28-projective/README.md)
from label `2`. The [strict projective cover](../2026-12-28-projective/cover.md)
with $i=j=3$ in zero-based indexing, sign $-1$, cut $k=11$,
row 815 contains the identity equation $X+Y=0$. Indeed the
normalized coefficients are $P=Q=1/2,\ G=Z=0$ in that cover's
notation, the diagonal parameter is 0 and the band is
$[5,35]/36-1/2$. The upper cut equals $1/2$ and the **enlarged**
cell contains this equation in its interior. The strict return
theorem gives property 1 by continuity of the coefficients.
For property 2 at the higher ceiling, the
[competitor bound](../2026-12-28-projective/README.md#all-noncentral-heights)
at the first entry includes all bi-infinite graph paths.

We show that one passing triple with $D_*$ sufficiently small
gives, for a single $p\in F_t^\circ$,
$$
        N_r(F_t^\circ\cap B(p,R))\gg_t (R/r)^s
                         \qquad R D_*\le r\le R.                \tag{16}
$$
The constants are uniform if $t$ stays a fixed distance above
$b_*$. Choose a fixed length $m=m(t)$ so that changing the past
beyond $m$ twos affects heights in the ensuing $K$ by less
than $(t-b_*)/2$. This is possible by the continuant bound.
Take $h=A D_*$ with a large constant $A=A(t)$ and use
[the safe words (19)](../2026-12-30-lattices/variation.md#a-supply-of-safe-words-at-any-small-scale)
at scale $h$, ceiling $t-h$ and alphabet $1,\ldots,4$.
For small $h$ we have $t-h>4$. These prefix-free words $W$
have $\ell_W\asymp h$, and there are $\gg h^{-s}$ of them by
[(17)](../2026-12-30-lattices/variation.md).

On each side append $U=2W2^m$ to its own prefix. Then
$$
        \|B_U^{-1} L B_U-I\|\ll_m D_*/h .
$$
Choose $A$ large enough to apply property 1. This gives two tails
in $K$, one carried to the other by the conjugate, so that
$\xi=L(L^{-1}\xi)$ holds for the two arms after the original
prefixes. The first tail there starts with 2 and lies in
$[1/3,1/2]$. Thus the old sites are strictly below $t$ by the
finite test. The new 2s are below 4. Every site in $W$ is
bounded by $t-h$ for all four-digit exteriors and all sites
in the final tails have the strict margin from property 2.
All the old sites are finite in number, proving the strict gap.

These points lie in one such radius-$R$ ball because the first
prefix has length in space at most $R$, and the other coordinate
is its reflection plus $w$. The distinct first cylinders $PU$
have disjoint interiors and lengths $\asymp_t R D_*$. Hence
at $r_0=R D_*$ the covering number is $\gg_t D_*^{-s}$. For
$r_0<r\le R$ use the uniform one-arm bound
[(24)](../2026-12-30-lattices/spectrum.md#upper-estimates)
inside each ball of a cover at $r$ to obtain (16). The same
points work for each projection.

The same marked values belong to $L$. Retain arbitrarily long
sections of the final graph paths, then use their bounded bridges
back to the state for the all-2 path and extend by 2s. The old
finite sites converge to their original heights and the graph part
still obeys the margin in property 2 after the padding. The safe
words retain their bounds. Place these blocks in order with runs
of 2s of increasing lengths between them. Every fixed window far
enough along agrees with one of the individual extensions or
all 2s, while the marks tend to $t$. This proves the limsup claim.

If $\inf D_*=0$ then (16) implies the full Assouad dimension.
Indeed $R$ must tend to zero along such a sequence by (2) or
the discreteness at bounded lengths. If $\beta(t)\ge\kappa$
take passing triples with $D_*\le R^{\kappa-o(1)}$. For
$r=R^{1/\theta}$, (16) at $\max(r,r_0)$ and monotonicity give
a lower bound $(R/r)^{s-o(1)}$. All upper bounds by $s$ follow
from (24).

## Why a large patch forces a passing test

This direction holds throughout $J$, with **no** use of a
projective cover. Suppose the upper bound $s$ is attained
for $F_t$ or one projection. Take scales $0<r<R$ with
$z=r/R\to0$ and balls where the number of radius-$r$ balls
needed is $\ge z^{-s+o(1)}$. In the spectrum case $z=R^\kappa$.
In the Assouad case we can still take $R\to0$, since outer
radii bounded below give a strict loss by
[(16) of the global estimate](../2026-12-30-lattices/cover.md#marked-heights).
Such scales follow from the definition by taking upper
exponents tending to $s$ from below and arbitrarily large
violations of each proposed constant.

Retain a central digit and a first stopping prefix $P$ supporting
$\ge z^{-s+o(1)}$ balls in the covering number, taking the
projected coordinate first if necessary. The bounded number
of choices costs a constant. Write the retained set of pairs
as $\mathcal E$. By (1),
$$
                  D\le z^{1-o(1)}.
$$
Take the closest lift. As in [the second-prefix argument](exceptional.md#the-second-matrix-is-a-genuine-prefix),
$H$ is an actual second prefix $Q$ for **every** retained
pair. Their two tails $\xi,L^{-1}\xi$ after $P,Q$ differ by
$O(D)$.

At some word $U$ of length $o(\log(1/z))$ in the first tails
there must be a split with both next digits 1 and $k\ge3$.
Indeed, if none occurs before depth $n$,
[the no-split estimate](../2026-12-28-absolutely/words.md#1-branches-on-opposite-sides-of-2)
bounds the total $\ell_U^s$ at depth $n$ by $C e^{-cn}$.
For $n=\lfloor\epsilon\log(1/z)\rfloor$ and any sufficiently
small fixed $\epsilon>0$, every $\ell_U\ge25^{-n}\gg z$.
In a cylinder $PU$ the remaining covering number is
$\ll(\ell_U/z)^s$ by the one-arm bound. Summing would give
$\ll z^{-s}e^{-cn}$, a contradiction. Since this applies for
each such $\epsilon$, take the first split.

The two tails of each retained pair beginning with $U$ on
the first side agree through $U$ on both sides. Indeed
$\ell_U=z^{o(1)}$ and the four-digit tails stay bounded
away from 0 and 1, so the distance from $\xi$ to the boundary
of the $U$ cylinder is $\gg\ell_U\gg D$. The new matrix
$L'=B_U^{-1} L B_U$ satisfies
$$
                  \|L'-I\|\ll D/\ell_U\le z^{1-o(1)}.
$$
It cannot equal $I$ since $t$ is nonintegral. Now test
$(j,PU,QU)$. For all first tails in $[1/3,1/2]$ the second
tails given by $(L')^{-1}$ lie in $(0,1)$. Each pair lies
**strictly between** the two retained witnesses at the split
along the central equality line. Indeed the tails after $U$
starting with 1 and $k\ge3$ lie on opposite sides of the
closed test interval. All old heights including those in $U$
are therefore strictly below $t$ by the monotonicity at the
start of this proof. Thus the triple passes.

The displacements tend to zero, and for fixed $\theta$ we
have $\ell_{PU}=R^{1+o(1)}$, proving $\beta(t)\ge\kappa$.
This completes the necessity and (15).

## Scope

The necessity also works at any fixed $t\in J$ for a subfamily
of the witnesses. For sufficiency at a lower height it would
be enough to have a forward set with properties 1 and 2 and
a ceiling **strictly below that height**. In particular if
[the cp35 hypothesis (H)](../2026-12-30-either/README.md)
holds, then [the equivalence with near-identity contact](../2026-12-28-boundary-fibers/criterion.md)
and the strict cp35 ceiling give (15) throughout $J$.
This implication does not establish (H).
