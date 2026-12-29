# The arm dimension at 4.1

Let $X_t$ consist of all bilateral continued-fraction words
with every Perron height at most $t$, and let $d(t)$ be the
Hausdorff dimension of the one-sided fractional tails. Around
both $q=4.1$ and $4.3$ this is the same on the full alphabet
and on $1,2,3$. A 5 or larger is excluded immediately and
then a 4 would have height at least $4+2/5$.

Use [the audited inner and outer lists](../2026-12-25-fiber-410/README.md#1-exact-outer-and-inner-guards)
at $41/10$. Every bilateral sequence avoiding the 415 inner
bans has all heights below $4.09999$. Every sequence in
$X_{4.1}$ avoids the 1,159 necessary bans. Each list has its
previous SHA-256. We find
$$
                 0.65089408 < d(41/10) < 0.65089529.
$$

For each list start with the automaton of proper prefixes,
tracking the longest suffix which is a state. Reject a word
whenever a ban is completed. Iteratively delete vertices with
no predecessor or no successor. This preserves exactly the
words along bilateral paths. [The calculation](pressure.py)
uses the [earlier implementation](../2026-12-28-rational-variation/polynomial.py)
and then identifies vertices with the same possible futures
by refining a partition according to the three labelled
successors, with missing edges separately recorded. On
stabilization every path from an identified vertex lifts
from **each** of its representatives. The finite path
languages have not changed. Since the graph size is fixed
and outgoing digits deterministic, weighting all paths
instead of all words changes the sums by a bounded factor.

Apply [the positive polynomial test and second residual bound](../2026-12-28-rational-variation/bounds.md)
with the graph thus obtained. In that proof reversal of
continuants handles the order of composition, and the strict
inequalities are checked on the entire invariant interval.
The second residual calculation uses the same integer trial
polynomials, with independently enclosed Taylor coefficients
and tails. The [exact outputs](pressure.json) give positive
margins for all tests.

| Guard | Trimmed states | Refinement steps | Final states | Edges | Degree | Trial iterations | Inequality |
|:--|--:|--:|--:|--:|--:|--:|:--|
| Inner | 2,302 | 20 | 1,163 | 2,681 | 18 | 170 | $d(4.1)>0.65089408$ |
| Necessary | 10,582 | 27 | 6,503 | 14,904 | 18 | 170 | $d(4.1)<0.65089529$ |

Together with [the sharp increment formula](../../theory/verified/sharp-pressure-410.md)
and [the marked exponents](../2026-12-29-tangencies/pasts.md),
this gives
$$
 \begin{aligned}
   d(q+r)-d(q)&\asymp d(q)-d(q-r)\asymp r^{P_q},\\
   1.0572943152062 &<P_{41/10}<1.05729673520621,\qquad
                P_q=2d(q)-\dim_H\Gamma_q .
 \end{aligned}
$$
Here $\Gamma_q$ is the set of pairs of outward tails at an
actual maximum of height $q$. For $43/10$ we use
[the earlier bounds](../2026-12-28-rational-variation/README.md)
$0.68258142<d(q)<0.68258398$ and
$1.048303399118741<P_q<1.048308519118742$.

For clarity, here is the numerical substitution for
[the growing-cost estimate](variable.md). With upper bounds
for both dimensions set
$$
    e=\max(2s,2\delta+7s/6),\qquad f=2+7s/6.
$$
Both quantities are increasing in the two inputs in the weak
sense. The entries in the last two columns are strict lower
bounds using these upper endpoints and the indicated $\eta$.

| $q$ | $\eta$ | $1-\delta-e\eta$ | $2-2\delta-f\eta$ |
|:--|--:|--:|--:|
| $41/10$ | 0.54759 | 0.04265 | 0.00000459 |
| $43/10$ | 0.47769 | 0.00001192 | 0.03049 |

An upper and lower power law for increments across one
specified point leaves open whether the function has constant
subintervals nearby.
