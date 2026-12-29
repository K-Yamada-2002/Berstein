# The last tested convergent on one arm

Use a ceiling $4\le t\le4.39$, $s=d(t)$, and an infinite
ternary past $\pi$, read from the junction towards the past.
Put $p=[0;\pi]$. Take a fixed $h_0\ge0$ and an irrational
$z=[0;a_1,a_2,\ldots]\in(0,1)$. Use the bilateral string
$\cdots\pi_2\pi_1 a_1a_2\cdots$. For a word $D$ put
$$
          D_p(D)=Q_D(1+p x_D),\qquad D_p(\varnothing)=1 .
$$
This is the denominator multiplier when the previous
denominator ratio is $p$. For $Y\ge1$ let $E_Y(\pi,z)$ test
height $\le t$ at the last $h_0$ past sites and all positions
$i\ge1$ with $D_p(a_1\cdots a_{i-1})\le Y$.
Let $J(\pi,z)$ use the same past sites and **all** positions
$i\ge1$. The indicator $E_Y$ decreases with $Y$.

There is a constant $D(t)>0$ independent of the past and
$h_0$ such that on every interval $I\subset[0,1]$,
$$
  Y^{2(1-s)}\int_I E_Y(\pi,z)\,dz
       =D(t)\int_I (1+p z)^{2(1-s)}J(\pi,z)\,d\kappa_t(z)
                              +O(Y^{-c}).                      \tag{7}
$$
We identify tests with their indicators. All estimates are
uniform for the indicated $t,\pi,I$, with $h_0$ fixed.
The open laws $\kappa_t$ use the four-digit alphabet in
their construction. We have $11/20<s<1$, uniformly separated
from both $1/2$ and 1. For the upper separation, in each full
cylinder a fixed relative portion is lost by forbidding all
next digits above 4, by bounded distortion. The exponential
decrease at exponent 1 and the pressure slope bounds suffice.

## 1. The exact stopping variables

Let $k$ be the first index with $D_p(a_1\cdots a_k)>Y$.
The last tested digit is $a_k$, even when equality held at
the previous step. If all tests pass, these $k$ digits are at
most 4. All but the last are ternary, since otherwise a
digit 4 with tested successor has height at least $4+2/5$.
The past is ternary. We work for large $Y$, so
$k\asymp\log Y$ by the denominator growth bounds.
Write the first $k$ digits as $WB$ with
$$
   B\in\{1,2,3\}^2\{1,2,3,4\},\qquad
   z=F_{WB}(v),\quad v\in[0,1].
$$
The terminal argument $v$ is unrestricted. A necessary
condition is $W\in\mathcal V(t)$. In fact $F_B(v)$ lies in
$[1/4,4/5]$, inside the hull of the four-digit tails,
and $p$ lies there too. Thus at each site of $W$ its minimum
under free four-digit exteriors is no larger than the actual
height. Conversely retain **all** the tests on $WB$ and
the specified past, as well as the stop, so $W\in\mathcal V$
is only a redundant restriction.

Put $y=2\log Q_W-2\log Y$, $u=\rho_W$, and use
$B^-$ for deletion of the last letter. The exact stop is
$$
    e^{y/2} D_u(B^-)(1+p x_{WB^-})\le1
             < e^{y/2}D_u(B)(1+p x_{WB}),                     \tag{8}
$$
so $|y|\le C$. Every admissible prefix has a unique stop
off the countable rational endpoints. The scaled Jacobian is
$$
    Y^{2(1-s)}|dz|
        =\ell_W^s e^{-(1-s)y}
            \frac{|F_B'(v)|}{(1+u F_B(v))^2}\,dv .             \tag{9}
$$
In particular after factoring $\ell_W^s$, all weights are
bounded on the required band. The total mass there is bounded
by [(4)](inversion.md).

## 2. Separating the two ends

In the limit use independent $\zeta,u$ of law $\kappa_t$
for the first and reversed last ends of $W$. Write $J^*(u,B,v)$
for the following test. Use the digits of $u$ as the infinite
past, append $B$ and then the digits of $v$, and test at
**every past position** and all three positions of $B$.
There is no test on the digits of $v$. We claim the left
side of (7) equals, to $O(Y^{-c})$,
$$
 \frac{a_t}{B(t)}
    \sum_B\int 1_I(\zeta)\,J(\pi,\zeta)J^*(u,B,v)
      \frac{|F_B'(v)|}{(1+uF_B(v))^2}
       \int_{\mathcal I} e^{-(1-s)y}\,dy\,
                  dv\,d\kappa_t(u)\,d\kappa_t(\zeta),           \tag{10}
$$
where $\mathcal I$ is (8) with both finite fractions $x_{WB^-}$
and $x_{WB}$ replaced by $\zeta$. In $B(t)$ the letter denotes
the pressure slope, as in the renewal estimate.

Here are quantitative details. Choose $l=\lfloor\nu\log Y\rfloor$
for small enough fixed $\nu>0$. Every $W$ in a fixed enlargement
of the $y$ band has more than $6l$ digits. Keep the first and
reversed last $2l$ digits, with $l>h_0+3$.

* Sites more than $l$ digits from both ends of $W$ may be
  dropped at total cost $O((1+\log Y)2^{-s l})$. At distance
  $j\ge l$ from the nearer end a violation requires the minimum
  on $W$ to be within $C2^{-j}$ of $t$. At each fixed length
  apply the [one-site estimate](../2026-12-28-absolutely/words.md#3-concentration-and-an-interface-test)
  and sum the geometric series over $j$, with at most two
  sites per distance. There are $O(1+\log Y)$ lengths.
  The same reasoning for an infinite $\kappa_t$ end uses
  its prefix through $j$ digits beyond the site and its
  cylinder upper bound. Hence all but the first $l$ end
  sites there can be dropped at cost $O(2^{-s l})$.
* On the retained sites compute the two separate attachments,
  completing each $2l$ string beyond its far end with twos.
  Any height changes by $O(2^{-l})$. Near the first end,
  for each of the first $l$ positions, fixing the digits
  through that site makes the outward fraction the remaining
  free variable. An interval of width $C2^{-l}$ for this
  fraction costs $O(2^{-s l})$ per length, by the stopping
  estimate of [Section 1](frequency.md#1-a-link-on-the-imaginary-axis)
  on at least $l$ available digits, summing the fixed
  pieces by the length bounds. For the $h_0$ past sites
  there are only boundedly many intervening digits and the
  derivative is bounded below in absolute value. At the
  other end use the same argument with $W$ reversed and
  $B,v$ fixed. For sites in $B$ there are at most two
  intervening digits. This bounds the errors from all
  near equalities by $O((l+1)(1+\log Y)2^{-s l})$.
  The argument for infinite ends is identical using the
  cylinder bound. It also covers the endpoints of $I$
  when replacing $z$ by the completed first end.
* In the smooth factors replace $u$ by the completed reversed
  end and in (8) use the two completed ends. All shifts of
  the endpoints in $y$ are $O(2^{-2l})$. With $2l$ digits
  on each side fixed, apply (4) to strips of this width and
  to the resulting interval with the smooth weight in (9).
  There are at most $4^{4l}$ pairs of fixed strings. The
  total renewal error is $O(\exp(C'l-2c\log Y))$, a power
  saving for small enough $\nu$. The main-term cost of
  the strips is $O(2^{-2l})$ after summing the probabilities.
  This method permits the cutoffs to depend on the two
  strings, and is uniform before integration in $v$.

The same replacements in reverse on the limiting laws have
the errors just given, proving (10). The deleted-site
estimates use the free minima on $W$ only. No constraint has
been silently imposed on a continuation beyond the last test.

## 3. The boundary constant

The interval integral in (10) is
$$
       (1+p\zeta)^{2(1-s)}
       \frac{D_u(B)^{2(1-s)}-D_u(B^-)^{2(1-s)}}{1-s}.
$$
This gives (7) with
$$
 D(t)=\frac{a_t}{B(t)}
 \sum_B\int J^*(u,B,v)
       \frac{|F_B'(v)|}{(1+u F_B(v))^2}
       \frac{D_u(B)^{2(1-s)}-D_u(B^-)^{2(1-s)}}{1-s}
                          \,dv\,d\kappa_t(u).                 \tag{11}
$$
To see positivity take $h_0=0$, $I=[0,1]$. At scale
$e_0/Y^2$ with small fixed $e_0>0$, use safe words of mass
bounded below, safe under arbitrary four-digit exteriors.
Their last denominators exceed $Y$, so their cylinders with
terminal argument in $[0.4,0.6]$ pass all required tests.
Their count is $\gg Y^{2s}$ and lengths are $\gg Y^{-2}$,
with bounded overlap by comparable scales. This gives a
positive lower bound on the normalized length. Equivalently
one may use [the ternary safe-scale construction](../../theory/verified/safe-scale-words.md)
where available. For the four-digit version at every ceiling
here, the following argument suffices.

At any sufficiently small scale $r$, (4) puts open mass
$\gg1$ on $r/2\le\ell_w\le r$. Apply the four-digit
[rectangle selection](../2026-12-28-absolutely/words.md#2-uniform-pressure-for-the-larger-family)
deleting $m$ letters at either end. The bad mass is at most
$C m e^{-c m}$ since the middle scales use $O(m)$ dyadic
bins with bounded mass. Fix $m$ making this smaller than
half the lower bound. The good middle words give safe
replacements $2P^{\rm rev}VQ2$ of comparable scale, with
bounded multiplicity since both attachment lengths are below
$m$ before inserting the twos. Their total mass stays
bounded below. Apply this with $r=e_0/Y^2$ and $e_0$
small relative to the fixed comparability constants. This
proves the asserted lower bound, and (7) gives $D(t)>0$.
