# Smoothing with a fixed ceiling on each short interval

Write $\sigma=B\nu$ on $[A,A+1]$, extended by zero.
Let $\psi$ be any smooth function of compact support on
the line with integral zero and $\psi_R(x)=R\psi(Rx)$.
For dyadic $R=2^k\ge2$, we prove for some $\gamma>0$
$$
  \sup_{A\le t\le A+1}\|\psi_R*\rho_t\|_1+
                        \|\psi_R*\sigma\|_1\ll R^{-\gamma}.    \tag{7}
$$
Use the notation of [the finite comparison](two.md).

## 1. Approximation by period sums

For any fixed smooth compactly supported kernel $\phi$,
not necessarily of integral zero,
$$
 \begin{aligned}
 \|\phi_R*(\rho_t-\rho_{t,n})\|_1&\ll (1+R)e^{-cn},\\
 \|\phi_R*(\sigma-P_n^*)\|_1&\ll (1+R)e^{-cn}.                 \tag{8}
 \end{aligned}
$$
For the first statement use convergence of the
[periodic marginals](../2026-12-28-periods/cycles.md)
on the central $2\lfloor n/4\rfloor+1$ digits. The truncation
changes the height by $O(2^{-n/4})$, costing $O(R2^{-n/4})$
in $L^1$ by translation of the kernel. For the second use
(4) and integration by parts, since the measures have bounded
support and $\|\phi_R'\|_1=O(R)$. We allow the positive
constant $c$ to decrease.

We will also use
$$
           \rho_t(J)\ll |J|^{d(t)}
$$
for all intervals $J$. This follows by the one-arm estimate
of [the finite comparison](two.md#1-uniformly-for-every-second-position)
at any height, then letting $n$ tend to infinity and applying
weak convergence on open intervals. The estimate for
$\rho_{t,n}$ holds directly for $|J|\ge C 2^{-n/5}$.

## 2. A fixed-ceiling bound

Choose $n=\lceil C_0 k\rceil$ with $C_0$ sufficiently large
for (8), and $n\ge20k$. Put $m=5k$. Write the cycle beginning
just before the center in the form
$$
                   U^{\rm rev}\,i\,V\,W,\qquad |U|=|V|=m.
$$
Here $i$ is the designated digit, $U,V$ read outward and
$|W|=n-2m-1$. We can replace its height by $i+x_U+x_V$
at $L^1$ cost $O(R2^{-m})$ with $x_v=F_v(0)$.
Put $s=d(t)$, and start with independent minimum-test
length measures on $U,V,W$ at $t$, with product weights
$\ell_U^s\ell_V^s\ell_W^s$. The following two replacements
reduce the remaining restriction and weight factor to
functions of $i$ and the first and last $l=\lfloor\epsilon k\rfloor$
digits of the three blocks. Take $\epsilon>0$ sufficiently
small and $k$ large.

* Require the minimum test on the last $l$ digits before
  and first $l$ digits after each remote join, and also on
  the $2l+1$ digits around $i$. A true cycle passes these
  tests. If some actual site exceeds $t$, then either its
  minimum in its original block lies within $C2^{-l/2}$
  of $t$ (site far from both ends), or its minimum in
  the corresponding short test does (site within $l/2$
  of an end or the central site). The bounds use distance
  at least $l/2-O(1)$ to both exteriors in the test being
  used. In the first case use the interval estimate on
  one long adjacent side of that block. In the second use
  the direction leading into that block, or into $V$ at
  the center. Sum the remaining pieces by the length bounds.
  This is the argument of
  [Section 3 of the word estimates](../2026-12-28-absolutely/words.md#3-concentration-and-an-interface-test).
  The cost in product mass is $O(n 2^{-D l/2})$.
* The ratio of $e^{-s\lambda}$ to the three block weights
  is bounded, and can be replaced with absolute error
  $O(2^{-l})$ by a function of these same digits. Indeed
  the derivative at the start of each block in the cycle
  contributes the factor $(1+\rho_v x)^{-2s}$ in addition
  to $\ell_v^s$, where $\rho_v=F_{v^{\rm rev}}(0)$ and
  $x$ is the infinite following fraction. Both arguments
  admit these truncations. The single digit contributes
  $(i+x)^{-2s}$ with $x$ the tail starting at $V$. The
  errors are uniform also for $i=1,2$.

Both costs bound the $L^1$ error up to constants by the
bounded kernel norm and independent masses. Sum out $W$.
After splitting by the two ends of $U$ and $V$ and by $i$,
there are at most $A^{4l+1}$ terms with bounded scalar
coefficients multiplying translates of
$$
            \psi_R*\mu_{t,m}^{(1)}*\mu_{t,m}^{(2)} .
$$
Here each measure is the original minimum-test sum of
point masses at $x_v$, restricted to one specified prefix
and suffix. The [fixed-cap estimate (5)](../2026-12-28-absolutely/smoothing.md)
bounds its displayed norm by $C R^{-\eta}$ for some fixed
$\eta>0$. To check the extra prefix constraint there, take
$\epsilon<1/(4c_*)$, $c_*=\lceil\log_2((A+1)^2)\rceil$.
The first prefix is contained in the initial stop $p$ of
that proof, so its only effect is to restrict the positive
slope sum. The second prefix just restricts the second law,
preserving every upper estimate. Both suffix constraints
are already allowed. The zero-integral extension applies.
Choose $4\epsilon\log_2 A<\eta/2$ as well. This proves
the first estimate in (7), including the finite version for
$\rho_{t,n}$ at this choice of $n$.

## 3. From single sites to maxima

Partition $(A,A+1]$ into half-open intervals $I$ of lengths
comparable to $W=R^{-\theta}$, for a fixed sufficiently small
$\theta>0$. Use $n=\lceil C_0 k\rceil$ as above, increasing the
fixed $C_0$ if needed. For their right endpoints $b$,
[(5)](two.md) bounds the sum of the costs of replacing
$P_n^*|_I$ by $\rho_{b,n}|_I$ by $O(n W^{2D-1})$.
Indeed $n W^D$ tends to zero and the lower bound on $n$
is satisfied in every interval.

The norm of $\psi_R*(\rho_{b,n}|_I)$ is at most the norm
for the unrestricted measure plus $O(R^{-D})$. At distance
greater than the kernel radius from both endpoints the
convolution is either the unrestricted one or zero. The
boundary contribution uses the interval bound on
$\rho_{b,n}$ within twice the kernel radius, which is
$O(1/R)$. Thus the total norm for $P_n^*$ is at most
$$
       C\big(n W^{2D-1}+W^{-1}(R^{-\gamma_0}+R^{-D})\big),
$$
with $\gamma_0>0$ from Section 2. Take
$\theta<\min(\gamma_0,D)/2$ and use $2D>1$ and (8).
This proves (7). It is enough to compare maximum and site
**on each bin separately** at its own fixed ceiling.
No maximum selection rule is needed inside the slope estimate.

## 4. Densities and moduli

Let $\phi$ be nonnegative, smooth, of compact support with
integral one, and use $\psi=\phi-\phi_{1/2}$ in (7). For
$\xi=\rho_t,\sigma$ the successive differences have supremum
norm $O(R)$ by bounded masses. Interpolation gives a bound
$O(R^{-\gamma'})$ in $L^p$ for some $p>1,\gamma'>0$.
Consequently the dyadic smoothings converge in both $L^p$
and $L^1$ with power error to the density of $\xi$ by weak
convergence. For translations by $h$ approximate the density
at $R\asymp |h|^{-1/3}$. The smoothing changes in either
norm by $O(R^2 |h|)$ by the derivative bound, so both
translation moduli have a uniform positive power.
The claims for $\nu$ follow by dividing by $B$, extended
by constants outside the endpoints since it is Hölder and
bounded below by [the equilibrium estimate](../2026-12-28-periods/limits.md).
In particular
$$
     \|\phi_R*\xi-\xi\|_{\rm TV}\ll R^{-\gamma'}
                  \quad(\xi=\rho_t,\sigma,\nu),                \tag{9}
$$
after decreasing the exponent. This proof of the moduli
uses the fixed-cap estimate and the periodic expansion.
It does not use a regularity assumption on $\nu$ or a
pointwise bound on the densities.
