# A limiting measure on the exact fiber

Work in $J=[4,4.39]$, with $F_N,W$ and all measures from
[the denominator calculation](../2026-12-29-denominators/README.md).
Write $F_t$ for the full marked fiber as in the
[earlier dimension result](../2026-12-28-slices/README.md),
using the subscript $t$ for heights, as distinct from
the integer or real order $N$. We will denote the
normalized survivor length functions here by $f_N$
to avoid ambiguity. Use the maximum metric on the plane.

For large $N$ every simultaneous survivor at $t\in J$ has
lift $t=3+x+y$, $0<x,y<1$. The denominator-one hole implies
$x,y\ge\alpha_1(t)>1/t$, excluding digit 4, and the only
remaining possibility is 3. For an axis-parallel rectangle
$B=I_1\times I_2\subset[0,1]^2$ define
$$
 f_{N,B}(t)=N^{4(1-d(t))}
         \int 1_B(x,t-3-x)\,
                  1_{K_{t,N}}(x)1_{K_{t,N}}(t-3-x)\,dx .       \tag{1}
$$
Here both sets in the integral are taken on $[0,1]$.
Write $f_N$ for the full square.

There are functions $f_B$ such that
$$
               \|f_{N,B}-f_B\|_{L^1(J)}\ll N^{-c}              \tag{2}
$$
for some $c>0$ with **uniform constants for every rectangle**.
We will obtain the fiber measure by limits of finite
partitions. In particular we will control the rate when
the partition varies with $N$.

## 1. Restricting the root calculation

Use the notation $s=d(b)$ and $G_{b,L}$ of the
[one-root test](../2026-12-29-denominators/root.md).
We need a slight extension of the
[uniform smoothing proof](../2026-12-29-denominators/bands.md).
Allow restrictions on each measure to any interval, and
push the two measures separately by $C^2$ maps with
$0<c_0\le |g'|\le C_0$, $|g''|\le C_0$. On either arm we
may use either $\mu_{b,L}$ or
$$
                 \lambda_{b,L}=L^{2(1-s)}G_{b,L}(x)\,dx .
$$
We use the same $L$ on both arms. For the resulting two
measures $P,Q$ and every fixed smooth compactly supported
zero-integral kernel $\psi$ we have
$$
         \|\psi_R*P*Q\|_1\ll R^{-\eta},\qquad
               \psi_R=R\psi(R\cdot),\quad R=2^n\ge2 .          \tag{3}
$$
In fact the following changes suffice in that proof.

* At frequencies beyond $L^{2(1+\beta/30)}$ the variation
  bound on densities holds for both kinds of initial test.
  In the free test on a fixed prefix each site also has a
  fixed minimizing inward argument, so the monotonicity
  used in counting pieces still holds. Restricting to an
  interval adds at most two endpoints. A smooth change of
  variable multiplies the density by a bounded function of
  bounded variation in the original coordinate.
* In the remaining range, on the first arm discard at most
  two initial stopping cylinders cut by the interval boundary,
  of total mass $O(\delta^s)$ in the notation there. The other
  restriction just reduces the second measure. For a free
  test, the inward condition still belongs to the four-digit
  hull and changing it to the free condition after the initial
  stop costs the same exponentially decreasing error in
  the number of intervening digits. In counting switches
  before that change, at any one site the minimizing inward
  value at the start of the full word is fixed by parity.
  The denominator decision and its approximation are unchanged.
* Keep the bins of $|F_P'(x_j)|/\delta$ for the **cutoff**
  as in that proof, using $P$ now for its initial word.
  For the **linearization** use $(g\circ F_P)'(x_j)/\delta$.
  The second derivative of this composition is $O(\delta)$.
  The [extra-map slope bound](../2026-12-28-absolutely/slopes.md#an-extra-smooth-map)
  holds for the same positive sums in $P$, even on each
  subfamily chosen by the original bins. On the second arm
  form the displacement after applying its map to both the
  variable and the center. The normalized interval estimate
  is unchanged up to constants by the derivative bounds.
  The averaged estimate uses an enlarged fixed support
  interval and slope range.

This proves (3), hence by the argument for
[(14)](../2026-12-29-denominators/bands.md#4-total-variation-for-sums)
the convolution approximation there holds also for interval
restrictions. The interval discrepancy (12) used in that
argument persists after intersecting intervals. In the
free-test case the limiting measure before restriction
and pushforward is $D(b)\kappa_b$.

We will also need uniform $L^{p_0}$ control for some $p_0>1$,
including a power bound for the error of smoothing the
convolution at any dyadic scale $R$. Indeed for successive
mollification differences use (3) in $L^1$ and $O(R)$ in
$L^\infty$, by bounded total masses. Interpolation at
$p_0>1$ sufficiently close to one gives a summable geometric
series and a power bound on the tail. The coarse mollification
has bounded $L^{p_0}$ norm. This proof includes limits at
infinite $L$.

## 2. Moving the level with a rectangle held fixed

The [short-interval proof](../2026-12-29-denominators/variation.md)
of the normalized length now works as a Cauchy estimate.
We give details since a marginal limit that depended
uncontrollably on the rectangle would be insufficient.

For a cell $I=(a,b]$ of length $w$, let $\xi_{j,B}$ be the
law of $3+x+y$ under $\eta_j\otimes\eta_j$ restricted to
$B$, $j=a,b$. Then
$$
          |\xi_{a,B}(I)-\xi_{b,B}(I)|\ll w^{2d(b)}\log(e/w).
$$
Indeed the [coupling for (17)](../2026-12-29-denominators/variation.md#1-two-convolution-masses-on-a-short-interval)
has only the added possibility of crossing one of the four
rectangle boundaries when the initial $2l$ digits agree,
of probability $O(2^{-2l d(b)})$ by either marginal
interval estimate at $b$. Also $\xi_{b,B}(I)\le\xi_b(I)$.
For $N\le N'\le2N$ take the same partition
$w\asymp N^{-\epsilon}$ in the two monotone comparisons
of Section 2 there. For either order the upper approximant
in total variation is $D(b)^2\xi_{b,B}|_I$ up to
$O(N^{-c_1})$ per cell by Section 1 and the multiplicative
ceiling correction $e^{O(w^{11/20}\log N)}$. The lower
approximant has the same total mass up to the preceding
coupling error, the smoothing errors and the Hölder changes
of the factors. The sum of upper masses over all cells
is bounded by (16) there on the full square.
Hence both (1) functions differ from the common piecewise
approximant in $L^1$ by a negative power of $N$ if
$\epsilon>0$ is small enough. Dyadic summation proves (2).

## 3. A pointwise version for fine partitions

Let $r=2^{-k}$ and stop each infinite continued fraction
on digits $1,\ldots,4$ at the first prefix $U$ with
$\ell_U\le r$, using the entire closed cylinder $F_U([0,1])$.
Write $\mathcal B_k$ for the products of two stopped
cylinders. Their interiors are disjoint, the lengths on
either side are between $r/100$ and $r$, and their number
is $O(r^{-2})$. The sets $K_{t,N}$ for $N$ large relative
to $r^{-1/2}$ have all digits through the stops at most 4
up to null sets, by the [exit decomposition](../2026-12-29-denominators/exits.md).
These rectangles therefore account for all mass in (1).
The dyadic partitions are nested on the set of infinite
four-digit pairs.

Given any fixed $A_0>0$, choose an integer $K$ sufficiently
large. Outside one set $Z$ of Hausdorff dimension less than
1, for $t$ in the interior of $J$ there are nonnegative
masses $m_t(B)$ with
$$
       \sum_{B\in\mathcal B_k}
               |f_{r^{-K},B}(t)-m_t(B)|=O_t(r^{A_0})            \tag{4}
$$
and with total mass $W(t)d'(t)$. To prove this, for
$N=2^n$ compare (1) at $N,2N$ simultaneously for all
$\mathcal B_k$, $k\le n/K$. The maximum over $k$ of the
sum of absolute differences has integral
$O(2^{2n/K-cn})$ by (2). The functions are uniformly Hölder
of some fixed positive exponent with constants $O(2^{C n})$,
also for this maximum of sums. As in the
[all-orders argument](../2026-12-29-denominators/variation.md#3-all-orders-outside-a-single-exceptional-set)
there are $O(N^2)$ moving hole endpoints and here at most
four additional rectangle endpoints. Choose $K$ so large
that $2/K<c/4$ and $K c/2>A_0$. On a mesh of size
$2^{-C'n}$ for sufficiently large $C'$, every cell meeting
the error locus $>2^{-c n/2}$ has error at least half this
throughout. Hence this locus has a cover of
$O(2^{(C'-c/4)n})$ such intervals. The limsup has dimension
less than 1. Elsewhere sum the differences for $n\ge K k$
to obtain (4), defining the limits by $n\to\infty$ for
each $k$. Use (19) there for the total mass, enlarging $Z$.

The limiting masses are consistent by nesting, since for
each fixed pair of levels the finite measures give zero
mass to the cylinder boundaries and have the required
prefix lengths eventually. Thus they define a finite Borel
measure $m_t$ on infinite pairs, equivalently on their
fractional coordinates. It is supported on $F_t$. Indeed
on any nested sequence of positive-mass rectangles take
survivors of increasing orders in the successive rectangles.
The limit is in every finite closed survivor set, hence
gives a simultaneous solution by the
[circle criterion](../2026-12-28-forms/criterion.md#1-all-denominators).
All limiting coordinates are irrational and have their
unique infinite digit sequences. The union of zero-mass
cylinders is null, which proves the support assertion.
We do not assume that each rectangle intersecting $F_t$
has positive mass.
