# Lower slopes on M: inverse moments and pointwise positivity

Independent reconstruction, 2026-12-29, of the analytic lower-slope portion of [owner PR #152 at 7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50](https://github.com/K-Yamada-2002/Berstein/tree/7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50/research/2026-12-28-absolutely). This is a scoped theory result following the separate [independent periodic normalization](../2026-12-29-periodic-normalization/) and [fixed-ceiling and tangent law](../2026-12-29-ceiling-tangent/). It establishes no new interval and has no Lean verification.

For every compact interval $J\subset(4.082,4.52173)$ (in particular $[4.1,4.52]$), choose fixed $0<r_0\le1$ with $J+[-r_0,r_0]\subset(4,5)$. Write $d$ for arm dimension and define
$$
 U(x)=\sup_{0<|r|\le r_0}\frac{d(x+r)-d(x)}{r},\qquad
 V(x)=\inf_{0<|r|\le r_0}\frac{d(x+r)-d(x)}{r}.
$$
These are nonnegative quotients for the continuous nondecreasing $d$. There are $p>1$, $q>0$ and $\sigma<1$ such that
$$
 \int_J U^p\,dx<\infty,\qquad
 \boxed{\int_{J\cap M} V^{-q}\,dx<\infty},\qquad
 \dim_H\{x\in J\cap M:V(x)=0\text{ or }U(x)=\infty\}<1 .
$$
Using the previously proved global smoothing of the density, we additionally obtain $d'$ at every point outside a set of Hausdorff dimension less than one, and hence $d'(x)>0$ at every $x\in M\cap J$ outside a set of dimension less than one. Its inverse moment on $M\cap J$ is finite for the same $q$. The derivative is **not** claimed positive outside $M$ or everywhere in $M$ (e.g. $d'(4.1)=0$).

## Proof map

1. [Moving maximal estimate](maximal.md): extend finite smoothing to independent safe-end word families, obtain simultaneous positive errors uniform over moving cap and arbitrary remaining suffix length, and control a sum of dyadic-cell suprema with permitted evaluation displacement. This cannot be replaced by a fixed-cap convolution bound.
2. [Frequent robust markers](markers.md): finite cut comparisons and uniform prefix counts ($.16$ for a cut-free arm, $.72$ unrestricted). A successful pair of cuts produces a finite word with one strictly highest center under arbitrary four-digit continuations, not merely a maximum at one completion. Three nested grids give many flagged ancestors for points of $M$, except for a cover of size $O(2^{.97 n})$ at each selected depth.
3. [Pressure lower and rejection duration](lower.md): use safe word continuations at moving ceiling, readable marker generating series, a uniform coarse signal, and all fine-scale cell-supremum estimates. A fixed positive proportion of each flagged cell survives a rejection rule with $\sum (|Q|/|P|)^{s_*}\le\theta_*<1$. Accounting for the **duration** of failed trials yields lower slopes at all radii and the inverse moment on $M$, not merely a large-measure set at isolated scales.
4. [Consequences](consequences.md): pointwise derivative outside a Hausdorff-small set by global smoothing, $U$ moment by maximal averaging, direct $S\subset L$ support inclusion using the safe-word supply, mutually absolutely continuous restrictions of length and variation on $S,L,M$, bi-Lipschitz pieces and the exact connection to Berstein.

The complete conjecture on $J=[4.1,4.52]$ is equivalent to ordinary Lebesgue-a.e. positivity of $d'$ on the **entire interval**, or to the finiteness there of $\int_J (d')^{-q}$ for some $q>0$, or to the corresponding statements using $V$. The forward direction uses the M-restricted theorem above; the reverse uses $S\subset L$ and the fact that a real open gap is a plateau of $d$. Our proof does **not** establish any of these ambient-interval conditions. M-restricted inverse moments and exceptional-set dimensions cannot exclude even one gap disjoint from $M$.

## Reproduction

All four finite source checks from the pinned draft were freshly replayed and compared byte-for-byte, exit status zero. From the pinned checkout root (Python 3, assertions enabled):
- run research/2026-12-28-slices/guards.py with -BS and compare its JSON;
- run research/2026-12-28-components/four.py with -BS and compare its JSON;
- run theory/verified/2026-12-27-pressure-support/check_independent.py with -BS and compare its JSON;
- run theory/verified/check-binary-pressure.py with -BS and compare its JSON.

Receipts and measured elapsed/CPU times are replayed-*.json and replayed-*.log. In addition run python3 -BS check_guards_independent.py here and compare independent-guards.json. The independent script uses integer matrix products instead of the original recursive hull evaluator, a sharper invariant ternary hull, all 32 ternary and 149 quaternary non-forced prefixes, explicit slack under arbitrary four-digit exterior perturbation after the ternary pads, exact fan ceilings, and an independently chosen 256-bin 80-step pressure upper bound $488420701409/10^{12}<1$ (source used 128 bins). The strict exponent and margin bounds are derived in [markers.md](markers.md). Neither these checks nor the earlier finite smoothing tests alone establish the analytic conclusion.

No new numerical lower bound on the unknown conjectural interval's endpoints is claimed. No cost or changes to the owner's source branch were made during this review.
