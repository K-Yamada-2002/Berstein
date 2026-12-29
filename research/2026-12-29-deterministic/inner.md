# Deterministic inner approximation

Suppose a digit-labelled graph presents $Y\subseteq X$ and has
at most one outgoing edge of each label at every vertex. Trim
it to vertices on bilateral paths. Use the [protected words and
cuts](probes.md), with at least $c_0 L N$ cuts, and suppose the
number of vertices is at most $c_0 L N/4$.

## Missing continuations

At every vertex $v$ there is a family of missing protected words
of total weight $\gg h$ of one of the following forms.

* At least $c_0 N/4$ of the original $A_i$ cannot be read from
  $v$ (decrease $c_0$ as needed).
* A single altered word cannot be read from $v$.

Indeed otherwise the original paths from $v$ for readable words
retain at least $3c_0 L N/4$ cuts, using at most $L$ cuts per
index. Each altered word for one of these cuts must pass the
same vertex there as the original word, by determinism. Two
of the retained cuts coincide in vertex. The splice in the
same group or the altered continuation in different groups
then produces a path with a forced high site. Every finite path
in the trimmed graph is bilaterally extendible. This is impossible.
The two weight bounds follow from the constructions and $Nr^{2s}=h$.

## One-sided access to a protected word

Let $Z_j(v)$ sum $\ell_w^s$ over paths of length $j$ starting
at $v$, and $Z_j^*$ be the maximum over vertices. Distinct paths
from $v$ have distinct labels. Thus $Z_j^*\le C$ by the
[uniform estimate](../2026-12-29-loss/bounds.md). Also the maximum
is submultiplicative and
$$
          Z_n^*\ge \exp(nP_Y(s))
                    \ge 16^{-n(s-d(Y))}.
$$
Indeed the shift word sum lies between the maximum and the
maximum times the vertex count, so they give the same pressure.
The last inequality is the elementary pressure slope bound.

Suppose $s-d(Y)<\varepsilon h$. Choose a large fixed $K$ and,
taking $\varepsilon$ small after that, let $n=\lfloor K/h\rfloor$.
Choose $v$ with $Z_n(v)\ge1/2$. For every $j\le n$ we get
$Z_j(v)\ge 1/(2C)$ by splitting paths after $j$ digits.

Fix a large **constant** $b$ and $0\le j\le n-b$. Consider prefixes
$w$ of length $j$ from $v$ with a tree of length-$b$ followers.
If it contains no branch with both 1 and 3, its total follower
weight is $O(\exp(-\lambda b))$ by the
[one-tree estimate](../../theory/verified/grid-pressure.md#1-elementary-pressure-and-exact-binary-threshold).
All such prefixes together therefore contribute at most
$C C' \exp(-\lambda b)$ to $Z_{j+b}(v)$. Take $b$ so this
is $<1/(4C)$. The remaining prefixes have total weight bounded
below uniformly, using the upper bound $C$ on each follower sum.

For each remaining $w$ fix a common follower prefix $p$ of
length $<b$ admitting both 1 and 3 next. Fix any one infinite
past to $v$. Every site of $wp$ has height at most $q$ with
this past and **every** continuation starting with 2. Indeed
the two continuations through 1 and 3 are realizable with that
same past, and bracket the new fraction by monotonicity.
The appended 2 is safe at its own site.

After $wp2$ insert the missing family for the resulting vertex,
or all original words if the digit 2 is already impossible.
This gives words unreadable from $v$. Complete them to lengths
within a fixed constant of $2n$ by protected words of total
weight $\gg1$ at the required approximate length, using the
[grid supply](../2026-12-29-loss/bounds.md). All fitted labels
admit an exterior with height $\le q$ at their own positions.
The words of the missing family have length $O(L)$ and
$n/L\to\infty$, so there is room. By the lower product inequality
with a bounded number of pieces the summed weight, counting
these constructions for all $j$, is $\gg nh$.

## Bounded multiplicity

From any resulting string find the first digit at which it is
unreadable starting from the fixed $v$. This is well-defined
by determinism, and lies at the appended 2 or inside the missing
word. The original center of this missing word is within $O(L)$
of that digit. All candidate centers are separated by $\gg L$
when distinct. To see this, pad the same resulting string by
twos. A fixed positive fraction of $L$ on both sides of the
original center lies within its missing word and avoids the
second center if present. The guard there excludes every other
candidate, since each has height tending uniformly to $q$ under
that padding.

Given the center, the first scale-$r$ stop to its left and the
fixed added length recover the start of the missing word, for
either type. There are at most $b$ choices of $j$ and the prefix
$w$ is then fixed. The choice of $p$ and of missing family was
fixed for each such prefix. For an original word the right end
is decoded by the same stop rule. For an altered word only one
was chosen. For each fill length, use distinct filling labels.
The multiplicity is bounded independently of $L$ and $K$.

Thus the uniform estimate for words safe at their own sites
bounds $nh$ by a fixed constant, since only boundedly many
final lengths are used. Taking $K$ sufficiently large gives the
contradiction. We have proved $s-d(Y)\gg h$.
