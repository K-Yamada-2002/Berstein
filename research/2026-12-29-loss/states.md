# A lower bound for arbitrary finite labelled presentations

Let a finite directed graph with at most $M$ vertices, each edge
labelled by a single digit in $\{1,2,3\}$, present the labels
of all bilateral paths. Write $Y$ for that nonempty shift. Allow
nondeterminism, reducibility and arbitrarily many presentations
of a single sequence. We prove that each of the infima
$$
                \inf_{Y\subseteq X}(s-d(Y)),\qquad
                \inf_{Y\supseteq X}(d(Y)-s)
$$
is at least $c M^{-\alpha}$, where
$\alpha=2s/\delta-1$. In particular this is a bound on states
even when orders of forbidden words are not available.

## Ordered choices

Use [the scale construction](number.md) at $r=(a/M)^{1/\delta}$.
For $l=\lceil\log_2(1/r)\rceil$, write $h=r^{2s-\delta}$.
From its low markers of type $A$ choose $N\asymp r^{-\delta}$
of the form
$$
                   L_i\,R_i,\qquad i=1,\ldots,N
$$
where $L_i$ ends in the marked 3 and $R_i$ is the right flank.
Require that whenever $j>i$, $L_j R_i$ has height above $q$
at the mark and strictly below $q$ at all its other sites under
all ternary exteriors.

Indeed choose first a maximal separated set in the exact left
projection with separation $10r$, in increasing order. Its size
is comparable to $r^{-\delta}$ by regularity. Use the stopped
pair of each and its low marker $A$. Each stop fixes both exact
coordinates to within $r$, even allowing arbitrary exteriors,
so the claimed strict inequality at the mark holds. All other
positions satisfy the uniform mixed guard as in [the marker
construction](switch.md). Use $L$ there sufficiently large
uniformly, since each truncated arm is taken from a witness
eventually binary at a bounded distance from its stop.
Each $L_i$ separately and each $R_i$ separately identifies $i$.
Every combined marker has weight comparable to $r^{2s}$ and
both arm lengths comparable to $l$. Its endpoints are readable
from its center, since first crossing $r$ stops each arm
individually, followed by the same fixed number $L$ of further
digits. Choose $a$ sufficiently small that $N\ge 2M$.

## Inner graph

For every $L_i R_i$ occurring in $Y$, take a witnessing bilateral
path and record the vertex just after the mark. Two different
indices cannot have the same vertex. Otherwise the higher-index
left path and lower-index right path yield a witness in $Y$
with a site above $q$. At least $N/2$ low markers are absent.
Use these with the inner insertion argument of
[the word proof](number.md#the-inner-lower-bound-including-very-long-exclusions)
to obtain $s-d(Y)\gg h$. That argument uses only the absent
markers and the subshift property once the count is known.

## Outer graph

Trim the graph to vertices on bilateral paths. Any finite path
there extends on both sides. Let $\mathcal A$ be the set of
protected pieces in the [outer insertion argument](switch.md)
for $X$, choosing the disjoint length ranges from a fixed large
multiple of $l$ through $K/h$. The weight sum is $\gg K/h$.
Call a subset of vertices sufficient if every finite concatenation
of members of $\mathcal A$ and low words $L_iR_i$ can be read
starting somewhere in it. The whole vertex set is sufficient
because these concatenations belong to $X$ after padding.
Given a sufficient set $S$, its set of destinations after any
fixed member of $\mathcal A$, or any fixed $L_iR_i$, is again
sufficient. Only consistency of finite paths is being used.

Apply this after an arbitrary chosen protected piece, still writing
$S$ for the current sufficient set. For every vertex $v$ attained
from $S$ by some $L_j$, mark the **largest** such index $j$.
There are at most $M$ marked indices. For each unmarked $i$
use as new set
$$
                 S_i=\bigcup_{j>i}\operatorname{Dest}(S,L_jR_i).
$$
It contains $\operatorname{Dest}(S,L_iR_i)$, since each intermediate
vertex after $L_i$ is also attainable by a larger index.
Thus $S_i$ is sufficient. At every step there are at least
$N/2$ choices of $i$.

Iterating for $b$ pieces and $b$ high markers gives an actual
finite path for every prescribed history of the indicated choices.
Indeed the unions store precisely the possible endpoints after
some choices of the replacing indices. A final path can select
these indices retrospectively. Take one realized digit string
per history. With all-2 padding the sites above $q$ determine
all centers, then all boundaries, the indices $i$ on the right
and the protected pieces. Distinct histories give distinct
strings even if a labelled string has many lifts to the graph.
There is no need to use the number of subsets in the state bound.

Each possible high insertion has weight $\gg r^{2s}$, independently
of the index chosen retrospectively. At every step the $N/2$
choices therefore contribute $\gg h$. Together with the protected
pieces and the product bounds this gives total weight at least
$(c_0K)^b$ on strings of lengths at most $2Kb/h$. As in
[the pressure argument](switch.md), take $K$ large and then let
$b\to\infty$ to obtain $d(Y)-s\gg h$.

## A general upper estimate

The construction with [a budget for written digits](long.md)
gives an upper bound $O((\log M/M)^\alpha)$ on either infimum,
even for deterministic outgoing labels. Use one state per
proper prefix of a forbidden word, including the empty prefix,
and retain the longest suffix that is such a prefix, rejecting
whenever a ban ends. This keeps at most one plus the sum of the
lengths. Every legal bilateral word lifts by taking these suffixes
of its past at each position, and a forbidden block is rejected
from any state. This bound and the two lower estimates give the
exact exponent $M^{-\alpha+o(1)}$.

The [later presentation](../2026-12-29-graphs/README.md) attains
the lower order in both directions using nondeterminism. It also
uses only linearly many edges in the vertex budget.
