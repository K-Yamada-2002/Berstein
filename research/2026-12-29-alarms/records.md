# How often a one-sided decision can change

Use [the scores](rays.md) and write $\sigma=H-t$ for the
distance below the largest ordinary height. For $I=[U,H]$
only the two top locations matter, in either reading direction.
Use the weights and estimates (1), (2) of [cost.md](cost.md).
All constants below may be chosen uniformly over the two
directions.

## Upper bounds

For $t\in V$ there is a path attaining score $t$ and no higher
score. Thus the observed ray, read outwards, avoids any pattern
forcing score $>t$. For every sufficiently small $a>0$ there
is a prescribed path $P_a$ forcing score $>H-a$ of weight
$\asymp a^d$ and length $O(\log(1/a))$. Use the nine edges
and $\lceil\log(1/a)/\log(1/\tau)\rceil+C$ additional edges
on the observed side of one of the isolated occurrences.
Consequently by (2) and the dimension bound following it,
$$
      \dim_H(V\cap(-\infty,H-a])\le d-c a^d.                  \tag{3}
$$
Reversing a path for the left arm has no effect on its weight.
The omission is needed only at copies entirely inside the ray.
As $V$ lies in two translated ordinary arm sets the local cover
bound $O((R/r)^d)$ is immediate. Here and throughout the
statement about $N_r$ concerns length-$r$ intervals.

There is also a global improvement. Write $N=\log(1/r)$ and
stop the observed ray at scale $r$ as in (1). First count the
values with $\sigma\in[a,2a]$, $a$ dyadic and small.
For such a value its initial digits must agree with a specified
one of the two exposed extremes up to scale comparable to $a$.
We may prescribe
$\lfloor\log(1/a)/\log(1/\tau)\rfloor-C'$ digits, reducing
the length if necessary by a constant. This has probability
$O(a^d)$. There are boundedly many possible initial paths.
For $\log(1/a)\le c_1 N$ with $c_1$ small enough, at least
$c_2 N$ additional digits are needed before stopping, by
the bound on consecutive continuants. On this further segment
the full pattern $P_a$ must be missing. The conditional version
of (2) gives total mass at most
$$
                   C a^d\exp(-c N a^d).
$$
Every stopped path has probability $\gg r^d$.
Splitting the geometric sequence $N a^d$ at 1 gives a sum
of $O(1/N)$ over dyadic $a$. For $\sigma$ bounded
below by a fixed positive constant use (2) with one fixed hole,
giving exponentially small mass. All remaining values have
$\sigma\ll e^{-c_1 N}$ and contribute
$O((e^{-c_1 N}/r)^d)$ intervals by the local bound.
This proves
$$
                    N_r(V)\ll r^{-d}/\log(1/r).                \tag{4}
$$
The same reasoning for (3), (4) works for the longer past-only
range beginning at $b$, since outside $[U,H]$ there are at most 22
translates and a fixed omission.

## Many examples surviving the limsup test

We construct members of $W$ at a prescribed scale
$\lambda=\tau^{4j}$ with large integer $j$. The construction
gives points at distances between $a_0\lambda$ and $A_0\lambda$
below $H$, with $0<a_0<A_0$ fixed. Use the isolated path for
state 20. Retain the central bridge of `sites.json` and
$j$ additional four-digit periods on the observed side.
On that side join it to the all-2 loop of the avoiding graph
using the fixed connecting path. On the unobserved side retain
the infinite periodic end. The label of the all-2 vertex in
the ordinary graph is 16 and in the avoiding graph it is 37.
Put at least nine successive twos immediately outside the
connection. The observed ray agrees with its maximizing ray
through $4j+O(1)$ digits and must differ by at most a fixed
number of further digits because of `22`. The first-difference
estimate gives the claimed two bounds for the score. These
constants can be fixed before choosing the farther continuation.

On the outside of this run of twos, use an infinite sequence of
padded 16-to-16 blocks, read with the correct orientation.
Choose their variable length
$$
                     k=\lfloor c_3\lambda^{-d}\rfloor .
$$
Omit both digit patterns necessary for score $>H-2A_0\lambda$,
each comprising the nine digits with the matching exposed prefix
of length
$\lfloor\log(1/(2A_0\lambda))/\log(1/\tau)\rfloor-C'$.
These have weights $\asymp\lambda^d$, contain no double 2 and
have length $O(j)$. As in [the padded construction](cost.md#avoidance-of-a-pattern)
a sufficiently small fixed $c_3>0$ leaves a uniformly positive
total weight. The two patterns are necessary on the ordinary
graph for the *score* inequality, regardless of whether their
nine digits also occur from other sources.

All other scores are strictly less than the central one.
Indeed a dangerous pattern meeting a variable block is confined
to that block and at most one 2 on either side. In the central
part a site depends on a nine-edge path. If this path does
not meet a variable block it is either all twos or taken from
the avoiding graph with just the single indicated hit, because
the padding passes through the ordinary vertex 16. The same
check works when both periodic ends are truncated after many
periods and connected to the all-2 loop in the avoiding graph.
A site in the variable part cannot use more than one padding
digit in an entire dangerous pattern, on each side, even if its
unobserved side is very close to the join.

Every resulting score $t$ lies in $W$. Concatenate, in ordinary
forward order, copies of the finite construction which use the
first $l$ variable blocks outwards and $l$ additional periods on
the hidden side, with $l$ increasing to infinity. Close at vertex
16 with the same connecting paths and padding. Begin with all
twos in the past. The other sites always satisfy the preceding
uniform upper bound, and the central sites have scores and actual
heights tending to $t$. This gives the two limsups on a single
path, including when the exposed ray points to the future.

The block dimension estimate gives a subset of $W$ of dimension
at least $d-C\lambda^d$. The fixed initial segment and translation
of the exposed arm are bi-Lipschitz on the tails for fixed $j$.
Taking $\lambda$ in a fixed ratio to $R$ with $a_0\lambda\ge R$
proves the matching lower bound for (3). It follows that both
sets have dimension $d$ at the upper endpoint. They have
$d$-dimensional Hausdorff measure zero already by (4).

## Uniform lower counts, even in shrinking intervals

Choose $\lambda=\tau^{4j}$ comparable to
$$
                  c_4\min(R,(\log(1/r))^{-1/d})
$$
by rounding down in this geometric sequence. Choose the fixed
$c_4$ small enough that $A_0\lambda\le R$ and the first complete
variable block has cylinder size $\le r$ even before including
the marked prefix. The latter uses the uniform exponential
upper bound on $\ell$ and the formula for $k$.
Give the retained blocks independent probabilities proportional
to their unpadded weights. Any initial segment within the first
variable block has probability at most $C\ell(u)^d$,
uniformly in $j$, by (1) and the fixed positive weight retained.
This also holds when the block is read in reverse.

For $r$ smaller than a fixed small multiple of $\lambda$,
the score interval of length $r$ pulls back to a tail interval
of length at most $Cr/\lambda$. Stopping at that scale in the
first block and using the uniform separation gives mass
$O((r/\lambda)^d)$. One can take the scale at least $r$ in
this step. For larger $r$, at least one example suffices.
Thus
$$
 N_r(W\cap[H-R,H])\gg
 r^{-d}\min(R^d,1/\log(1/r)).
$$
This and (4) prove both assertions for $E=V,W$.

## Constant intervals

Write $V_s$ for the closed $s$-neighborhood on the line.
A maximal separated subset and the cover estimate give
$|V_s|\asymp s^{1-d}/\log(1/s)$. The points of $V$ are precisely
where a new height can be attained at its own threshold.
Any open subinterval of $I$ disjoint from $V$ has constant
largest language. Conversely any point of $V$ interior to $I$
forces a change from every strictly lower threshold in $I$.

The number of complementary intervals of length at least $r$
is $O(N_{r/2}(V)+1)$ by separated endpoints. For a lower bound
compare $|V_{A r}|$ with $|V_r|$ for a sufficiently large fixed
$A$. Their difference is $\gg r^{1-d}/\log(1/r)$. An interval of
length at most $2r$ contributes nothing to the difference, any
larger bounded one contributes at most $2Ar$, and the two end
pieces contribute $O(Ar)$ together. This gives the lower bound.
