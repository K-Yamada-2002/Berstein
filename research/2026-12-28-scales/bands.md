# Smoothing at a prescribed continuant scale

We need an upper estimate that counts **all** short residual
prefixes. A bound on the mass of their long extensions would not
by itself control the count. In this file we give the finite
scale estimate used in [the cover theorem](covers.md).

Use the notation of the [word estimates](../2026-12-28-absolutely/words.md)
with $A=4$, $D=11/20$, $c=\lceil\log_2 25\rceil$, $s(t)=d(t)$,
$w_t(v)=\ell_v^{s(t)}$, and write $x_v=F_v(0)$.
For a nonnegative smooth compactly supported $\chi$ on the line,
$N$ a positive integer and $e=2^{-N}$ set
$$
 \lambda_{t,N}=
    \sum_{v\in\mathcal V(t)}w_t(v)
       \chi\big(\log(\ell_v/e)\big)\delta_{x_v}.
$$
Here $\mathcal V$ uses the minimum at both ends and the sum is
over all lengths. Scales are comparable to $e$ with fixed constants.
In particular the total mass is $O(1)$ by (1) of the word estimates.

Let $f,g$ be $C^2$ with fixed bounds on first and second derivatives
and on the reciprocals of first derivatives. Let $\psi$ be a
Schwartz kernel of zero integral and $\psi_R(x)=R\psi(Rx)$.
The result needed here, for $R=2^n$, $\pi:[0,1]\to[4,5]$
Lipschitz with constant at most 1, and dyadic cells $I$ of length
$1/R$, is
$$
 \sum_I |I|
 \sup_{\substack{y\in I,\ |z-y|\le5/R,\ |u-\pi(y)|\le5/R\\
                  u\in[4,5],\ n\le N\le 64cn}}
 \left|\big(\psi_R*f_*\lambda_{u,N}*g_*\lambda_{u,N}\big)(z)\right|
                 \ll R^{-\gamma_1}                              \tag{10}
$$
for some $\gamma_1>0$. All Fourier estimates below are for finite
measures. Constants may depend on $\chi,\psi$ and the indicated
derivative bounds.

## 1. Interval mass

For $\ell_v\asymp a$ in any fixed ratio band, $0<a\le1$,
the corresponding minimum-test sum with just the weights
$w_t(v)$ has mass $O(1)$ and gives $O(h^{s(t)})$ on intervals
of length $h\ge c_0 a$ for any fixed $c_0>0$. To see this,
enlarge $h$ by a fixed factor so that every word in the band
reaches scale at most $h$ (large $h$ is trivial). Stop each
word at that scale. Boundedly many stopped intervals can meet
the specified interval by disjoint interiors and length
comparability. For each prefix $p$ the remaining word has scale
comparable to $a/\ell_p$, hence its weight sum is bounded by
(1) in the scale form. This proves the claim.

## 2. Fixed cap

First, uniformly for $n\le N\le64cn$ we prove
$$
       \|\psi_R*f_*\lambda_{t,N}*g_*\lambda_{t,N}\|_1
                     \ll R^{-\eta_1}                           \tag{11}
$$
at some $\eta_1>0$, including when $\psi$ is replaced by $\psi'$.
Follow the [averaged dilation proof](../2026-12-28-absolutely/smoothing.md),
with its zero-integral and smooth-map extensions. In particular
for measures $P,Q$ in fixed bounded intervals with total variations
of bounded mass and satisfying $|P|(J),|Q|(J)\ll |J|^D$ for
$|J|\ge1/T$, the function
$$
        \mathcal N(a)=\|\psi_T*(a\cdot)_*P*Q\|_1
$$
has Lipschitz constant $O(T)$, is bounded, and its integral
over a fixed bounded slope range is $O(T^{1/2-D})$. The proof
there applies to complex measures since all physical-space
upper bounds can use total variations, and Plancherel uses
absolute squares.

Take $\beta=1/(10000c)$ and set
$$
        \Delta=R^{-1+\beta},\quad \rho=R^{-2\beta/3},\quad
        T=R\Delta\rho,\quad B=\lfloor \beta n/(8c)\rfloor .
$$
Stop the first arm at its first prefix $p$ of scale $\le\Delta$
and write it as $pv$. The length $l$ of $p$ is between $n/(2c)$
and $n+2$ for large $n$, and $\ell_v\asymp e/\Delta\ll R^{-\beta}$.
Work at each fixed $l$. We may restrict throughout to a fixed
broad ratio band on $\ell_v/(e/\Delta)$ independent of $p$.
Take this band broad enough also for the changed cutoff below.

Replace membership of $pv$ by the separate minimum tests on
$p,v$ and on the $2B$ letters about the join. For each of the
$O(n)$ possible lengths of $v$ this costs $O(B2^{-DB/2})$ in
$L^1$ by (3) of the word estimates. The length of $v$ is at least
$\beta n/c-O(1)$, so both pieces have enough letters. Stop $v$
at its first prefix $j$ of scale $\le\rho$. This exists for large
$n$, and $|j|\ge2\beta n/(3c)$. The short test now uses just
$p,j$. In both the product factor $(1+\rho_p x_v)^{-2s(t)}$
and the log scale cutoff replace $x_v$ by $x_j$ at total cost
$O(\rho)$ in $L^1$ by the bounded weight sums.

The remaining cutoff is
$$
 \chi\left(\log(\ell_p/\Delta)-2\log(1+\rho_p x_j)
                 +\log(\ell_v\Delta/e)\right).
$$
By Fourier inversion it is an integral of a factor depending on
$p,j$ and a factor depending on $v$, of moduli one, against a
fixed finite complex measure. This is why the scale cutoff was
chosen smooth. For each frequency the factor on $v$ can be
incorporated in the measure $P$ of $(x_v-x_j)/\rho$, with
weights $w_t(v)/w_t(j)$ for the specified $j$ and scale band.
It is independent of $p$. The factor on $p,j$ disappears on
taking the norm at fixed $p,j$.

Stop the second arm at its first prefix $k$ of scale
$\le\Delta\rho$, with normalized law $Q$ of the displacement
from $g(x_k)$ divided by $\Delta\rho$, using the original
$g_*\lambda_{t,N}$ weights in that cylinder divided by $w_t(k)$.
This stop exists as $e\le R^{-1}$. For $P,Q$ the remaining words
after $j,k$ respectively have scales comparable to
$e/(\Delta\rho)\le1/T$. Their relative weights are bounded by
a constant times their own weights. Section 1, and uniform
bi-Lipschitz bounds for the normalized maps, give the required
interval bounds and bounded masses, including for the total
variation of $P$. The support bounds are immediate.

Linearize $f\circ F_p$ about $x_j$ at cost $O(R\Delta\rho^2)$
in $L^1$, since its second derivative is $O(\Delta)$. After
translation and rescaling at fixed $p,j,k$, the integral is
bounded by
$$
          w_t(p)w_t(j)w_t(k)
              \mathcal N((f\circ F_p)'(x_j)/\Delta).
$$
The remaining bounded product factor and short test depend on
$p,j$ only. By the [slope estimate](../2026-12-28-absolutely/slopes.md)
at $H=T^2$ the $p$-weights put $O(T^{-2})$ in any slope
interval of length $T^{-2}$. This applies to the stopped family
at fixed $l$ by positivity. Bounding the supremum of $\mathcal N$
on such intervals by its average plus $O(1/T)$ gives a sum
$O(T^{1/2-D}+1/T)$ after the $p$ sum, apart from the $j,k$
weights. The latter have bounded sums by the scale bound.
Integrate the absolute Fourier weight. Summing also over $l$
costs at most $O(n)$, so all errors and the main term give (11)
with a power saving. This argument covers a band down to
$e=R^{-1}$, where the original long fixed-length measures could
give inadequate control of the number of distinct prefixes.

## 3. Moving cap at comparable logarithmic scales

Fix $N$ in the stated range. Use bins of adjacent dyadic cells,
of length at most $W=R^{-\zeta}$, with $O(1/W)$ bins. Take
$0<\zeta<\min(\eta_1/2,1/(8c))$. In each bin $J$ set
$t=\min(5,\sup_J\pi+W)$. Then $0\le t-u\le3W$ for all its
eligible parameters at large $n$. Every word in the band has
length between $n/c-O(1)$ and $64cn+O(1)$. Thus the coefficients
of $\lambda_{u,N}$ are bounded by a fixed multiple of those of
$\omega=\lambda_{t,N}$, and there is a simultaneous positive
bound $E$ for the absolute differences of weights with
$$
                     \|E\|\ll n^2 W^D .
$$
Indeed the change of exponent costs at most $O(nW^D)$ times
the weights at $t$ by (4) of the word estimates. For a membership
change some one-site minimum must lie in $[t-3W,t]$. For each
fixed length and site, fix the shorter side and use (2) of the
word estimates on the longer side, with its extremizing terminal
argument. This side has length at least $n/(2c)-O(1)$ and the
scale cutoff can be dropped for this upper bound. The sum of
the shorter side is bounded. Sum over lengths and sites.
The indicator of this test is independent of the moving $u$.

The convolution error in a cell is bounded by the two positive
products $f_*E*g_*\omega$ and $f_*\omega*g_*E$ convolved with
a majorant $C R(1+R|x|)^{-10}$, increasing $C$ to allow all
shifts of size at most $6/R$ from any point of the cell. In the
bin, for each atom of the error, the second factor in the
product capable of coming within $W$ of that bin has mass
$O(W^D)$ by Section 1 and the derivative bounds. Integrating
the majorant gives an error $O(n^2 W^{2D}+R^{-3})$ per bin,
using the tail of the majorant for the remaining pairs.
For the fixed-cap main term the sum of cell lengths times
the supremum in the enlarged cells is bounded by a constant
times its $L^1$ norm plus $R^{-1}$ times the $L^1$ norm of
its derivative, hence $O(R^{-\eta_1})$ by (11). Sum over bins
and the $O(n)$ choices of $N$. The resulting bound
$$
    O\left(n W^{-1}
          (n^2 W^{2D}+R^{-3}+R^{-\eta_1})\right)
$$
proves (10), since $2D>1$.
