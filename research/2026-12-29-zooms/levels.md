# Application to the actual maxima

Use the [notation and interval](../2026-12-28-slices/README.md)
from the slice estimates. For
$I=(4.082,4.52173)$ and a compact interval $J\subset I$ use
$X_t=\{a:H(a)\le t\}$, the shift below the height $t$,
and the dimension $d(t)$ of its one-sided projection.
Reversal gives the same dimension on the other side.
For a sequence write $x,y$ for its two fractional arms, $h_j$ for
its heights and $H=\sup_j h_j$. Use
$$
 F_t=\{(x,y):h_0=H=t\},\qquad
 F_t^*=\{(x,y):h_0=t>\sup_{j\ne0} h_j\}.
$$
The center digit is allowed to vary.

## Upper bound at every height

Let $K_t$ be the one-arm projection of $X_t$. For every
$\epsilon>0$ and $0<r<R\le 1$,
$$
  N_r(K_t\cap B(x,R))\ll_{t,\epsilon}(R/r)^{d(t)+\epsilon}.       \tag{1}
$$
Indeed stop the prefixes as soon as the inverse squared continuant
is at most $R$. The intervals have length comparable to $R$ and
disjoint interiors, so only boundedly many meet the ball. Their
remaining tails belong to $K_t$ by shift invariance. The prefix
Lipschitz constants are at most $R$. Apply the
[upper box identity](../2026-12-28-components/support.md#1-dimension-facts)
to $K_t$ at scale $r/R$. The alphabet is bounded and the assertion
is trivial if the set is empty. The same estimate holds on $F_t$
since for each of at most four center digits the other coordinate
is given by $y=t-a_0-x$. Thus every set under study has Assouad
dimension at most $d(t)$.

## Matching the orientations

For each fixed $\epsilon>0$ we seek a lower estimate with exponent
$d(t)-\epsilon$ at the heights $t$ that survive the
[previous stopping proof](../2026-12-28-slices/tree.md).
Decrease $\epsilon$ as necessary so that all the block measures
there have $D>1/2$.

We explain the one extra choice in applying that proof. The
[successful interpolation](../2026-12-28-slices/marked.md#successful-blocks)
takes two cuts in a pair of arms, follows them by bridges and
sufficiently long strings of 2s, and puts independent copies of
the same even-length block set $K$ after those strings. The
threshold interval $(a,b)$ and lower threshold $v$ there give
$$
              D=d(v)-\epsilon/8,\qquad d(b)-d(v)<\epsilon/8 .
$$
All new sites in each free part obey a uniform ceiling below $a$.
The proof uses a lower bound on pad lengths: the all-2 state has a
2 self-loop, the change caused by the more distant past is bounded
by uniform contraction, and all inserted 2s have height less than 4.
The interpolation is strict, so the estimates persist at every
sufficiently large pad length. When the lengths of the two fixed
prefixes (including bridges and pads) have even sum, lengthen
one pad by one digit. Use uniform constants for the two choices.
The two derivative signs are now opposite.

As in [the choice of a strict peak](../2026-12-28-slices/marked.md#making-one-site-strictly-maximal),
only boundedly many central sites remain as competitors. Restrict
the variable tails by a bounded number of whole blocks so that
one of these sites wins by a positive margin on the entire product.
Each added block has even length. The winning site is between
the two cut positions: recentering adds as many digits on one
side as it removes on the other. Thus the parity of the sum of
the lengths is still odd. The two final maps $f,g$ have opposite
derivative signs and the new normalized height is a constant plus
$f(x)+g(y)$ with the uniform derivative bounds of
[the selection lemma](stops.md). Normalization here divides by
the containing grid interval length. For each such product, the
map to the two actual arms is bi-Lipschitz, with constants that
may depend on that product.

For clarity, take the same success count, three grids and launches
as in [the stopping proof](../2026-12-28-slices/tree.md#three-dyadic-grids).
The count of successful ancestors is computed **before** inserting
any bridges or pads. The central height window and absolute bounds
at all other sites used there are unchanged. The compact slice
lemma can be applied with new common constants. The same rejection
sum and charging argument now give countably many products of the
indicated type. Their images cover $J\cap M$ except for a set of
Hausdorff dimension at most $s_2<1$ depending on $\epsilon,J$.
Every height of each product belongs to the corresponding
$(a,b)$ and every representation constructed by it is in $F_t^*$.
The possible isolated constant-word exception can be included in
the exceptional set.

## Result at two resolutions

For fixed $\epsilon,J$ there are $\lambda>0$ and $s<1$ such that,
off a set of Hausdorff dimension at most $s$ in $J\cap M$,
for every sufficiently small $R$ some ball $B$ of radius $R$
centered on $F_t^*$ satisfies
$$
   N_r(F_t^*\cap B)\ \gg_{t,\epsilon}\
       (R/r)^{d(t)-\epsilon}
            \qquad (R^{1+\lambda}\le r\le R).                   \tag{2}
$$
Indeed apply [the exact slice conclusion](copies.md#the-whole-image)
in every one of the countably many products. For each of the
finitely many threshold choices its exponent $\lambda_0$ and the
dimension bound on its exceptions can be taken uniform. Use the
minimum of the scale exponents and the maximum of the dimension
bounds, including $s_2$. A fixed bi-Lipschitz coordinate change
can alter the constants and the threshold for sufficiently small
$R$. We may decrease $\lambda$ by a factor two to absorb scale
constants. The exponent $d_K$ in (5) of that conclusion is at
least $D>d(t)-\epsilon$. Each ball can use just one product and
one center digit. Both coordinate projections on that line are
isometries in the maximum metric, so (2) holds on either single
arm as well. The construction allows a positive gap to other
sites **fixed at this $t$ for all these balls**, since one
successful product suffices.

## Dimensions

For a bounded set $E$ the Assouad spectrum at $0<\theta<1$
uses the uniform upper covering inequality at $r=R^{1/\theta}$.
For the upper spectrum allow $0<r\le R^{1/\theta}$, and take
its limit as $\theta\uparrow1$ to define the quasi-Assouad
dimension. The full Assouad estimate allows $0<r<R$. These
definitions make sense also for nonclosed sets. The empty case
can be assigned dimension zero.

Apply (2) to countably many $\epsilon$ tending to zero. The union
of the exceptional sets has Lebesgue measure zero, with **no**
uniform dimension bound asserted for that union. For each remaining
$t\in J\cap M$ and $E=F_t^*,F_t$ or either single-arm projection
of either set,
$$
 \lim_{\theta\uparrow1}\dim_{\rm A}^{\theta} E
        =\dim_{\rm qA}E=\dim_{\rm A}E=d(t).
$$
Indeed given a tolerance the lower bound holds for every $\theta$
sufficiently near one, and (1) gives the upper bound. In contrast,
the [usual slice estimates](../2026-12-28-slices/README.md#density-and-slices)
give Hausdorff and upper box dimensions $2d(t)-1$ almost everywhere
on the same set of heights, hence also lower box and packing
dimensions $2d(t)-1$. For the arm projections use the finite union
of lines again. Since bounded digits give $d(t)<1$, the two
values differ strictly. More quantitatively the box bound gives
$$
  \dim_{\rm A}^{\theta} E\le
  \min\{d(t),(2d(t)-1)/(1-\theta)\}
$$
at all these typical points, by covering the entire set at
resolution $R^{1/\theta}$. The spectrum is nonconstant. This last
inequality is not claimed sharp for intermediate $\theta$.
