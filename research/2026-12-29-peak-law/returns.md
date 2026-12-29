# Individual close returns, including divergent target sums

Fix $t$ outside the exceptional sets above in $(4,4.39)$
with $d'(t)>0$. Put $s=d(t)$, $a=B(t)d'(t)>0$ and
$g_j=t-h_j$. The index $j$ may be negative or positive
but is never zero. We call $g_j\le u$ a return within $u$.
All estimates below are for $0\le u,v\le u_*$, where
$u_*>0$ can be chosen small depending on $t$, with
$t-u_*>4$. Constants in estimates may depend on $t$.
Use the one-site law under $\omega_t$,
$$
                 p(u)=\rho_t([t-u,t]).
$$
At these heights there is a fixed $\beta>0$ such that
$$
                      p(u)=a u+O_t(u^{1+\beta}).               \tag{8}
$$
Indeed combine [the power expansion of the dimension](../2026-12-28-ceiling/comparison.md#4-a-pointwise-derivative-outside-a-set-of-dimension-below-one)
and [the ceiling comparison](../2026-12-28-ceiling/README.md)
and use $2s\ge 11/10$. The exceptional set can be enlarged
by a set of dimension strictly below 1. We will do so a
finite number of times below. Equilibrium mass in any
height interval of length $z$ is $O(z^s)$ by
[the one-site estimate](../2026-12-28-ceiling/smoothing.md#1-approximation-by-period-sums).

## 1. One and two specified sites

Use $E_j(u)=\{g_j\le u\}$. We obtain for some $c>0$
$$
             |\pi_t(E_j(u))-p(u)|\ll_t e^{-c|j|}.               \tag{9}
$$
For distinct $i,j$ let $i_0=\min(|i|,|j|)$,
$j_0=\max(|i|,|j|)$, $l=|i-j|$, $z=\max(u,v)$ and let
$D_{ij}$ denote
$\pi_t(E_i(u)\cap E_j(v))-\pi_t(E_i(u))\pi_t(E_j(v))$.
For a fixed sufficiently large $A$ the estimates are
$$
 |D_{ij}|\ll_t
 \begin{cases}
    \min(e^{-c l}, z^{2s})+e^{-c i_0}, & j_0\le A i_0,\\
    e^{-c j_0}, & j_0>A i_0 .
 \end{cases}                                                   \tag{10}
$$
We stress the use of $j_0$ in the second line.

For (9), take $m=\lfloor |j|/2\rfloor$ in the
[window assertion](diagonal.md#3-simultaneous-consequences).
Compute $h_j$ using digits within $\lfloor c_1 m\rfloor$
of $j$ on both sides, with terminal arguments zero,
for fixed sufficiently small $c_1>0$. The error is
$O(2^{-c_1m})$. The probability of a threshold in the
resulting uncertainty interval under the equilibrium
law is exponentially small by its interval bound.
The window comparison applied with either enlarged or
shrunk test proves (9), including $u=0$. At any bounded
index the constant may be enlarged.

When $j_0\le A i_0$ use the two-window comparison with
$m=\lfloor i_0/2\rfloor$ instead. For sufficiently large
$i_0$ both windows are inside the tested region. If they
overlap use their union. The joint probability is within
$O_t(e^{-c i_0})$ of the joint equilibrium probability on
one arm if the sites have the same sign, or the product
of their equilibrium probabilities otherwise. Here each
half-line can be completed with its equilibrium exterior
to evaluate the full heights after the comparison.
On one arm the equilibrium covariance is $O(e^{-c l})$,
using windows of radius $\lfloor l/3\rfloor$,
[absolute regularity](../2026-12-28-periods/mixing.md)
and the same threshold argument. It is also $O_t(z^{2s})$.
Indeed the [two-site estimate](../2026-12-28-ceiling/two.md#1-uniformly-for-every-second-position)
gives this bound on the joint probability for either
separation. Take the period length to infinity for each
fixed separation and width, using convergence of the
marginals and non-atomicity at the thresholds, or
apply the same two-exterior proof directly. The product
is $O_t(z^2)$ by (8). This proves the first line of (10).

For use at widely separated indices we need a direct
bound on thin height intervals under the **fiber** law.
For any interval $I$ of length $r\le1$ the projection to
either arm satisfies
$$
                    \pi_t\{x\in I\}\ll_t r^\alpha,\qquad
       \alpha=(2s-1)(1-1/p_0)>0,                              \tag{11}
$$
where $p_0>1$ is the moment index in
[(8) of the cylinder estimates](../2026-12-29-fiber-mass/local.md).
Indeed the line over $I$ meets boundedly many rectangles
at the comparable dyadic scale. Use the moment bound
for each. We can decrease $\alpha$ to a fixed positive
value since $2s-1\ge1/10$.

Consequently for $j\ne0$ and $H$ in a small enlargement
of $[t-u_*,t]$,
$$
                \pi_t\{|h_j-H|\le r\}\ll_t 4^{|j|}r^\alpha .   \tag{12}
$$
To see this, use $x$ for the arm on the side of the site.
Fix the word up to but excluding that digit. If $P/Q$
is its convergent, with $0/1$ for the empty word, the
[cut identity](../2026-12-28-forms/criterion.md#1-all-denominators)
says
$$
                   h_j=\frac{t}{|(P-Qx)(P-Qx+Qt)|}.
$$
On the indicated band for small $r$ the absolute product
is bounded by 2, and its derivative in absolute value is
at least $Q\sqrt{Q^2 t^2-8}\ge c Q^2$. Thus on at most
four intervals for each word the restriction confines $x$
to length $O_t(r/Q^2)$. Use (11) and sum. The finitely
large $r$ range is absorbed in the constant.

Now suppose $j_0>A i_0$, taking $|j|=j_0$. In
[(7)](diagonal.md#2-digit-statistics-away-from-zero) use
$m=\lfloor j_0/2\rfloor$. For $S$ take a threshold test
on $h_i$ computed in a window of radius $\lfloor c_2 m\rfloor$
and for $T$ do the same for $h_j$. These tests lie
in the indicated ranges for small fixed $c_2>0$, large
$A$, and large $j_0$. Allow every choice of both indices,
both signs, and all real thresholds. At each $m$ the
number of distinct pairs of finite tests is at most
$C m^2 (1+4^{2\lfloor c_2 m\rfloor+1})^2$ since an
ordered list of values on a window determines all
threshold sets. The decompositions (1) for $S,ST$
likewise require at most $4^{4\lfloor c_2 m\rfloor+2}$
summands by specifying all used negative digits. Choose
$c_2$ so small that both bounds are permissible, then $A$
so large that $4^{i_0}2^{-c_2 m\alpha}$ decays exponentially
in $j_0$. By (12) the short-range test $S$ has this
approximation error under $\pi_t$. For the remote test
use (7) at both bounding thresholds, with the equilibrium
interval estimate. This gives
$\pi_t(E_i(u)\cap E_j(v))=\pi_t(E_i(u))p(v)+O_t(e^{-c j_0})$.
Apply (9) at $j$ to finish (10).

## 2. A counting law for arbitrary shrinking widths

Let $u_j\ge0$ for $j\ne0$ be **any fixed sequence**
tending to zero as $|j|\to\infty$. One side may be
set to zero. The following alternatives hold for
$\pi_t$-almost every representation.
$$
 \begin{aligned}
  \sum_{j\ne0}u_j<\infty
   &\quad\Longrightarrow\quad
               \#\{j\ne0:g_j\le u_j\}<\infty,\\
  \sum_{j\ne0}u_j=\infty
   &\quad\Longrightarrow\quad
       \#\{1\le |j|\le n:g_j\le u_j\}
                         \sim a\sum_{1\le|j|\le n}u_j .        \tag{13}
 \end{aligned}
$$
The exceptional set of heights is common to these
statements. The null set of representations may depend
on the sequence. No monotonicity of $u_j$ is needed.

Ignore the finitely many terms above $u_*$. By (8) and
(9) the first implication follows by summing probabilities.
For the second, if $U_n$ is the sum of the widths through
$n$, the mean count is asymptotic to $aU_n$. Its variance
is $O_t(1+U_n)$. Indeed in (10) both separate exponential
errors have a summable double sum with the indicated
ranges. Charge the smaller of the other two bounds to
the index with the larger width $z$. Summing over the
separation gives $O(z^{2s}\log(e/z))=O(z)$ since $2s>1$,
with zero cost if $z=0$. The sum of the individual variances
is bounded by the mean. Apply Chebyshev at the first $n$
with $U_n\ge k^2$ and sum the resulting probabilities over
$k$. The increments of $U_n$ are bounded and both counts
and width sums are monotone. Squeezing between consecutive
such indices proves (13). When a width is zero the event
of a tie with the center is null by (12).
