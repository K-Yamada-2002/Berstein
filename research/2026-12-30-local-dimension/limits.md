# Exact one-sided levels and prescribed sets of limits

Let $\alpha$ be an irrational in $(0,1)$ with finite Lagrange
constant. Let $\Omega(\alpha)$ be the set of bilateral limits of
its digit windows as the window centers go to $+\infty$. Digits
are eventually bounded. This is a nonempty compact shift-invariant
set $W$ with $\sigma W=W$. The set of accumulation values of its
Perron coefficients is precisely $h_0(W)$ and
$\lambda(\alpha)=\max h_0(W)$ by compactness and the uniform
error for a growing common window.

Call a nonempty compact bilateral subshift $W$ on a finite
positive alphabet admissible here if the following holds at
**every** $k\ge1$. Make a graph with vertices its words of length
$2k+1$ and unit-overlap edges for the words of length $2k+2$
that occur in $W$. Require this graph to be strongly connected.
Use $d(W)$ for the dimension of the fractional projection to
one arm. This criterion allows $W$ to be a decreasing intersection
of transitive shifts with no fixed finite memory.

## Variational formula

The possible $\Omega(\alpha)$ are exactly the admissible $W$.
For **any** family $\mathcal F$ of such sets, without measurability
assumptions, we have
$$
 \dim_H\{\alpha:\Omega(\alpha)\in\mathcal F\}
 =\dim_P\{\alpha:\Omega(\alpha)\in\mathcal F\}
 =\sup_{W\in\mathcal F} d(W).                                   \tag{5}
$$
Restrict $\alpha$ to finite Lagrange constant throughout.
The empty supremum is zero.

For necessity, every fixed finite block in $W=\Omega(\alpha)$
recurs arbitrarily late, and after a time depending on block
length all blocks of that length belong to $W$. This follows
by passage to subsequences on the bounded alphabet. Hence any
two vertices in the graph at $k$ can be joined in either order
using the late ray. For sufficiency denote by $Y_k(W)$ the path
shift of this graph, using center labels. They are nested
transitive shifts of finite type, with intersection $W$.
Conversely any nonempty decreasing intersection of transitive
subshifts on a fixed finite alphabet has the stated graph property.
For each fixed word length the finite languages stabilize to the
language of the intersection by compactness. For any nested
sequence of subshifts the same fact and the
[word sums](../2026-12-28-components/support.md#1-dimension-facts)
give convergence of their arm dimensions from above. Indeed a
strict upper bound by a word sum at one length for the intersection
holds eventually in the sequence.

For the packing upper bound let $s>\sup_{W\in\mathcal F}d(W)$.
Each expansion counted on the left eventually follows a
$Y_k(W)$ of dimension less than $s$. There are countably many
finite digit graphs, even with no common alphabet bound.
For each, its one-arm projection has upper box dimension equal
to its Hausdorff dimension. Taking all finite prefixes preserves
the packing upper bound by countable stability. This proves the
upper estimate for the whole family at once.

## Constructing the exact window limit

Fix one admissible $W$. We describe the construction a little
more generally. Let $C_n$ be any decreasing sequence of transitive
finite-type shifts in the finite alphabet, with intersection $W$.
Use strongly connected higher block presentations with increasing
radii so that their paths project by trimming into the preceding
ones. This is possible by recoding, since each shift is contained
in every earlier one. Fix a base vertex at each level. At level $n$
prepare a tour from the base back to it containing **every** word
of length $2n+1$ of $C_n$, with each occurrence inside the tour,
and a path from the base to the projection of the next base.
These finite words and paths can all be chosen in advance.

When $d(W)>0$, choose free loops at the base of $C_n$ with a
common length and distinct label words, as in the
[loop estimates](notation.md#dimension-facts-used-below). Use
$r_n\to\infty$ large enough that each has
$\log Q\le(1+1/n)r_n$ and their number $N_n$ has
$$
                   \log N_n\ge 2(d(W)-1/n)r_n .
$$
Their lengths are $O(r_n)$ by Fibonacci growth. Concatenate
$m_n$ independent such loops, the tour and the path to the
next base, then proceed at level $n+1$. All edge words use
labels before crossing the edges. The next portion continues
the previous path after projection. In particular, from stage
$n$ onwards every later finite portion is part of a path in
$C_n$. All window limits lie in $W$ and the tours put every
word of $W$ into the limit language, hence the window limit
set is exactly $W$. For $d(W)=0$ simply take tours of positive
length and connecting paths. This proves existence in that
case too.

Here are explicit growth conditions to justify dimension at
intermediate lengths. Let $A_i$ bound the length of the tour and
transition together at stage $i$, including an extra unit.
Choose the multiplicities successively so that
$$
 m_n r_n\ \ge\ n^2\left(1+r_{n+1}+\sum_{i\le n+1}A_i\right).
$$
For any sufficiently long digit prefix let $F$ be the sum of the
$r_i$ over its completed free loops. Then its log continuant
is at most $(1+o(1))F$. Indeed the sum of the prescribed lengths
so far and the size of one incomplete loop are $o(F)$ by the
previous stage's bound, logs of continuants are $O(1)$ per digit,
and the extra $\log 2$ per concatenation is negligible as
$r_n\to\infty$. Under independent uniform choices the negative
log mass of this cylinder is at least $(2d(W)-o(1))F$ since
completed loop choices are recoverable from their labels.
All bounds are uniform over the choices. Cylinders stopped at
an interval's length have comparable scales and bounded overlap
with that interval by the [separation estimates](notation.md#dimension-facts-used-below).
The mass bound thus gives Hausdorff dimension at least $d(W)$.
This proves (5).

## Consequences for a single height

Write $D(t)=\dim_H G(t)$. In particular for every set $B\subset
(0,\infty)$, including a singleton,
$$
 \dim_H \lambda^{-1}(B)=\dim_P \lambda^{-1}(B)
                  =\sup_{t\in B} D(t).                         \tag{6}
$$
We give a decreasing formula for $D(t)$, also proving that the
supremum in (5) for a nonempty exact level is attained by one $W$.

Choose a fixed alphabet $\{1,\ldots,m\}$ with $m>t+1$ and positive
$\epsilon_n\downarrow0$, $\epsilon_n<1$. More generally it
suffices that $t+\epsilon_1<m+1$, since any larger digit
forces a height at least $m+1$. Use the graph $Y_n$
with radius $n$ centered blocks whose **least** central height
with independent arms in that alphabet is at most
$b_n=t+\epsilon_n$. Use all consistent overlaps and trim vertices
off bilateral paths. These graphs, viewed as shifts, are nested,
contain $X_{b_n}$ respectively, and have all heights bounded by
$b_n+e_n$ with $e_n\to0$ from CF cylinder diameters. Put
$a_n=t-\epsilon_n$ and
$$
         f_n=\max\{d_C:C\subset Y_n,\ p_C>a_n\}.               \tag{7}
$$
The maximum is over cyclic components, zero for an empty list.
Every component at level $n+1$ projects inside one component
at level $n$ by trimming vertices. Its $p_C$ and $d_C$ cannot
increase on passing to the smaller shift. Thus $f_n$ decreases.

Any ray with $\lambda(\alpha)\in(a_n,b_n)$ eventually follows
$Y_n$ in a component qualifying in (7). Indeed late digits are
in the alphabet. An infinitely recurring forbidden window would
give a bilateral limit in $X_{\lambda(\alpha)}$ violating the
window test. A limit at the peaks then gives $p_C\ge\lambda(\alpha)$.
Thus the whole inverse image of this open interval has packing
dimension at most $f_n$.

Conversely, if the lists in (7) are nonempty at every level,
choose a nested chain of qualifying components of dimensions
at least $\lim f_n$. Such components occur at arbitrarily
large levels and their ancestors still qualify with that
dimension bound. Use the infinite branch principle for finite
levels. On the intersection $W$ of the component shifts we have
$\max h_0=t$ by compactness, since $a_n<p_{C_n}\le b_n+e_n$.
By (5) the irrationals with $\Omega(\alpha)=W$ form a set of
Hausdorff dimension $d(W)\ge\lim f_n$. It follows that
$$
    t\in L\ \Longleftrightarrow\
       \text{no list in (7) is empty},
   \qquad D(t)=\lim f_n.                                       \tag{8}
$$
A zero-dimensional nonempty level is allowed. The same estimates
show that $D$ is upper semicontinuous, since $\sup_{v\in(a_n,b_n)}
D(v)\le f_n$. The different case of prescribed sets of coefficient
limits is treated [here](prescribed.md).
