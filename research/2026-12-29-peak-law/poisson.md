# A Poisson limit for peaks on both sides of the maximum

Use $t,s,a,g_j$ as in [the return estimates](returns.md).
We give a quantitative form useful also when the observation
windows vary. Take a fixed $0<\zeta<\min(1/100,\beta/4)$ with
$\beta$ as in (8). Choose a fixed number $d_0$ of disjoint
rectangles $I_b\times J_b$ of indices and gaps, with
$I_b$ intervals of integers in $[-n,n]\setminus\{0\}$,
optionally restricted to either parity, and
$$
                  J_b\subset [0,n^{-1+\zeta}]
$$
intervals in the gap variable. Splitting at zero is allowed.
Use any conventions giving disjoint sets at the endpoints.
Write $Z_b=\#\{j\in I_b:g_j\in J_b\}$.

Outside a set of heights in $(4,4.39)$ of dimension
strictly less than 1, at heights of positive mass, **uniformly**
over these choices,
$$
 \left\|\mathcal L_{\pi_t}\big((Z_b)_{1\le b\le d_0}\big)
           -\bigotimes_{b=1}^{d_0}\operatorname{Pois}
                        (a\,\# I_b\, |J_b|)\right\|_{\rm TV}
                     \ll_{t,d_0} n^{-\xi}                       \tag{14}
$$
with a common $\xi>0$. The exceptional set can be taken
common to all fixed $d_0$. Here $|J_b|$ denotes length,
and $\operatorname{Pois}(0)$ is unit mass at zero.

## 1. Removing the center and transferring the count vector

Put $m=\lceil\sqrt{2n}\rceil$ and first omit all indices
of absolute value below $2m$. The cost in probability for
$\pi_t$ is a negative power of $n$. Indeed for
$1\le |j|\le c_1\log n$ use
[(12)](returns.md#1-one-and-two-specified-sites) at $H=t$
with radius $n^{-1+\zeta}$. Take $c_1>0$ sufficiently small
compared with $\alpha$ in that bound. Beyond this use
(8) and (9) and sum the exponential error. The total of
the omitted Poisson means is $O_t(mn^{-1+\zeta})$.

On the retained sites truncate each height to a
window of radius $l=\lceil 12\log_2 n\rceil$ with terminal
arguments zero. If the classification changes then a
truncated height is within $C2^{-l}$ of an endpoint.
The [window estimate](diagonal.md#3-simultaneous-consequences)
and the one-site interval bound for $\omega_t$ show that
the total error probability is
$$
                 O_{t,d_0}(n2^{-ls}+n e^{-c m}).
$$
The same bound without the exponential term applies to
the equilibrium law.

Apply [(7)](diagonal.md#2-digit-statistics-away-from-zero)
with $S=1$ and $T$ the test for any **one specified vector**
of counts computed by truncated heights. We justify
uniformity for all these comparisons. Restricting locations to either parity changes no
window, and makes only two further choices per interval.
The observation windows lie in the two permitted segments for large $n$.
At most $4^{2l+1}$ distinct values are possible for a
truncated height, and a test by an interval specifies a
consecutive portion of that list. This makes the number
of tests polynomial in $n$ for each fixed $d_0$, even
including every choice of locations, real thresholds
and count vectors. They can all be listed using
height intervals with arbitrary real endpoints, before
the choice of $t$. Each $m$ accommodates only $O(m^2)$
sizes $n$.

At a cut after $p$ digits of the negative arm, record
the $d_0$ partial counts from windows entirely in the
read prefix, and the last at most $2l$ digits of that
prefix. Every crossing window is then computable given
the remaining digits. Thus (1) holds with at most
$(2n+1)^{d_0}4^{2l+1}$ summands. The polynomial bounds
fit the common exponential allowance in (7), discarding
finitely many small sizes. Take a countable union in
$d_0$ using the same dimension bound. Summation over
the polynomially many vectors still costs $O_{t,d_0}(e^{-c'm})$.
This is a comparison in total variation with the law
from two independent equilibrium samples, evaluated on
the negative and positive arms respectively, with all
heights truncated. It makes no assertion of independence
of the two full infinite arms under $\pi_t$.

## 2. Equilibrium estimates

It remains to prove the estimate for the independent
samples. Use the truncated heights for separation, and
the full heights whenever using the one- and two-site
estimates, paying the total truncation error above.
On each side split the indices into blocks of length
$L_0=\lfloor n^{1/25}\rfloor$, allowing one shorter
final block. Separate them by omitted runs of length
$2l+\lceil C\log n\rceil$. Each omitted site has total
probability $O_t(n^{-1+\zeta})$ of contributing, by
(8). The cost for all these runs, including the omitted
parts of the desired Poisson means, is
$O_{t,d_0}(n^\zeta\log(n)/L_0)$.

The truncated observations are functions of blocks
separated by at least $C\log n$ digits, so their joint
law differs from that for independent blocks by
$O(n^{-2})$ in total variation for $C$ sufficiently large.
Use [the mixing estimate](../2026-12-28-periods/mixing.md)
successively between each block and all later blocks.
Inside the independent blocks we can now use the full
heights of independent equilibrium samples.

The sum over blocks of the expected number of ordered
pairs of **distinct** detected sites in the same block
is at most
$$
                 C n L_0 (n^{-1+\zeta})^{2s}
$$
by the [uniform two-site estimate](../2026-12-28-ceiling/two.md#1-uniformly-for-every-second-position).
Here $2s\ge11/10>1+1/25$. No site is counted twice by
disjointness of the rectangles. In each block let $\mu_b$
be the expected count of category $b$ and $\mu=\sum_b\mu_b$.
The law of the vector differs from the law with probabilities
$\mu_b$ for the respective unit vectors and $1-\mu$ for
zero by at most a constant times the expected ordered
pair count. Indeed if the total is $k\ge2$, its contribution
to all the first moments is bounded by $k(k-1)$.
For large $n$ we have $\mu\ll_t L_0n^{-1+\zeta}<1$.
That last law differs from independent Poisson laws of
means $\mu_b$ by $O(\mu^2)$, by comparing zero, singleton
and multiple events. The sum of these losses is
$O_t(L_0 n^{-1+2\zeta})$.

Finally Poisson means add under independent summation,
and changing means costs at most twice the sum of the
absolute changes in total variation by coupling the
additional Poisson variables. By (8) the total error
in replacing the site probabilities by $a |J_b|$ is
$O_{t,d_0}(n(n^{-1+\zeta})^{1+\beta})$.
Combining the estimates proves (14) with a positive
power independent of $d_0$.

## 3. Consequences

In particular the processes of rescaled points
$$
          \sum_{j\ge1}\delta_{(j/n,\,a n g_j)},\qquad
          \sum_{j\ge1}\delta_{(j/n,\,a n g_{-j})}
$$
converge jointly in law to independent Poisson point
processes of Lebesgue intensity on $[0,\infty)^2$.
Indeed on any fixed bounded time interval apply (14)
with a constant multiple of $n$ as the index bound.
Rectangle count means tend to their areas. For continuous
nonnegative compactly supported tests approximate by
step functions on a finite rectangular partition.
The counts on the containing rectangle are tight by
(14). On bounded counts the integral approximation is
uniform, proving convergence of the joint Laplace
functionals.

For the one-sided closest return
$R_n^+=\min_{1\le j\le n}g_j$ and its negative counterpart
$R_n^-$ this gives for $x,y\ge0$
$$
      \lim_{n\to\infty}
        \pi_t\{a n R_n^+>x,\ a n R_n^->y\}=e^{-x-y}.           \tag{15}
$$
For both sides together use $2a n\min(R_n^+,R_n^-)$
to obtain the unit exponential limit.
