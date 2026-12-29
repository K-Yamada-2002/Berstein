# The number of close pairs of denominators

Use [the centers](centers.md) in a fixed compact interval
$J_0\subset(0,\infty)$. There are $O(M^\delta)$ words in
the range and the same order as a lower bound for a nonempty
interior. Our bound on **pairs** is
$$
 M^{-2\delta}\#\{(W,W'):|\theta_W-\theta_{W'}|\le\rho\}
    \ll \rho^\delta(1+|\log\rho|)
               \quad (M^{-1/2}\le\rho\le1).                  \tag{15}
$$
The words in this count need not be different.

Write $\rho_0=M^{-1/2}$. Split each word as $UV$ when $\ell_U$
first crosses $\rho_0$. Then $\ell_V\asymp\ell_U\asymp\rho_0$.
Take the finite sets of all resulting initial words and of all
resulting final words. We can work with their **whole product**
for an upper bound. Both cardinalities are $O(\rho_0^{-\delta})$
by the primitive graph cylinder bounds. Bounded ends and cutting
inside a two-digit edge give only constant factors. Put mass
$\rho_0^\delta$ per initial or final word on each side.
The resulting marginal measures on $r_U$ and $x_V$ each give
mass $O(h^\delta)$ to every interval of length $h\ge\rho_0$.

For $x_V$ stop the first digits of $V$ at scale $h$. There
are boundedly many possible stopped prefixes in such an
interval, and $O((h/\rho_0)^\delta)$ choices from there.
For $r_U$ apply the same separation to the beginning of the
reversed $U$ and hence to suffixes of $U$. The number of
possible remaining prefixes of $U$ has the same bound, by
counting from any vertex of the graph. This argument does
not require reversal invariance of the marked graph.

On the original word pairs, logs of the centers, up to sign
and a common shift, can be replaced to $O(\rho_0)$ by
$$
   g(U,V)=\log d_U^2+\log f(c_V,d_V)+2\log(1+r_U x_V).
$$
Indeed $d_{UV}=d_U d_V(1+r_U x_V)$ and
$r_{UV}=r_V+O(\rho_0)$. Hence a pair in (15) gives
$|g(U,V)-g(U',V')|\le C\rho$ for a fixed $C$.

Use the Gaussian $K(z)=e^{-z^2}$ and write $dU,dV$ for
the masses just defined. By positivity on $[-C,C]$, the
quantity on the left of (15) is bounded by a fixed multiple of
$$
 \int K\left(\frac{g(U,V)-g(U',V')}{\rho}\right)
                                  dU\,dU'\,dV\,dV'.
$$
Write $K(z)=\int e^{itz}\,d\gamma(t)$ for the centered Gaussian
probability law of variance 2. The last display is
$$
 \begin{aligned}
 &\int \left|\int e^{it g(U,V)/\rho}\,dU\,dV\right|^2
                                                      d\gamma(t)\\
 &\ll \iint \left|\int e^{it g(U,V)/\rho}\,dV\right|^2
                                               dU\,d\gamma(t)\\
 &=\int K\left(\frac{g(U,V)-g(U,V')}{\rho}\right)dU\,dV\,dV'
 \end{aligned}
$$
by Cauchy-Schwarz in $U$, using its bounded total mass.
This is why one can use a common first part $U$ without
assuming that the original nearby centers have common digits.

With $V,V'$ fixed, put $\Delta=|x_V-x_{V'}|$. The difference
in the last integral only depends on $U$ through $r_U$.
As a function of $r_U$, its derivative has magnitude
$$
                  \frac{2\Delta}{(1+r_U x_V)(1+r_U x_{V'})}
                      \ge \Delta/2 .
$$
Thus its absolute value is at most $l\rho$, for an integer
$l\ge1$, on a set of $U$ of mass
$O(\min(1,(l\rho/\Delta)^\delta))$. Use 1 in the minimum at
zero separation. Summing the Gaussian tails yields the same
bound up to constants with $l=1$ for the integral over $U$.
For fixed $V$, the mass of $V'$ with $\Delta\le\rho$ is
$O(\rho^\delta)$, and each dyadic range from $\rho$ through 1
also contributes at most $O(\rho^\delta)$ after weighting.
This proves (15).

## Smoothing at a much finer scale

Convolve $\nu_M$ on $J_0$ with a fixed nonnegative smooth
probability density supported in $[-1/2,1/2]$, rescaled to
width $h=M^{-\lambda}$. Denote the result by $\mu_M$.
We claim
$$
 \sup_M I_s(\mu_M)<\infty,\qquad
 I_s(\mu)=\iint |x-y|^{-s}d\mu(x)d\mu(y),\qquad
 \lambda\ge 2-\delta,\quad 0<s<\delta/\lambda .                \tag{16}
$$
Here $0<\delta<1$. The argument uses the **arithmetic**
spacing in addition to (15).

Write $B(\rho)=\iint_{|x-y|\le\rho}d\mu_M(x)d\mu_M(y)$.
The part with $\rho\ge\rho_0$ of the integral
$s\int_0^\infty B(\rho)\rho^{-1-s}\,d\rho$ is bounded by
(15) with the radii enlarged by $h$, since $s<\delta$.
For $1/M\le\rho\le\rho_0$ use
$$
 B(\rho)\ll_\epsilon
   \min\{M^{-\delta/2}\log(2M),M^{1-\delta+\epsilon}\rho\}.
$$
The first bound is by monotonicity. Before smoothing, distinct
centers have spacing $\gg1/M$ because $f$ is integral and
$f(c_W,d_W)\asymp M$. Their multiplicities are
$O_\epsilon(M^\epsilon)$ by the
[primitive form bound](centers.md#concentration-in-short-windows).
This gives the second bound, which absorbs smoothing.
Use the second estimate up to $M^{-1+\delta/2}$ and the
first one above it. Their integrated contribution is
$$
 \ll_\epsilon M^{-\delta/2+(1-\delta/2)s+\epsilon}\log(2M).
$$
Below $1/M$ the same spacing and multiplicity bounds give
$B(\rho)\ll_\epsilon M^{-\delta+\epsilon}\min(1,\rho/h)$.
Indeed each individual smoothed atom has density at most
$O(M^{-\delta}/h)$, and only a bounded number of distinct
centers can meet the enlarged interval. The contribution is
$O_\epsilon(M^{-\delta+\lambda s+\epsilon})$. Both exponents
before $\epsilon$ are negative, proving (16).
