# Bounds at the actual height

Let $\Lambda(t)=2d(t)-1$. We prove that outside a single
set of Hausdorff dimension less than 1 in the interior of
$J=[4,4.39]$ there are simultaneous estimates
$$
 \begin{aligned}
 \#\{B\in\mathcal B_k:F_t\cap B\ne\varnothing\}
                                     &\ll_t r^{-\Lambda(t)},\\
 \sum_{B\in\mathcal B_k} m_t(B)^p
                                     &\ll_t r^{(p-1)\Lambda(t)}
 \end{aligned}                                                   \tag{8}
$$
at **all** dyadic scales $r=2^{-k}$. Here $p>1$ is fixed,
and the limiting measure and product cylinders are those in
[Section 3](conditional.md#3-a-pointwise-version-for-fine-partitions).
We will keep $p\le2$. All auxiliary error exponents below
are positive and independent of the particular level.

## 1. Fixed-ceiling upper bounds

First freeze $b\in J$, put $s=d(b)$ and let $N=r^{-K}$
for fixed large $K$ as in [(4)](conditional.md) with $A_0=2$.
A stop $U$ always has $1/25<\ell_U/r\le1$. In using
[the sampling estimate](sampling.md) take the scale band
$[1/50,2]$ and a smooth cutoff equal to 1 on $[1/25,1]$.

For the count use a fixed smooth nonnegative test equal to
1 for both stop scales and $|u|\le2$, supported on the larger
scale band and $|u|\le3$. Multiply $A_{b,r}$ by a sufficiently
large constant to give $C_{b,r}$. Then $C_{b,r}$ dominates
$r^{2s-1}$ times the number of stop pairs from $\mathcal V(b)$
whose rectangles meet $3+x+y=t$, since the positions within
each cylinder differ from its center $x_U$ or $x_V$ by at
most $r$. By [(5)](sampling.md),
$$
                 \|(C_{b,r}-C g_b)_+\|_1\ll r^{c_5}.           \tag{9}
$$

For the second assertion, let $f^b_{N,B}(t)$ use the
normalization and rational exclusions at $b$ in (1),
retaining the shift $t$. A contributing rectangle at scale
$r$ must have $U,V\in\mathcal V(b)$, since $N$ is so much
larger than $r^{-1/2}$ that both stops lie in the open part
of the [exit decomposition](../2026-12-29-denominators/exits.md).
Use $Y=N\sqrt r/20$. On each arm, the image of
$\mu_{b,N}$ restricted to $F_U([0,1])$ in the coordinate
$z=F_U^{-1}(x)$ is bounded above as a measure by
$$
                         C r^s\lambda_{b,Y}(dz) .              \tag{10}
$$
Indeed if $Q_v\le Y$ then $Q_{Uv}\le2Q_U Q_v\le N$,
and the inward fraction at the new junction belongs to
the four-digit hull. Thus the free test on $z$ is necessary.
The density change is at most $N^{2(1-s)}\ell_U\ll
r^s Y^{2(1-s)}$.

For $q=(l,a,\sigma)$ in the larger parameter range
$l\in[1/50,2],\,a\in[0,1],\,\sigma=\pm1$ put
$$
      h_q(z)=\frac{\sigma l z}{1+a z}.
$$
Then $F_U(z)=x_U+r h_{q_U}(z)$. The derivatives of these
maps are bounded above and away from zero in absolute
value and the second derivatives are bounded. Let
$\phi(q,q',u)$ be the density at $u$ of the sum of the
pushforwards by $h_q,h_{q'}$ of independent measures
$\lambda_{b,Y}$. The dependence on $b,r,Y$ is understood.
It follows from (10) that
$$
      f^b_{N,B}(t)
         \le C r^{2s-1}\,
              \phi\left(q_U,q_V,\frac{t-3-x_U-x_V}{r}\right)
                                                               \tag{11}
$$
almost everywhere. Almost-everywhere inequalities here
suffice for the integral estimates. We will use continuous
finite-order functions to pass to individual levels.

Take $1<p\le\min(2,p_0)$ from
[the restricted convolution bound](conditional.md#1-restricting-the-root-calculation).
Smooth $\phi$ in the last variable by a fixed nonnegative
smooth compactly supported mollifier at dyadic frequency
$H\asymp r^{-a_0}$, $a_0>0$ small. Write $\phi_H$ for
the result. We have
$$
     \|\phi\|_p+\|\phi_H\|_p\ll1,\qquad
     \|\phi^p-\phi_H^p\|_1\ll H^{-c_6}
$$
uniformly, by (3), its $L^p$ consequence and Hölder's
inequality. Also $\phi_H$ has supremum $O(H)$ and
Lipschitz norm $O(H^2)$ in **all** continuous arguments.
This follows by integrating the shifted mollifier against
the two measures using the uniform Lipschitz bounds on
$h_q$ in its parameters. Thus the smooth scale cutoffs
times $\phi_H^p$ meet the assumptions of (5), choosing
$a_0(p+1)<\nu$ there.

Raise (11) to power $p$, divide by $r^{(p-1)(2s-1)}$
and sum. Replacing $\phi^p$ by $\phi_H^p$ costs
$O(H^{-c_6})$ in $L^1$, since the change of variables
adds $r$ and $\sum_{U,V}r^{2s}\ll1$ by the scale sums
on open stops. For the smoothed upper bound enlarge to
all words in the scale band as in (5), with a fixed factor
since $r^{2s}\asymp(\ell_U\ell_V)^s$ there. We get
$$
 \left\|\left(
     r^{-(p-1)(2s-1)}\sum_{B\in\mathcal B_k} f^b_{N,B}(t)^p
                          -C g_b(t)\right)_+\right\|_1
                                                   \ll r^{c_7} . \tag{12}
$$
No constant here grows with $N$ or the length of the terminal
test.

## 2. Moving the ceiling

For $r=2^{-k}$ partition $J$ into $2^{\lfloor\sigma k\rfloor}$
equal cells of length $w\asymp r^\sigma$, $0<\sigma<
\min(c_5,c_7,1)$. Let $b=b_k(t)$ be the right endpoint of
the cell containing $t$. We may exclude all cell endpoints,
a countable set. Define
$$
       L_k(t)=(\varphi_{2^k}*g_{b_k(t)})(t)
$$
with a fixed nonnegative smooth compactly supported
mollifier $\varphi$ of integral one, taking $b$ constant
inside the convolution. We claim $\sup_k L_k(t)<\infty$
outside a set of dimension less than 1.

First, for each cell the smoothing error in $L^1$ is
$O(r^{c_8})$ by (3). Fix $\sigma<c_8$ as well.
For two right endpoints $a\le b$ of a cell and a nested
cell of the next partition, with $b-a\le w$, we have
on the larger cell $I$
$$
          \|(g_a-g_b)|_I\|_1\ll
                   w^{2d(b)}\log(e/w).                         \tag{13}
$$
To justify this local estimate take a dyadic smoothing
frequency $M\asymp w^{-B}$ with $B$ large enough for the
two errors from (3) to be $O(w^3)$. Use the
[prefix coupling](../2026-12-29-denominators/variation.md#1-two-convolution-masses-on-a-short-interval)
of $\kappa_a,\kappa_b$ on each arm to length
$m=\lceil(B+4)\log_2(1/w)\rceil$. If $a=b$ take identical
arms across the coupling. Otherwise the disagreement
probability per arm is $O_B(w^{d(b)}\log(e/w))$ by
[the end-law estimate](../2026-12-28-ceiling/arms.md#4-a-quantitative-change-of-the-two-end-laws).
On agreement of both the global $L^1$ cost of translating
the mollifier is $O(M2^{-m})$. On disagreement in one
arm, either sum lying within $O(1/M)$ of $I$ costs a
further $O(w^{d(b)})$ on the independent other arm by
the interval bounds. The integral on $I$ vanishes if
neither sum is close. This proves (13). The comparison
of successive $L_k$ now gives
$\|L_k-L_{k+1}\|_{L^1(J)}\ll r^{c_9}$ for some $c_9>0$,
summing over the cells and using $2d(b)>11/10$.

Here is a common exceptional-set argument. Suppose a
function at level $k$ has $L^1$ norm $O(r^\lambda)$ for
some $\lambda>0$ and on each cell of the finer partition
is uniformly Hölder of a fixed positive exponent with
constant $O(r^{-C})$. Divide each cell into intervals
of comparable size $r^{C'}$, with $C'$ sufficiently large.
Any such interval meeting the set of values of absolute
size above $r^{\lambda/2}$ has absolute value at least
$r^{\lambda/2}/2$ throughout its interior, for large $k$.
Thus $O(r^{-C'+\lambda/2})$ intervals cover that set
apart from partition endpoints. The limsup has Hausdorff
dimension less than 1. Apply this to $L_k-L_{k+1}$,
which is piecewise Lipschitz with constants $O(r^{-2})$.
The differences are then summable pointwise outside the
exceptional set, proving the claim.

Now use (9) and (12) per cell, replacing $g_b$ by $L_k$
at the same smoothing cost as above. The summed errors
are positive powers of $r$. The resulting positive-part
functions have polynomial Hölder bounds on each cell.
For (9) the count majorant is a sum with a fixed smooth
test and bounded total weights. For (12) the **left**
function before comparison to $L_k$ uses just the true
finite-order $f^b_{N,B}$, which are Lipschitz with polynomial
constants by summing the finitely many moving endpoints
as in (4), since $N=r^{-K}$. Raising to a fixed positive
power above 1 preserves such bounds. Thus both functions
to be majorized are $O_t(1)$ away from one exceptional
set of dimension less than 1.

If $F_t$ meets a rectangle then its stops belong to
$\mathcal V(b)$ for $b=b_k(t)\ge t$. This gives the
first inequality in (8) since $r^{2s-1}\asymp r^{\Lambda(t)}$
by Hölder continuity of $d$. Likewise
$$
              f_{N,B}(t)\le N^{4(s-d(t))}f^b_{N,B}(t)
                          \le C f^b_{N,B}(t)
$$
by monotonicity and $N=r^{-K}$. This proves the second
inequality in (8) for the finite-order masses. Use the
$\ell^p$ triangle inequality and the $\ell^1$ error
$O_t(r^2)$ in (4) to obtain it for $m_t$. Since
$0<\Lambda(t)<1$, the error is smaller than the bound
for the $\ell^p$ norm. This completes (8).
