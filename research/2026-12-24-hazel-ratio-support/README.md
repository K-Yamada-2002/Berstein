# Necessary continuous-ratio support and smaller root dependencies

2026-12-24 JST. Base main `611cf5821572138769254533d960684a150cb8ed`.
Original numerical input: `research/2026-12-20-width/hazel.txt.xz`,
SHA-256 `13b1dd23e7c593384963ad76ffde410f804285e4332b0722a36bfabdf895adb9`.
Old-envelope 13-ban product chart from the preceding
[exploratory checkpoint](https://github.com/K-Yamada-2002/Berstein/blob/b170d90b3ecb736333d06b3f4dec11b8c13a3f15/research/2026-12-23-evening-bundles/hazel.md).
The exact chart, envelope-state map and shape support are frozen here.
They need not be regenerated from the search. The earlier independent
literal transition/root audit was rerun; its byte-identical result is
`audit-90-replay.json`. The independent `shape-audit.py` checks all 131
shape-invariant transitions, 26,707 six-digit paths and 638 shorter
root-entry paths (including the restriction states) using rational
interval arithmetic. Neither acceptance of a row nor an interval
inclusion is asserted by the outer-support tests.

## Necessary all-ratio support

Let $C$ be the future tail set of a state of the product automaton,
enclosed by the old hull $[m,M]$. For each fixed sample shape $r$
inside one supported shape cell, define the normalized coordinate
$$
 C_r(x)=\frac{x-m}{M-m}\frac{1+rM}{1+rx}.
$$
Start every state with tail hull $[0,1]$. If $d$ leads to state
$j$, then $(d+I_j)^{-1}$ encloses all tails with first digit $d$.
Taking minima and maxima of these intervals across all legal outgoing
digits is a sound outer-bound iteration. After 96 such iterations,
take the union of all legal continuations for three more digits per
arm, retaining individual cylinder hulls.

`audit.py` computes these hulls with exact rational reciprocals. The
normalization above is increasing in $x$, and decreasing in $m$
and $M$ for $m\le x\le M$. So substituting endpoint enclosures
in the indicated directions gives exact outer normalized endpoints.
Only after those operations are the bounds rounded outward onto
the $Q=2^{40}$ grid. The right hull is reflected when relative
orientation is negative. The archived `axes.bounds` and prior
`prune-hull.cpp` provide the previously checked whole-hull pruning;
the new all-ratio result is also reproduced directly from the
**unpruned** product candidate and does not depend on it.

For a normalized grid point $z=p/(2D)$ and a fixed pair of normalized
cylinder hulls $[a,b]$, $[c,d]$, membership in the convex hull of the
sum requires
$$
 a+\lambda c\le (1+\lambda)z\le b+\lambda d.
$$
These are two *affine inequalities in the same physical width ratio*
$\lambda\in[\lambda_{\min},1]$.
At each boundary and midpoint of a height atom, solve both inequalities
exactly and take the union of the resulting outward-enclosed intervals
in $Q\lambda$ over all cylinder pairs. If the union fails to cover
a particular row's ratio bin, choose an explicit rational uncovered
ratio within that bin. The atom cannot be a **uniform** band for the
given sample shape pair, irrespective of the subsequent proof search.
The ratio witness is rational with denominator $2Q$; the height
witness is $p/(2D)$ inside the atom.

The independent `ratio-audit.cpp` does not solve affine inequalities
or compute a union. It checks each witness against every cylinder-pair
hull by direct integer cross multiplication, using independently
computed rational-to-dyadic axis endpoints. Thus the finite
noncoverage is not an inference from a failed sufficient cover.

| Input / test | Atoms before | Excluded | Affected rows |
| --- | ---: | ---: | ---: |
| Old-envelope product, one ratio/shape sample (depth 3), after previous hull prune | 420,788,164 | 1,098,496 | 304,990 |
| Same product, continuous ratio test (depth 3) | 420,788,164 | 1,300,372 | 350,336 |
| Unpruned product, continuous ratio test (depth 3) | 427,530,055 | 8,042,263 | 633,964 |
| Known Bud closed table, continuous ratio test (positive control) | 224,217 | 0 | 0 |

The two tests on the hull-pruned input remove 1,334,780 distinct
atoms in union, with 236,284 removals added by the continuous ratio
test. The one-point test and the whole-height-atom test at a single
ratio are not subsuming one another. The all-ratio input-output
witness counts were independently verified in their entirety
(2,583,756,846 cylinder-pair checks on the unpruned input).
The root atom 73299:90 is not removed by these tests.
A non-removed atom is **not** certified as a valid band. The sampled
shape pair need not be an actually realized pair of pasts; the
conclusion concerns the uniform chart, not any gap in $L$ or $M$.

## Proof-aware donor ordering and accurate capture

The integer coverage verifier and its final acceptance requirements
are unchanged. The exploratory search now tries live, locally proved
donors first, then the previously captured frontier, then the entire
remaining candidate. Each pass covers only a piece of the current
residual request; the exact dependencies are recorded. A locally
proved row can be invalidated later and does not establish closure.
The original exhaustive fixed-table verifier replays the final table
if one is emitted.

The optional second variant narrows each connected piece of a donor
intersection separately. For a ratio-conditioned move, each possible
child bin has its own union of projected donor runs. Instead of
capturing every intersecting run, a greedy chain selects enough
intervals to span each required piece in that bin; checked narrowing
records only the needed subruns. Both are discovery-only changes:
the final fixed-table verifier is not changed.

Same fixed input, root request, depth 5, shape-parts 16:

| Positive control | Original search atoms | Proof-first atoms | Separate-piece / conditioned-chain atoms |
| --- | ---: | ---: | ---: |
| Bud root 1593 [2,3] | 165,160 | 94,347 | 90,395 |
| Petal root 1036 [2,33] | 141,160 | 64,975 | 64,169 |

All six resulting fixed masks were accepted by the original verifier,
with zero failures, and retain the full requested root run. The
new order is slower on these tiny controls; its advantage here is
fewer retained dependencies, not a general wall-clock speedup.
No new spectral interval follows from these positive controls.
The new 13-ban candidate is a separate exploratory application.

## Reproduce

From the repository root:
```sh
bash research/2026-12-24-hazel-ratio-support/replay.sh \
  "$(pwd)/research" /fresh/work-directory small
# Full reproducible finite-support enumeration, including every exclusion:
bash research/2026-12-24-hazel-ratio-support/replay.sh \
  "$(pwd)/research" /another/fresh/work-directory full
```

The optional product/root/shape checks are
```sh
bash research/2026-12-24-hazel-ratio-support/audit-root.sh \
  "$(pwd)/research" /fresh/root-audit-directory
```

The full replay regenerates the large witness files, audits every one, and
checks their recorded SHA-256. It requires a C++17 compiler, Python 3,
and xz; it does not use Lean or require any third-party compute. No
large search states or witness files are committed. Existing numerical
registry, figures, and pinned upstream resources are unchanged.
