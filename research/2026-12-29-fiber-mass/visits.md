# Which strings carry the limiting measure?

We prove that outside one set of heights of Hausdorff dimension
less than 1, almost every pair for $m_t$ has **both arms
generic for the equilibrium measure $\omega_t$**. Here
genericity means convergence of frequencies of all finite
digit blocks, reading outwards. The exceptional dimension
bound must be uniform in the block and tolerance. A direct
sum of level estimates with rates depending on the tolerance
would not give this uniformity.

## 1. Counting a prescribed group of terminal strings

In the first bound of [(8)](local.md), mark the final
$m=\lfloor c_0\log(1/r)\rfloor$ digits of $U$, with $c_0>0$
small and fixed once and for all. On each ceiling cell with
upper endpoint $b$ one may choose **any** family $\mathcal D$
of $m$-digit strings, allowing dependence on the cell and
$k$. Let $p_b$ be the probability under $\kappa_b$ that the
first $m$ digits in reverse order belong to $\mathcal D$.
There is a constant $c_1>0$ such that the number of marked
rectangles meeting $F_t$ at level $k$ is at most
$$
                O_t\big(r^{-\Lambda(t)}(p_b+r^{c_1})\big)
                                                               \tag{14}
$$
at all scales, apart from an exceptional set of heights of
dimension at most $1-c_2$, $c_2>0$ independent of the
sequence of families. The same holds on marking $V$ instead.

To prove this, insert the terminal test into the smooth
majorant used in (9). It can be implemented with Lipschitz
cost $O(25^m)$ in $\rho_U$. Indeed in all words of the
scale band the reverse fractions have at least two further
digits after $m$ for small $c_0$. At their first differing
digit the argument after that digit belongs to
$[1/5,5/6]$, so the digit images are separated by a fixed
positive distance. The common prefix decreases this distance
by at most a factor $4\cdot25^m$. Use a cutoff taking values
in $[0,1]$ by distance from the selected fraction set.
Take $c_0\log25<\nu$ for (5). The high-frequency estimates
are unchanged even for an arbitrary selected family.

In [the last step of (5)](sampling.md#3-higher-and-lower-frequencies)
replace one $\sigma_r$ by its marked submeasure. Its interval
estimate has the same main term multiplied by $p_b$ with the
same power error. Indeed read both ends by the
[renewal estimate (4)](../2026-12-29-denominators/inversion.md)
with the longer of the required two digit lengths. Take
$c_0$ below the constant already used there to truncate the
first coordinates. This uses the total variation conclusion
for **joint** tests, with no factor for the size of
$\mathcal D$. The resulting (9) has $C p_b g_b$ as
majorant with a uniform error exponent. Use the same
moving-ceiling comparison and mesh argument as in
[Section 2](local.md#2-moving-the-ceiling), decreasing the
common $\sigma$ there if necessary. The approximant
$p_b L_k(t)$ is bounded by $O_t(p_b)$ and has the same
piecewise Lipschitz upper bound as $L_k$. The exceptional
set argument bounds the positive excess by $r^{c_1}$
with uniform constants in the exponents. This proves (14).

## 2. Frequencies on the terminal strings

Fix a word $V_0$ and $\epsilon>0$. For a word $U$ let
$\Phi(U)$ count occurrences of $V_0$ entirely in $U$,
with overlaps. Take the terminal family for which
$$
           |\Phi(U)/m-\omega_b([V_0])|>\epsilon,\qquad |U|=m .
$$
There are constants $C,c_\epsilon>0$, allowed to depend on
$V_0,\epsilon$, for which $p_b\le C e^{-c_\epsilon m}$
uniformly in $b$.

In fact the cylinder upper bound and reversal give a
majorant $C\ell_U^s$ for the reverse word under $\kappa_b$,
and membership in $\mathcal V_m(b)$ is necessary. For real
$u$ sufficiently close to zero,
$$
       \sum_{U\in\mathcal V_m(b)}\ell_U^s e^{u\Phi(U)}
                         \le C e^{m P_b(s,u)}.
$$
Use [(14)–(15) of the open pressure proof](../2026-12-28-periods/open.md#1-location-of-the-pole)
for multiples of a sufficiently large fixed block length.
For the remaining bounded number of letters use
submultiplicativity, the uniform length sums and bounded
crossing cost. The analytic continuation and
[equilibrium identity](../2026-12-28-periods/limits.md#1-the-equilibrium-state)
give $P_b(s,u)=u\omega_b([V_0])+O(u^2)$ with uniform constants
for this word. Applying the exponential bound with one
positive and one negative $u$ of sufficiently small absolute
value proves the claim.

By (14) the number of these rectangles is
$O_t(r^{-\Lambda(t)+c_\epsilon'})$ with some
$c_\epsilon'>0$. Now [(8)](local.md) and Hölder's inequality
give total $m_t$ mass $O_t(r^{c_\epsilon'(1-1/p)})$,
summable over $k$. Therefore for almost every pair for
$m_t$ neither terminal block is exceptional from some
scale on. Since $\omega_b([V_0])\to\omega_t([V_0])$
by [marginal continuity](../2026-12-28-periods/limits.md#2-dependence-on-the-dimension-parameter),
taking all rational $\epsilon>0$ and all $V_0$ proves
convergence on the terminal blocks to the desired frequencies.
Countably many such arguments retain a dimension bound
strictly below 1 for the exceptional **heights** by the
uniformity in (14).

## 3. From final blocks to the whole arm

For an infinite digit sequence the stop lengths $n_k$ at
$r=2^{-k}$ tend to infinity, grow proportionally to $k$,
and have bounded jumps by the continuant bounds. The final
block length $m_k$ used above is between fixed positive
multiples of $n_k$ and is less than $n_k/2$ for large $k$.
For any large integer $n$ choose the largest $n_k\le n$.
The difference is bounded. Remove that difference and
the terminal block, then repeat on the shorter prefix.
Each step shortens the prefix by a fixed fraction. Until
a fixed initial segment remains, this uses $O(\log n)$
steps, losing $O(\log n)$ letters in total and
$O_{V_0}(\log n)$ crossing occurrences. At any prescribed
tolerance the terminal estimates hold from some fixed
scale on. Sum them, divide by $n$, then send the tolerance
to zero. This proves outward genericity on both arms.

By uniform approximation of local heights by finite windows
on the compact digit shift, the positive and negative
empirical distributions of the heights both converge weakly
to $\rho_t=(h_0)_*\omega_t$. For the negative direction use
the symmetry of the height in its two arms. The law has a
density by [the ceiling theorem](../2026-12-28-ceiling/README.md),
so for every $w>0$ the limiting frequencies of heights in
$(t-w,t]$ exist. At the heights of differentiability considered
here that theorem gives
$$
             \rho_t((t-w,t])=B(t)d'(t)\,w+o(w)
                                  \qquad(w\downarrow0).        \tag{15}
$$
When $d'(t)>0$, both one-sided limsups therefore equal $t$.
In particular the full measure constructed by (4) gives
zero mass to the uniformly strict fiber $F_t^*$.
This last conclusion does not bound its dimension away
from that of the full fiber.
