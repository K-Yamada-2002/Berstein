# Passing to all widths simultaneously

Use [the notation and estimates (5)–(6)](pressure.md).
Partition $[0,1]$ into dyadic cells $I$ of length $\epsilon_n$
and, for $n>n_0$, form a nonnegative step function $E_n$.
On $I$ use the sum over the two signs of the supremum of
$$
         |B^\pm_{n,M}(z,u)-B^\pm_{n-1,M}(z,u)|
$$
over $y\in I$, $|z-y|\le5\epsilon_n$,
$|u-\pi(y)|\le5\epsilon_n$, $|u-q|\le3r$, $M\ge16n$.
Here the two signs refer to the prefix families. Use half-open
cells and include the last endpoint.

For some $0<\gamma<1$ independent of $r$ we have
$$
                 \|E_n\|_1\ll2^{-\gamma n},
     \qquad       \|E_n\|_\infty\ll2^n.                        \tag{7}
$$
For the first assertion use (9) and its rescaled extension in the
[moving-cap proof](../2026-12-28-absolutely/diagonal.md#extension-to-rescaled-intervals-and-safe-tails)
with $A=4$, $K=5$. Apply it separately to each prefix pair. The
kernel $\phi^\pm-(\phi^\pm)_{1/2}$ is smooth with zero integral.
$G_{UV}$ is a sum of two functions with uniform first and second
derivative bounds as required there, including the absolute
first derivative lower bound. Also $\pi$ has Lipschitz constant
$r<1$. Summing the estimates costs only the bounded factor
$r^\delta\#\mathcal F_r^\pm$. The second assertion uses the
total mass bounds directly. Thus for $p=1+\gamma/2$,
$$
 \|E_n\|_p^p\ll 2^{-\gamma n/2},\qquad
 \left\|\sum_{n>n_0}E_n\right\|_p\ll 2^{-\gamma n_0/(2p)} .
                                                               \tag{8}
$$

Declare a cell at level $n$ bad if $E_n>c_2/(n-n_0)^2$
there. Choose $c_2>0$ so the threshold sum is less than half
the lower bound in (5). There are at most
$C(n-n_0)^2 2^{(1-\gamma)n}$ bad cells at level $n$ by (7).
Taking $\tau=1-\gamma/2$ shows that their union over all levels
has $\tau$-content $O(2^{-\gamma n_0/2})$.

Now fix any $N\ge n_0$ and either interval from (6). At all
levels from $n_0$ to $N$ keep the same center $z$, the same cap
$a$ or $b$, and the same length $16N$. These arguments are
eligible throughout the telescoping sum since
$|z-y|=2\epsilon_N$ and both caps are within $4r\epsilon_N$
of $\pi(y)$. At a point outside the bad cells we obtain
$$
          B^+_{N,16N}(z,a)\gg1,\qquad B^-_{N,16N}(z,b)\ll1
$$
from (5). At every point the upper expression is at most
$C_3+\sum_{n>n_0}E_n$. Equation (6) gives the desired bounds
at the widths $4r\epsilon_N$. For intermediate widths use
monotonicity with a loss of at most a factor 2. For
$4r\epsilon_{n_0}\le |h|\le r$ the
[short-window theorem](../../theory/verified/short-window-410.md)
applies uniformly since $\alpha<\kappa$ and
$r\le\max(|x-q|,|x+h-q|)\le3r$. Thus for fixed constants
$c,C>0$ outside the bad cells $V_r\ge c$ and $W_r\le C$,
while everywhere $(W_r-C)_+\ll\sum_{n>n_0}E_n$.
This proves [the estimates (1)](README.md) by (8), for instance
with $\eta=\alpha\gamma/(2p)$. The functions in the statement
are measurable by continuity of $d$ and rational approximation
in the definition of the extrema.

## Consequences

**Periodic witnesses.** At each good $y$ the positive inner
sum in (6) produces periodic maxima strictly on either side
of $x$, tending to $x$. In particular $x$ belongs to both
spectra for the ternary alphabet, by closedness. For instance
a limit of these periodic values is in $L$ by its closedness
and in $M$ by compactness, and near $q$ a Lagrange witness
is eventually ternary, since recurrent digits at least 4
would force limsup at least $4+2/5$. Removing a finite initial
part preserves the limsup. Also $x$ is in $S=\operatorname{supp}\nu$,
where $\nu$ denotes the Stieltjes measure of $d$.

**Sequences of scales.** For any prescribed positive sequence
$r_j\downarrow0$ with $\sum_j r_j^\eta<\infty$, for all
$y\in[0,1]$ outside a set of Hausdorff dimension at most $\tau$,
both signs of $\sigma$ satisfy the comparisons for every
sufficiently large $j$ and all $0<|h|\le r_j$. Indeed use
the tail of the summable bad covers. Their diameters tend to
zero. This permits countably many prescribed sequences, with
the starting index depending on the sequence and direction.
There is no assertion for every real scale at one fixed direction.

**A full neighborhood.** On $-1\le t\le1$, $x=q+rt$,
outside a set of $\tau$-content $O(r^\eta)$,
$$
       |d(x+h)-d(x)|\asymp
                 |h|\max(|x-q|,|h|)^{P-1}
                 \qquad(0<|h|\le r_*),                       \tag{9}
$$
with $r_*>0$ fixed small. Use (1) with annuli of inner radii
$r_j=r2^{-j}$ for $j\ge1$, scaling each bad cover by $2^{-j}$
in the $t$ coordinate. Their costs sum to $O(r^\eta)$.
For larger $|h|\ge r_j$ on an annulus, or at $t=0$, use the
short-window theorem directly. The maximum distance to $q$
of the two endpoints is comparable to $|h|$ in this case.
The same holds for increments over any interval containing
a good $x$, with $|h|$ replaced by its length up to $r_*$,
by adding the two parts and using the longer one for the lower bound.

**Derivatives.** Define $g_r(t)=r^{1-P}d'(q+rt)$ a.e.
With $c',C'$ suitably fixed and
$I(t)=[c'|t|^{P-1},C'|t|^{P-1}]$ we obtain
$$
  \|\operatorname{dist}(g_r(t), I(t))\|_{L^p[-1,1]}
                 \ll r^{\eta/p}.
$$
On the annulus $r_j$ use differentiability a.e., the upper
$L^p$ estimate and Lebesgue measure $O(r_j^\eta)$ for the
normalized exception to the lower bound. Scaling the result
back multiplies its $p$th power by $2^{-j(1+p(P-1))}$. Sum.
In particular the normalized derivatives are uniformly
$L^p$ bounded. Absolute continuity here follows from the
[variation proof](../2026-12-28-absolutely/README.md).
Every weak $L^p$ limit belongs a.e. to this order interval,
which is norm closed and convex. No uniqueness or strong
convergence to a single profile follows from this estimate.

**Inverse moments on the spectrum.** Using also the inverse
moment bound of the same variation proof gives a quantitative
version on the annulus. For some $b>0,\xi>0$,
$$
 \int_{\{y:\pi(y)\in M\}}
           (V_r(y)^{-b}-c^{-b})_+\,dy\ll r^\xi .
$$
In fact if $V$ is the unnormalized lower quotient up to a
fixed width and $\int_{J\cap M}V^{-b_0}<\infty$ for a compact
neighborhood $J$ and $b_0>0$, then $V_r\ge r^{1-P}V(\pi(y))$.
The integral of $V_r^{-b_0}$ over the indicated set is
$O(r^{-1})$. Restrict to the bad cells and apply Hölder to get
$O(r^{\eta(1-b/b_0)-b/b_0})$. Take $0<b<b_0\eta/(1+\eta)$.
This last consequence alone uses the earlier inverse moment result.
