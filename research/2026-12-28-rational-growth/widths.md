# From scales to all widths

Use $x=\pi(y)=q+\sigma r(1+y)$ as in the [statement](README.md).
For the lower bound fix [one family](families.md) of dimension
$D>0$ throughout. The upper bound is independent of this
choice. Fix $0<\zeta<\epsilon/4$ sufficiently small, say
also $\zeta<1/10$. Constants can depend on these choices.

## 1. Outer prefixes and the centered bound

For each digit and each marked pair with $|h_0-q|\le3r$,
$H\le q+3r$, stop both arms at the first scales $\le r$.
Retain all resulting triples $(U,a_0,V)$ in $\mathcal F_r^-$.
Every scale lies between $r/25$ and $r$. A radius-$3r$
ball meets only boundedly many such stopped pairs by
first-digit separation. Hence
$$
              |\mathcal F_r^-|\ll_\zeta r^{-\delta-\zeta}
$$
by [the rational covering bound](../2026-12-28-rational-dimension/README.md).
The same output $G_{UV}$ as in [the inner count](counts.md)
has uniform derivative bounds and bounded size, since
some continuations have the required height. The definition
keeps the digit in the triple even if omitted from notation.

For completeness if $a<b$ in $[q-3r,q+3r]$ then
$$
              d(b)-d(a)\ll_\zeta r^{2s-\delta-\zeta}.          \tag{4}
$$
Use $d(b)-d(a)\ll\omega_b\{h_0>a\}$ from
[the ceiling argument](../2026-12-28-ceiling/comparison.md#3-exact-positivity).
Each retained cylinder costs $O(r^{2d(b)})$ by
[the two-tail formula](../2026-12-28-ceiling/arms.md)
or the equilibrium cylinder bound.
The uniform Hölder estimate on $d$ permits
$r^{d(b)}\asymp r^s$. This proves (4). Alternatively
one can use the pressure comparison in Section 2 directly
with the prefix count, omitting the residual tests.

## 2. A pair of finite convolutions

Use
$$
       D_+=D,\quad D_-=\delta+\zeta,\quad
       P_\pm=2s-D_\pm,\quad e_n=2^{-n},\quad
       n_0=\lfloor\alpha\log_2(1/r)\rfloor ,
$$
for $0<\alpha<\zeta$ small enough for (3), with no
requirement involving (3) when only proving upper bounds.
We have $D\le\delta\le s$ by projection onto one arm,
so both $P_\pm$ are positive. Use the two finite measures
$\mu^\pm_{u,M}$ of [the all-width comparison](../2026-12-28-scales/pressure.md)
on length-$M$ words in the four-digit alphabet. Their weights
are $\ell_v^{d(u)}$ at $F_v(0)$, with the maximum ($+$)
or minimum ($-$) over arbitrary exterior tails tested
at every site against cap $u$. These measures have
uniformly bounded mass, also bounded below for large
$M$, and interval masses $O(h^{d(u)})$ for
$h\ge2^{1-M}$ by the [word estimates](../2026-12-28-absolutely/words.md).

Take smooth nonnegative kernels $\phi^\pm$ as there,
with $\phi^+$ supported in $[-1,1]$ and at least 1 on
$[-1/2,1/2]$, $\phi^-$ supported in $[-5,5]$ and at least
1 on $[-4,4]$. Write $\phi_R(t)=R\phi(Rt)$ and
$$
 B^\pm_{n,M}(z,u)
  =r^{D_\pm}\sum_{\mathcal F_r^\pm}
       \phi^\pm_{2^n}*(G_{UV})_*
               (\mu^\pm_{u,M}\otimes\mu^\pm_{u,M})(z).
$$
For $-1/4\le z\le5/4$, $|u-q|\le3r$ and $M\ge16n_0$,
$$
            B^+_{n_0,M}(z,u)\gg1,\qquad
            B^-_{n_0,M}(z,u)\ll 2^{n_0}\le r^{-\alpha}.         \tag{5}
$$
The lower bound follows by (3) integrated over the tails.
For the upper bound simply take the kernel supremum. The
small loss $r^{-\alpha}$ avoids any regularity assumption
on the outer language.

Let $x$ be either endpoint of $[a,b]$ of length $4r e_N$,
$N\ge n_0$, and $\pi(z)=(a+b)/2$. For $M=16N$,
$$
 r^{P_+} e_N B^+_{N,M}(z,a)
       \ll d(b)-d(a)
       \ll r^{P_-} e_N B^-_{N,M}(z,b).                          \tag{6}
$$
Here are the hypotheses and the adaptation of the pressure
argument. Each outer pair supplies the stopped prefixes of
a marked site. Its actual next $M$ letters in each direction
pass the minimum test at $b$. Truncation shifts the scaled
argument by $O(2^{-M})$, hence it contributes to the
majorant. Sum the equilibrium cylinder bounds as in (4)
including these $M$-letter tails. The resulting bound is
the right side of (6), using $r^{2d(b)}\asymp r^{2s}$.
Conversely each counted inner pair and its safe tails at
$a$ give a finite marker with the center strictly in
$(a,b)$ and all other positions at most $a$ under arbitrary
four-digit exteriors. Indeed $c<q-3r$ for small $r$.
The total weight at $d(a)$ of these recipes is at least
a constant times the left side of (6). It is at most
$O(r^{P_+}e_N^{11/20})$ by the one-tail interval bound.
Thus the total times the maximum length tends uniformly
to zero, even when $N/\log(1/r)$ is unbounded.
Centers above $a$ identify the markers, with boundedly
many possibilities for the two prefix lengths in the
fixed scale bands, and fixed $M$ at either end. After
fixing the lengths the words determine the recipes.
The [insertion estimate](../2026-12-28-scales/pressure.md#lower-bound)
therefore applies without any further loss, using exponent
$d(a)$, the safe words at every large length and slope
bound $\log 25$. This proves the lower side of (6).

## 3. From one scale to all finer scales

Apply the [dyadic difference estimate (7)](../2026-12-28-scales/scales.md)
with these new families. Its proof sums the
[moving-cap estimate](../2026-12-28-absolutely/diagonal.md#extension-to-rescaled-intervals-and-safe-tails)
over the individual maps. All derivative bounds are
uniform, $\pi$ has Lipschitz constant $r$, and the respective
prefactors satisfy $r^{D_\pm}|\mathcal F_r^\pm|\ll1$.
Thus on cells of length $e_n$ for $n>n_0$ the step function
of suprema of the absolute consecutive differences has
$L^1$ norm $O(2^{-\gamma n})$, $\gamma>0$. The supremum
allows $|z-y|\le5e_n$, $|u-\pi(y)|\le5e_n$, $|u-q|\le3r$,
$M\ge16n$. Discard cells where this step function is
greater than $c_0/(n-n_0)^2$ for sufficiently small
$c_0>0$. Their union has content
$O(2^{-\gamma n_0/2})$ for $\tau=1-\gamma/2$ after
decreasing $\gamma$ if needed.

At a remaining point telescope (5) through $N$, with
fixed $M=16N$ and fixed $z,u$ eligible at the final
level. The lower sum is still bounded below, while the
upper sum is $O(r^{-\alpha})$. Thus the two bounds in (6)
give a lower quotient $\gg r^{P_+-1}$ and an upper
quotient $\ll r^{P_--1-\alpha}$. Monotonicity gives
the bounds for all adjacent widths up to $4r e_{n_0}$
and addition gives them for intervals containing $x$.

For larger widths up to $r$ the same upper quotient follows
from (4). For the lower bound, take an adjacent interval
of length up to $r$ and the first part of it next to $x$
of length $\min(w,r/4)$. Use disjoint full cells of length
$4r e_{n_0}$ inside this part. At each such cell use (5)
directly with $N=n_0$ and its own midpoint parameter $z$
and lower cap $a$. The pressure marker proof of (6)
requires only this positioning of the window and its cap
within $3r$ of $q$, and gives the same lower quotient.
The full cells account for a fixed fraction of the length.
For a general interval containing $x$ take its longer
side, allowing the previous finer-scale comparison if
that side is shorter than one cell. In particular coarse
estimates at widths at least $8r e_{n_0}$ hold with
**no exceptions**. Taking a fixed annulus inside either
one-sided interval from $q$ proves the lower centered
increment bound. This gives (1) by taking
$D>\delta_2-\epsilon$ and using $\zeta+\alpha<\epsilon$.

## 4. Counting covers

We detail how the [all-width arm count](../2026-12-28-scales/covers.md)
changes with these exponents. For $w=4r e_N$, $N\ge n_0$,
and $x$ an endpoint outside the exceptional cover, the
markers above have total weight $\gg r^{P_+}e_N$.
A radius-$w$ ball in the plane sees boundedly many pairs
of initial prefixes and a bounded choice of the marked digit.
For a fixed pair the terminal tail values lie in intervals
of length $O(e_N)$, even after truncation at $16N$.
Repeating each marker periodically gives an element of
$\mathcal P_{a,b}$, since the center is strictly higher
than every other site in the period. The one-tail interval
mass bound twice therefore charges a ball at most
$O(r^{2s}e_N^{2d(a)})$ in recipes. We have
$e_N^{d(a)-d(x)}\asymp1$ by Hölder continuity at distance
$O(r e_N)$. Dividing proves the lower estimate in (2).
For a larger width, apply the same count to all full
cells used in Section 3. A ball of radius $w$ then costs
at most $O(r^{2s}(w/r)^{2d(x)})$ in the **combined** recipes:
one may use the same prefix set and tail length, and all
safe tails used are in the upper cap's minimum-test language.
A given recipe occurs in at most one disjoint open cell
by the center test. Its weight changes by at most a
constant factor under replacing its exponent by $d(b)$,
since $N=n_0=O(\log(1/r))$. Total weight is
$\gg r^{P_+}(w/r)$, as required. Adjacent intervals of
smaller width have already been handled and the lower
bound for a general interval follows by using the longer side.

For the upper estimate use residual prefixes stopped at
scale $e_N/K$ for fixed large $K$. Their weights use the
minimum test under the upper cap of the window. Their
scales lie between $e_N/(25K)$ and $e_N/K$. Use the
[continuant band estimate](../2026-12-28-scales/bands.md)
with a cutoff at least one on that band of scale ratios,
and the outer maps and normalization $r^{D_-}$. In
the notation $C_{n,N}$ of the
[cover proof](../2026-12-28-scales/covers.md#upper-bound),
start at $n_*=\max(n_0,\lfloor N/160\rfloor)$.
If $n_*=n_0$ the kernel supremum and the bounded
band masses give $C_{n_*,N}\ll r^{-\alpha}$. Otherwise
truncate at $16n_*$ digits and apply the already telescoped
bound for $B^-_{n_*-1,16n_*}$ there. The weighted cost
of all continuations of a truncation is bounded by its
weight times a constant, as in that proof, giving the same
upper bound. On the remaining levels the band estimate
for $n\le N<160n$ gives summable step-function norms.
Discard the bad cells as there, with the same type of
power cost and possibly larger $\tau<1$. Nothing depends
on the choice of prefixes here except their derivative
bounds and normalized cardinality. Thus $C_{N,N}\ll
r^{-\alpha}$ simultaneously. Division by the minimum
stopped weight gives the bound
$$
      N_w(\mathcal A_{a,b})
            \ll r^{-\delta-\zeta-\alpha} e_N^{1-2d(x)} .
$$
For arbitrary finer widths take surrounding adjacent
dyadic windows, still testing at the actual upper cap
$b$ as allowed by that argument. Bounded changes of the
radius cost only a bounded factor. For widths
$w>4r e_{n_0}$ simply take all residual stops at scale
$w/(Kr)$ on each arm independently. By the scale sum
bound this costs
$O(r^{-\delta-\zeta}(w/r)^{-2d(b)})$, and $r/w\ll
r^{-\alpha}$. This proves (2).
