# A uniform band estimate at fixed threshold

Use the notation and constants of the [word](words.md) and
[slope](slopes.md) estimates. In particular $D=.55$, $c=\lceil
\log_2((A+1)^2)\rceil$, $\beta=1/(10000c)$ and $R=2^n$.
Write $k_R(x)=Rk(Rx)$ for dilation of a kernel. We use Schwartz
functions $\psi$ with Fourier support in a fixed compact annulus
separated from 0. Estimates are uniform for a bounded family in
the Schwartz space.

Take either $\mu_{t,5n}$ or its restriction by a test on the last
$\le n/2$ letters (any subset of the possible suffixes), with no
renormalization. For two such measures $\mu^1,\mu^2$,
$$
       \|\psi_R*\mu^1*\mu^2\|_1\le C R^{-\eta},
                   \qquad \eta=\beta/(128c).                  \tag{5}
$$
The constants are independent of the two tests. This finite-scale
proof uses an averaged dilation as in the
[earlier fixed-system proof](../2026-12-28-slices/renewal.md)
but takes its slope estimates from finite words. In particular the
measures need not be Gibbs measures and no renewal theorem is used.

## Averaging in a slope

Let $P,Q$ be positive measures of bounded mass in $[-2,2]$ with
$P(U),Q(U)\le C|U|^D$ for intervals of length at least $1/T$,
where $T\ge1$. For bounded real $a$ put
$$
 N(a)=\|\psi_T * (a\cdot)_*P * Q\|_1 .
$$
This is bounded, and is $O(T)$-Lipschitz by the $L^1$ norm of the
derivative of the kernel. For any fixed $C_0$,
$$
           \int_{-C_0}^{C_0} N(a)\,da \ll T^{1/2-D}.          \tag{6}
$$
Indeed $\int_{-CT}^{CT}|\widehat P(\xi)|^2d\xi\ll T^{1-D}$ for
each fixed $C$, by inserting a Gaussian majorant and integrating
the physical kernel $O(T e^{-c' T^2|x-y|^2})$ using the interval
estimate. The same holds for $Q$. In the integral over $a$ of
squared $L^2$ norms, use Plancherel, the frequency band
$|\xi|\asymp T$ and
$\int_{-C_0}^{C_0}|\widehat P(a\xi)|^2da\ll T^{-D}$,
then integrate $|\widehat Q|^2$ to get $O(T^{1-2D})$.
Outside a sufficiently large fixed output interval the $L^1$
tails are $O(T^{-2})$ by Schwartz decay. Apply Cauchy–Schwarz
on the remaining bounded region. This proves (6).

## Stopping on the first side

Take $n$ sufficiently large, and put
$$
 \delta=R^{-1+\beta},\quad \rho=R^{-2\beta/3},\quad
 T=R\delta\rho=R^{\beta/3},\quad B=\lfloor\beta n/(8c)\rfloor .
$$
Stop the first word at its first prefix $p$ of scale $\le\delta$.
Then $\delta/C_A<\ell_p\le\delta$ and its length $l$ satisfies
$n/(2c)\le l\le n+2$. Write the rest as $v$, of length $5n-l$.
The suffix test lies entirely in $v$. Work one length $l$ at a time.

Replace the test $pv\in\mathcal V_{5n}(t)$ by membership of the
two separate words and the test on the $2B$ letters around their
join. For this length the error in (5) is $O(B2^{-DB/2})$ by
(3) of [words.md](words.md), the upper product bound and the
bounded $L^1$ norms of the kernel and the other measure.
Stop $v$ at its first prefix $j$ of scale $\le\rho$. Its length
is between $2\beta n/(3c)$ and $2\beta n/3+2$, so the join
test depends only on $p,j$. In the weight
$$
             w_t(p)w_t(v)(1+r_p x_v)^{-2s(t)}
$$
replace $x_v$ in the last factor by $x_j$. This costs $O(\rho)$
in $L^1$ by (1). The remaining factor is bounded by 1 and depends
only on $p,j$.

For each $j$ take the law $P$ of
$Z=(x_v-x_j)/\rho$ with weights $w_t(v)/w_t(j)$, retaining
$v\in\mathcal V_{5n-l}(t)$ with this prefix and the specified
suffix test, without the join test. This law is independent
of $p$ at fixed $l,j$, is supported in $[-1,1]$ and satisfies
the hypotheses for (6). Indeed the remaining word has length
$\ge 2n$ for large $n$, the weight ratio is bounded by its own
weight, and $(F_j(x)-x_j)/\rho$ is uniformly bi-Lipschitz by
the derivative formula and the stop bounds. Apply (2).
Similarly stop the second arm at its first prefix $k$ with
scale $\le\delta\rho$. Use the law $Q$ of its displacement
from $x_k$, divided by $\delta\rho$, with weights divided by
$w_t(k)$ and with that arm's original restrictions. The same
bounds apply. Both sums of stop weights $\sum_j w_t(j)$ and
$\sum_k w_t(k)$ are bounded by (1) in the scale version.


## Linearization and the sum over stopped prefixes

For each $p,j,k$, on the retained inputs,
$$
        F_p(x_v)=F_p(x_j)+\rho F_p'(x_j) Z+O(\delta\rho^2)
$$
by $|F_p''|\le2\ell_p$. Translating the kernel thus costs
$O(R\delta\rho^2)=O(T\rho)$ in $L^1$ after summing the bounded
masses. Translate the output by $-F_p(x_j)-x_k$ and scale by
$1/(\delta\rho)$ inside the $L^1$ norm for each triple.
After the triangle inequality the term with factor
$w_t(p)w_t(j)w_t(k)$ is at most $N(F_p'(x_j)/\delta)$.
Here the join test and the remaining factor can be discarded
since they are constants between 0 and 1 for this triple.
The choice to stop at $p$ depends only on $p$.

At fixed $l,j,k$ the slopes have absolute value in
$[1/(4 C_A),1]$. Partition this signed range into intervals
of length $T^{-2}$ (allowing the last interval to extend).
The [slope bound](slopes.md) for $H=T^2$ bounds each interval's
mass in $p$ by $C T^{-2}$. Compare the supremum on each interval
with its average using the Lipschitz bound for $N$. Hence
$$
       \sum_p w_t(p) N(F_p'(x_j)/\delta)
       \ll \int_{-2}^2 N(a)\,da+T^{-1}
       \ll T^{1/2-D}+T^{-1}.
$$
Sum the remaining stop weights and the $O(n)$ possible $l$.
The final upper bound is
$$
        Cn\big(B2^{-DB/2}+\rho+T\rho+T^{1/2-D}+T^{-1}\big)
                       \ll R^{-\eta}.
$$
Indeed $D\beta/(16c)>\eta$ and $\beta(D-1/2)/3>\eta$.
This proves (5), absorbing bounded $n$. The stop in $p$ can be
sharp because the concentration estimate is for a positive
distribution and therefore passes to any subfamily.


## Extensions used for lower estimates

The same (5) holds with the following changes, simultaneously.

* Either arm may use any of the four end conditions in
  [Section 5 of the word estimates](words.md#5-other-end-conditions-including-safe-words).
  For $pv$ use the inherited tests of (10), with the short
  $--$ test at the join. By the extension of (3) the same error
  estimate applies. The new separate test on $v$ is independent
  of $p$ and subwords used for upper bounds always belong to
  the original minimum-test family. The $p$ test restricts a
  positive measure when using the slope bound.
* Each arm measure can be pushed forward by its own map $f$ or
  $g$ satisfying the bounds at the end of [slopes.md](slopes.md).
  The linearization now uses $f\circ F_p$, whose second derivative
  is $O(\delta)$ by the chain rule. In $Q$ subtract $g(x_k)$ and
  scale $g(x)-g(x_k)$ by $1/(\delta\rho)$. This leaves bounded
  support in a fixed interval and preserves the concentration
  bound with a fixed constant. Equation (6) holds on this
  enlarged support by the same tail estimate. Use a correspondingly
  enlarged bounded slope range in (6) and its subsequent application
  since $|f'|$ need not be at most 1.
* A bounded Schwartz family with **zero integral** suffices,
  with no Fourier support condition. Only (6) needs attention.
  On a dyadic band $|\xi|\asymp H$ with $1\le H\le T$ use (6)'s
  proof at frequency $H$, gaining $O(H^2/T^2)$ from the squared
  kernel transform at the origin. This contributes
  $O((H/T)^2 H^{1-2D})$ to the averaged squared norm. The unit
  ball contributes $O(T^{-2})$. For $H\ge T$ the Gaussian proof
  now gives a Fourier integral up to $C H$ bounded by
  $O(H T^{-D})$ for each measure, by using the available bound
  at $1/T$ for smaller radii. Thus this band contributes
  $O((T/H)^4 H T^{-2D})$. Summing the geometric series gives
  the same $O(T^{1-2D})$. These bounds also apply to the spatial
  derivative kernel, which has zero integral.
