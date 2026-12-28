# Identification and quantitative convergence

Use the comparison [(7)](renewal.md) and the uniform
smoothing [(10)](smooth.md). We first prove the result on
a fixed scaled interval.

## 1. The limit before taking derivatives

For every Lipschitz test supported in $(-3,3)$, $M_r(f)$
has a limit. Indeed (7) on successive halvings gives a
summable geometric series of differences. Comparison at
ratios between $1/2$ and 2 gives the same limit along
arbitrary real scales. By uniform local mass bounds the
limiting functional extends to a positive measure $M_0$
on $(-3,3)$ and
$$
              |M_r(f)-M_0(f)|\ll r^c\|f\|_{\rm Lip}.            \tag{13}
$$
The limit is even by (7). For any fixed $0<\lambda<1$ the
exact identity
$M_{\lambda r}(f)=\lambda^{-P} M_r(f(\cdot/\lambda))$
shows $M_0(\lambda E)=\lambda^P M_0(E)$ on this interval.
There is no atom at zero. The masses of $(0,t]$ must be a
fixed multiple of $t^P$, so
$$
                        d M_0(u)=C|u|^{P-1}\,du .
$$
The constant is positive. For instance take a nonnegative
compactly supported Lipschitz test equal to 1 on $[0,1]$
and use the [lower increment bound](../../theory/verified/sharp-pressure-410.md)
from $q$ to $q+r$.

## 2. Convergence of densities

Let $G_r(u)=r^{1-P}d'(q+ru)$ be the density of $M_r$
on $[-2,2]$ by absolute continuity, and $G_0(u)=C|u|^{P-1}$.
Let $\phi$ be smooth, nonnegative of integral one supported
in $[-1,1]$. Apply (10) to $\psi=\phi-\phi_{1/2}$.
The dyadic differences $\psi_R*M_r$ on $[-2,2]$ also
have sup norm $O(R)$ by (3), so interpolating and summing
from $R$ onwards gives for some $p>1,\gamma'>0$
$$
      \|G_r-\phi_R*M_r\|_{L^p[-2,2]}\ll R^{-\gamma'}
$$
uniformly in $r$, by identification of the weak limit of the
smoothings. On $[-3/2,3/2]$ and $R\ge2$, (13) costs at most
$C_1 r^c R^2$ in sup norm for the smoothed difference. Since
$P>1$, smoothing $G_0$ costs at most $O(R^{-\alpha})$
in that norm for $\alpha=\min(1,P-1)$. Take $R$ dyadic
comparable to $r^{-c/4}$ and reduce the power exponent. This
proves (1) on $[-3/2,3/2]$. For every other fixed $T>0$
use $G_r(Tu)=T^{P-1}G_{Tr}(u)$ and the same relation for
$G_0$. Integration proves [(2)](README.md).

In particular for every $-T\le v<u\le T$,
$$
 d(q+ru)-d(q+rv)
   = r^P\!\int_v^u C|t|^{P-1}\,dt
                +O_T(r^{P+\xi}|u-v|^{1-1/p}).
$$
For windows away from zero in scaled coordinates this gives
a relative asymptotic whenever $r^{p\xi}=o(|u-v|)$.
It gives no positivity test for every arbitrarily short
window.

## 3. All increments at most base points

There exist $0<\tau<1$, $\kappa>0$ such that for all small
$r$ there is $E_r\subset[-1,1]$ with
$\mathcal H^\tau_\infty(E_r)\ll r^\kappa$ and, at every
$u\in[-1,1]\setminus E_r$, $d'(q+ru)$ exists and
$$
 \begin{aligned}
  |r^{1-P}d'(q+ru)-G_0(u)|&\ll r^\kappa,\\
  \sup_{\substack{v\in[-1,1]\\v\ne u}}
   \left|\frac{d(q+rv)-d(q+ru)}{r^P(v-u)}
              -\frac{\int_u^v G_0(t)\,dt}{v-u}\right|
                     &\ll r^\kappa .                          \tag{14}
 \end{aligned}
$$
At $|u|\ge1/2$ this is a relative error bound too, since
the averages of $G_0$ in (14) have positive lower bound
there. The content uses covers by intervals with cost
the sum of their lengths to the power $\tau$.

Put $g_n=\phi_{2^n}*M_r$, $e_n=g_n-g_{n-1}$ and
$0<\gamma<1$ small enough for (10) on the kernel difference
and its spatial derivative. Then
$$
            \|e_n\|_1+2^{-n}\|e_n'\|_1\ll 2^{-\gamma n}
$$
on $[-2,2]$. Hence at most $O(2^{(1-2\gamma/3)n})$ dyadic
cells of length $2^{-n}$ there can have supremum of $|e_n|$
above $2^{-\gamma n/3}$, using integration of the derivative
on each cell. Take $\epsilon=\gamma/4$ and
$n_0=\lfloor(\xi/2)\log_2(1/r)\rfloor$ with $\xi$ the exponent
in (1). For every $n>n_0$ discard these cells enlarged by
distance $4\cdot 2^{-(1-\epsilon)n}$. Choosing $\tau<1$
with $(1-\epsilon)\tau>1-2\gamma/3$ gives an exceptional
cover of the indicated cost for some $\kappa>0$.

Globally on $[-5/4,5/4]$,
$$
          \|g_{n_0}-G_0\|_\infty
             \ll 2^{n_0}r^\xi+2^{-\alpha n_0}
$$
by (1) and the Hölder bound, for small enough $r$. On each
surviving point $u$, $g_n(u)$ has a limit within $O(r^\kappa)$
of $G_0(u)$ by the summable thresholds, reducing $\kappa$.
This limit is the scaled derivative there. For fixed $r$
and $2^{-k-1}<|h|\le 2^{-k}$ with $k\to\infty$, start at
$m=\lfloor k/4\rfloor>n_0$. On $|z-u|\le 2^{1-k}$ the
initial smoothing changes by $O(2^{2m-k})$ from its value
at $u$. All differences from $m$ up to
$n_*=\lfloor(1+\epsilon/2)k\rfloor$ are bounded by the
thresholds on that interval, since $(1-\epsilon)n_*\le k$.
Thus $g_{n_*}$ converges uniformly there to the limit at
$u$. Integrate $g_{n_*}$ on the interval from $u$ to
$u+h$ shrunk and expanded by $2^{-n_*}$ at each end,
respectively. By positivity these integrals bound the
$M_r$ mass between them, and $2^{-n_*}=o(|h|)$.
This proves differentiability.

For the uniform estimate on increments, widths
$|v-u|\ge2^{-n_0}$ use (1) and division by $|v-u|$.
For smaller widths take $k\ge n_0$ with
$2^{-k-1}<|v-u|\le2^{-k}$ and the same $n_*$ as above.
On the required enlarged interval $g_{n_*}(z)$ differs
from $G_0(z)$ by $O(r^\kappa)$, starting now at the global
$n_0$ bound and summing the thresholds. Apply the same
integral bounds. Their edge error after division by the
width is $O(2^{-\epsilon k/2})$ by boundedness of $G_0$.
This proves (14) after a final reduction of $\kappa$.

For any prescribed sequence $r_j\downarrow0$ with
$\sum_j r_j^\kappa<\infty$, the estimates (14) hold
eventually in $j$ at every direction $u$ outside a set of
Hausdorff dimension at most $\tau$, by summing the tail
of the covers. They do not apply at every direction for
every possible choice of the sequence.
