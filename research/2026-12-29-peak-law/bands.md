# Remote digits in a smoothed height law

Let $J=[4,4.39]$, $\omega_b$ be the
[equilibrium probability](../2026-12-28-periods/README.md)
at ceiling $b\in J$, and $h_j$ the height at site $j$.
Use a function $T$ of finitely many digits, with $0\le T\le1$,
independent of the height variable. Write
$$
              \rho_b^T=(h_0)_*(T\,\omega_b).
$$
Suppose $T$ uses only sites $[-L,L]$ and has the
following property on at least one arm, taken to be the
negative one by reflection. After the first $p$ digits of
this arm, for each $0\le p\le L$, we have a decomposition
$$
      T=\sum_{i=1}^{E} A_i(a_{-1},\ldots,a_{-p})
              G_i(a_{-p-1},\ldots,a_{-L},a_0,\ldots,a_L),
      \qquad 0\le A_i,G_i\le1 .                                 \tag{1}
$$
The factors can be different at every cut. For example when
there are at most $E$ distinct residual functions on the
remaining digits, use indicators of the corresponding
prefix classes. Specifying any subset of digits on one side
and taking an arbitrary joint test on the other gives $E=1$.
The test may change with the scale but has no dependence
on $b$ in a comparison between ceilings.

## 1. Frequencies above a chosen scale

Fix a nonnegative smooth compactly supported $\phi$ of
integral one, supported on $[-1,1]$. Use $\phi_R(x)=R\phi(Rx)$.
For $R=2^k$, $k\ge1$, uniformly in $b$ and (1),
$$
     \|\rho_b^T-\phi_R*\rho_b^T\|_{\rm TV}
                     \ll 2^{-\eta k}\quad (L\le k^3,\ E\le e^{\gamma k}).          \tag{2}
$$
Densities are identified with the corresponding measures.
The positive constants $\gamma,\eta$ are independent of $L$.
Absolute continuity itself follows already from domination
by $\rho_b=\rho_b^1$. For the rate it suffices to use
$\psi=\phi_2-\phi$ and bound $\|\psi_R*\rho_b^T\|_1$
since the same length is permitted at every finer scale.

Apply the [fixed-ceiling band argument](../2026-12-28-ceiling/smoothing.md#2-a-fixed-ceiling-bound)
with the following changes. Put $m=\max(L,5k)$,
$n=2m+1+\lceil C_0 k\rceil$ with $C_0$ sufficiently large.
In a period written
$$
                 U^{\rm rev}\ i\ V\ W,\qquad |U|=|V|=m,
$$
replace the height by $i+x_U+x_V$ with $x_U=[0;U]$.
Under the infinite law and the period measure this costs
$O(R2^{-m})$ in $L^1$. The central $2m+1$ digits, which
also determine $T$, have a total variation error
$O(e^{-c C_0 k})$ by
[the distinguished-block theorem](../2026-12-28-periods/cycles.md#2-a-distinguished-block).
The finite measures used for periods here include all
origins and have weights $e^{-d(b)\lambda(W_*)}$ for
the entire period $W_*$ of allowed height, where $\lambda$
is the negative log derivative over that period.

As in the cited band proof replace the three long joins
by checks on the nearest $l=\lfloor\epsilon k\rfloor$
digits on each side and at the center, including the digit
$i$. Retain the full minimum constraints within each of
$U,V,W$ and replace the weight ratio by its endpoint
approximation. The cost is
$O(n2^{-11 l/40}+2^{-l})$. The factor $n$ is at most
polynomial in $k$. No regularity of $T$ is used here
because the estimate is in total mass before projection.

After fixing $i$, the $l$ digits at each end of $U,V$,
and summing out $W$, it remains to convolve the two
restricted finite-word measures. Here are the changes
to [the finite-word estimate](../2026-12-28-absolutely/smoothing.md).

* All word sums and the interface error are uniform in
  their lengths. When stopping the first arm $U=P v$ at
  scale $\delta=R^{-1+\beta}$, the prefix length is between
  $k/(2c_*)$ and $k+2$ with $c_*=\lceil\log_2 25\rceil$.
  At each fixed length of $P$ use (1), padding with
  unused digits if necessary. If $|P|\ge L$ the test on
  the negative arm has all been read and the cut at $L$
  works. Each factor on $P$ only reduces the positive
  slope sum. The other factor on $(v,i,V)$ is independent
  of $P$. With $\epsilon<1/(4c_*)$ the two end tests on
  $U$ also split.
* For fixed $i$, the remaining factor may depend jointly on
  $v,V$. At the displacement stops on both sides the law
  of the two remaining normalized displacements is dominated
  by the unrestricted product and independent of $P$.
  It obeys the square bound in (6) cited below with
  $D=11/20$. Both remaining lengths in the interval
  estimates are at least those needed for $m=5k$.
* The averaged dilation bound applies to the zero-integral
  kernel by [(6) of the joint estimate](../2026-12-29-fiber-mass/sampling.md#1-averaging-with-a-joint-weight),
  using the same calculation
  at exponent $11/20$. Thus for each choice of ends and summand the
  $L^1$ norm has a bound $C R^{-\eta_0}$ with
  $\eta_0>0$ independent of $\epsilon$.

There are at most $4^{4l+1}$ choices. Choose
$4\epsilon\log_2 4+\gamma\log_2 e<\eta_0/2$. This proves (2) after
reducing the exponent. Reflection in (1) is valid by
the invariance of the periodic sums under reversal,
since the height reverses and the matrix trace and
determinant are unchanged.

## 2. Neighboring ceilings with marked digits

Let $I\subset J$ have length $w$, let $a\le b$ belong
to its closure, and let $I'\subset I\cap(-\infty,a]$
be an interval. Suppose $w\asymp 2^{-\sigma k}$ with
$0<\sigma<1$ fixed and $L\le k^3$. Put $s=d(b)$ and
$$
                 C(b)=D(b)^2 b^{2s}/a_b ,
$$
using the constants from
[the order calculation](../2026-12-29-denominators/variation.md).
This function is Hölder and positive. We use the following
estimates, with $R=2^k$:
$$
 \begin{aligned}
 \|\rho_b^T-\zeta_b^T\|_{{\rm TV},I\cap(-\infty,b]}
                   &\ll w^{2s}\log(e/w),\\
 \int_{I'}|\phi_R*(\rho_b^T-\rho_a^T)|\,dt
                   &\ll k^3 w^{2s}+R^{-11/20}+R^{-2},         \tag{3}
 \end{aligned}
$$
where $\zeta_b^T$ is the image by $3+x+y$ of
$a_b(3+x+y)^{-2s}\eta_b(dx)\eta_b(dy)$ with the indicated
digits tested by $T$. Here $\eta_b=J_b\kappa_b$ is the
[one-root measure](../2026-12-29-denominators/root.md),
$x$ gives the negative arm in outward order and $y$ the
positive arm. The definition on the two arms is always
taken with central digit 3.

For the first line of (3), use the
[two-exterior formula](../2026-12-28-ceiling/arms.md)
and exactly the switch estimate for
[(16) of the order proof](../2026-12-29-denominators/variation.md#1-two-convolution-masses-on-a-short-interval).
At height $t\in I$, $t\le b$, the digit at zero is 3,
the central test passes, and the actual attachment for
$x$ is $1/(t-x)$. The replacement $1/(b-x)$ costs
$O(w^s)$ for each possible switch among the first
$O(\log(e/w))$ positions. Each such near-equality event
for the latter attachment depends on $x$ alone, leaving
a cost $O(w^s)$ for the band on the other arm. Beyond
these positions the sum of errors can be taken $O(w^{2s})$.
The marks only decrease these bounds. The same proof
applies to subintervals of $J$ within distance $2w$
of the ceiling on its left. An interval near a boundary
of $J$ can simply be clipped to $J$.

In the second line first replace the two laws by the
corresponding $\zeta$'s. Enlarge $I'$ by $1/R$ at each
end. The part outside $J$ or above its respective ceiling
costs $O(R^{-11/20})$ by the one-arm bounds for each law.
For the rest apply the first line. Couple the $\kappa$
laws at $a,b$ to
$h=\max(L,\lceil 5k+10\rceil)$ digits on each arm,
independently on the two arms. The disagreement probability
per arm is $O(k^3 w^s)$. Indeed in the
[end-law comparison](../2026-12-28-ceiling/arms.md#4-a-quantitative-change-of-the-two-end-laws)
use length $2h+C k$ in place of a constant multiple of
$\log(e/w)$, with $C$ sufficiently large. Both the
exponent change and the sum of the one-site switch bounds
cost $O((h+C k)w^s)$ and the two-end error can be taken
$O(w^2)$. On disagreement of either pair of prefixes,
the band on the other arm gives a factor $O(w^s)$.
Here $w^{d(a)}\asymp w^s$ by Hölder continuity.

On agreement, $T$ is identical. The two sums differ by
$O(2^{-h})$ and the cost of translating the smoothing kernel
is $O(R2^{-h})$. A change of root test on the first $2k$
sites requires a height within $O(w)$ of $b$ computed with
the $b$ attachment. The unseen tail in these tests costs
$O(2^{2k-h})$ in height, which is smaller than $w$.
Use the same switch and extra band bounds. Beyond $2k$
the cost is $O(2^{-2ks})$ by the one-sided tail estimate
at either ceiling. Finally the changes of the smooth weight
and of $a_b$ are $O(k w^s+2^{-h})$ times the band mass
$O(w^s)$ by the same comparison. This proves (3).
