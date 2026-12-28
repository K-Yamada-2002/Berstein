# Signed height control for rewritable return regions (conditional)

Independent analytical review of the abstract lemma in owner PR #152,
source e90834243b23bb35816649fbc1a32cbbe8d0729c,
[original proposal](https://github.com/K-Yamada-2002/Berstein/blob/e90834243b23bb35816649fbc1a32cbbe8d0729c/research/2026-12-28-lenses/README.md).
The physical entry examples depend on a different table and are not
adopted here. No interval is certified.

Use the graph, finite paths, shapes, coefficient, suffix memory,
continuous local data and legal rewrite moves from
[the earlier reviewed return theorem](../2026-12-26-projective-returns/return-with-rewrites.md).
The graph is finite and strongly connected, with an odd closed walk,
edge labels in {1,2,3}, and each vertex has a nontrivial tail set.
For a pair of finite paths, the two hulls are $[A,A+w]$ and $[B,B+v]$,
and $z=(t-A-B)/(w+v)$ is the normalized target. A local step may
delete at most $m$ edges per physical arm and append bounded words,
holding the original shapes, coefficient and target fixed.

Suppose a local region has the same four-dimensional open-box
initialization condition as the earlier theorem, with fixed finite
past suffixes, parities and auxiliary label, at realizable terminal
shapes. Replace the strictly positive lower height bound there by

$$ |z|\le C,\qquad C^{-1}\le v/w\le C. $$

For all represented physical data with both path lengths at least
$m$, require a legal returning step under either of the following
fixed progress conditions:

1. The first physical path never decreases in lexicographic order
   (using arbitrary fixed orders on outgoing edges and putting proper
   prefixes before extensions), and there is a continuing choice of
   steps without repeated path pairs and labels as long as both
   lengths are at least $m$. A strictly increasing lexicographic
   path-pair order is sufficient.
2. A weighted sum of edges in the two physical paths, plus a bounded
   potential depending on their terminal states and finite labels,
   increases strictly. There exist nonempty cycles $u,v_0$ with
   $$\frac{W_1(u)}{\log\rho(F_u)}+
     \frac{W_2(v_0)}{\log\rho(F_{v_0})}>0.$$
   Here $W_i$ is the sum of the respective edge weights,
   and $\rho$ is the matrix spectral radius.

Then condition (H), the robust common interval of the
[transfer criterion](../../../research/2026-12-21-transfer/README.md),
holds for some starting vertices and an open parameter neighborhood.

## Proof

Widths before multiplying the second by its coefficient are uniformly
comparable to $Q_U^{-2}$ and $Q_V^{-2}$ by the derivative bounds and
nontrivial hulls at finitely many terminal vertices. Fixed-length
connections alter these by only bounded factors. At each prescribed
terminal past take a sufficiently long fixed suffix to enter the
shape box for all earlier shapes in [0,1]. Strong connectivity and
an odd closed walk allow a bounded-length connection with either
parity to those suffixes. Start at realizable initial shapes strictly
between zero and one.

In case 1 take the first $N$ edges of the lexicographically largest
infinite path on the first arm, then the connection and suffix. On
the second arm stop at the first continuant at least that of the
first prefix, then connect and append suffix. The digit bound gives
overshoot at most four. Both unscaled widths tend to zero and are
comparable. In case 2 repeat the first cycle $N$ times and the second
the nearest integer to $N\log\rho(F_u)/\log\rho(F_{v_0})$ times before
connecting and appending suffixes. A nonempty digit matrix is
nonnegative with positive square; its bottom-right entry after $n$
powers is comparable to $\rho^n$, so again widths are comparable.
The initial weighted score tends to positive infinity by the strict
cycle inequality.

Choose the coefficient to put $v/w$ at the box's interior value and
the target to put $z$ there. Coefficients stay uniformly bounded
above and away from zero as $N$ grows. Whenever either accepted path
has length at most $m$, its unscaled hull width is bounded below
uniformly and the ratio condition gives the same for the other.
Consequently both lengths and the score in such a configuration are
uniformly bounded, also for coefficients in a slightly enlarged
fixed interval.

For large $N$, in case 1 no lexicographically nondecreasing first
path can lose the entire initial $N$-edge maximal prefix: stopping
inside it or taking an earlier different edge would strictly
decrease the path. This keeps its width too small to permit either
arm of length at most $m$. In case 2 the initial score exceeds the
uniform short-pair score bound. Thus no permitted returning step
can land in a pair too short to continue. This protection applies to
the landing as well as to the source, and does not assume that the
target is inside either hull.

Progress now gives a sequence of pair/label states with no repetition.
There are finitely many pairs of bounded total length, so those
lengths tend to infinity; by the ratio condition both widths tend
to zero. Arbitrarily extend both finite paths to infinite paths.
The resulting sum differs from $t$ by at most $(1+C)(w+v)$, even
when $t$ was outside the entire sum of the current hulls.
Compactness of the original transformed Cantor sum gives membership.
The fixed starting words and strict short-path protections persist
in a product neighborhood of the two original shapes, coefficient,
and target. Shrink to a common nondegenerate closed target interval.
This is (H).

A nondecreasing potential together with the explicit nonrepetition
condition is also valid in case 2. The signed-height bound alone
does not ensure progress or protect against shortening indefinitely.
Existence of a returning region satisfying these hypotheses remains
a separate problem.
