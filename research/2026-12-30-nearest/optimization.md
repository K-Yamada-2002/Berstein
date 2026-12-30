# Optimizing in the signed presentation

The object being optimized is a bilateral shift specified by
**any** exclusions of words of length at most $n$ on the five
letters of [the coding](coding.md). Its ceiling is the supremum
of the regular Perron heights on the expanded words. Impose
a ceiling at most $41/10$. The ordered list of results and the
scope of the exhaustive part are in [README.md](README.md).

## Conflicts on the two sides of a 4

A signed block $u^{\rm rev}c v$, $c\in\{D,E\}$, forces an excess
if
$$
 d_c+\inf g_u(P)+\inf\big(\epsilon_c f_v(J)\big)>41/10.
$$
Here $f_c(x)=1/(d_c+\epsilon_c x)$ is the forward map and
$g_c(x)=\epsilon_c/(d_c+x)$ the past map. Both wings $u,v$
are written outwards, and the intervals $P,J$ are those of
[coding.md](coding.md). Thus one can read the wing with larger
current range, trying every letter there and keeping shorter
conflicts when possible. [nearest.py](nearest.py) uses depth
13 including the center, rational endpoints and strict comparisons.
All bounds in the comparison are necessary, and no completeness
of this conflict generation is needed.

The shift is determined by its **occurring** length-$n$ blocks.
Forbid all the generated excesses of length at most $n$ right
away. Each longer excess requires at least one missing length-$n$
factor. Otherwise a left extension of its initial $n$-block and a
right extension of its final $n$-block would realize the entire
excess because every length-$n$ window is allowed.

[optimal.py](optimal.py) uses such a list of disjunctions. At a
node, `cut` means missing, `keep` means occurring, and a clause
met by a missing factor has been discharged. First enumerate
the first occurring member of the proposed extra exclusions.
If none occur we already have inclusion. Split a remaining clause by
the **first** missing factor in a chosen order. An empty clause
among those still required gives a contradiction. Every choice
is accounted for. Internal heuristics such as widths and frequencies
only order the trials. The fixed alphabet size, depth and ceilings
make all comparisons in this traversal rational.

The current upper shift omits the initial exclusions, `cut`
and all the generated excesses of length $n+1$. The last
condition is used even before a particular length-$n$ factor
of that excess has been chosen. This remains an upper shift
for the current branch.
Use a suffix automaton for these exclusions, trimming to bilateral
paths and merging equal followers. The correctness proof for the
[regular graph computation](../2026-12-29-order/proof.md#automata-and-height)
works on any finite alphabet. Stop when there are no paths,
some required occurring word is impossible even in this upper
shift, the upper shift lies in the proposed optimum, or its dimension
is proved strictly below the tested threshold. The last pruning
also works for all supersets of the already tested exclusions.
A failed polynomial test by itself prunes nothing. The routine
`control(n)` raises an error if any leaf is unaccounted for.
Its optional callback is only for discovery and is absent from
the replay.

The winning language is strongly connected, as verified on the
trimmed signed graph. Any proper closed invariant subset loses
dimension by omitting a finite word. The
[strict drop argument](../2026-12-28-components/support.md#1-dimension-facts)
uses only bounded distortion with a uniform constant for replacing
fixed-length paths and bounded path multiplicity. Both hold for
these digit maps, since each digit is deterministic from a state
and $f_c$ contracts on $J$. Thus containment in the winner proves
uniqueness as a **shift**, including all nonrecurrent words. There
may be several lists of exclusions representing that same shift.

## The signed polynomial test

Write $s$ for a proposed dimension and $p=2s$. The positive operator
on vectors of functions on $J$ is
$$
  (L a)_j(x)=\sum_{i\xrightarrow{c}j}
       (d_c+\epsilon_c x)^{-p}a_i(f_c(x)).
$$
Iterating it on the constant vector 1 gives the path sums ending
at $j$, using actual derivatives. The number of paths spelling
a word is at most the number of vertices. By the dimension
criterion in [coding.md](coding.md), a positive vector with
$La<a$ throughout gives a strict upper bound on dimension, and
$La>a$ a strict lower bound. Strict pointwise bounds on the
compact intervals give a uniform strict ratio. Its consequences
persist for exponents in a neighborhood by continuity.

[operator_cf.py](operator_cf.py) proposes polynomial coefficients
in $t=x-1/3$ by packed integer iteration, then checks them directly
without relying on the iteration. For each letter put
$b=d+\epsilon/3$. Expand the column
$$
     (b+\epsilon t)^{-p}\big(1/(b+\epsilon t)-1/3\big)^k .
$$
To compute the zeroth column apart from the factor $b^{-p}$ start
at 1 and multiply the coefficient of degree $j-1$ by
$-\epsilon(p+j-1)/(bj)$. Each next column is obtained by series
division by $b+\epsilon t$ then subtracting a third of the old
column. Enclose $b^{-p}$ with [the log-series test](../2026-12-28-rational-variation/polynomial.py)
in consecutive multiples of $2^{-90}$. The decimal evaluation
only proposes the two endpoints. All logarithm comparisons are
rational.

Use $|t|\le R=3/25$. Retain coefficients through degree $m$,
charging twice the largest rounding error since
$\sum R^j<2$. Bound terms through $N=m+18$ individually.
On the complex unit circle $|b+\epsilon t|\ge4/3$ and the second
factor before taking the $k$th power has modulus at most $13/12$.
Analyticity on the closed disk and Cauchy's estimate bound the
rest by $2(13/12)^kR^{N+1}$. Multiply these errors by the absolute
values of the proposed coefficients, then check positivity of the
polynomials and of the signed residuals by taking the constant
term minus the total absolute nonconstant bound and all errors.
The final comparisons use integers.

In the optional [normalized check](fast.py), put $U=2^{51}$
and use $u=t/R$ on $[-1,1]$. Multiply the coefficient of index
$j$ in column $k$ by $R^{j-k}$, expressing both the input and
output in the new basis. Round to the nearest multiple of $1/U$.
Multiply the above uniform error by $R^{-k}$, round it up in
the new units and charge one additional unit per coefficient.
Thus all errors for this column are bounded on the real interval.
[The C++ program](test.cpp) takes 36 integer iterates at degree
ten as a proposal, then tests strict positivity of the polynomials
and of their differences with the transformed polynomials by
the same absolute sum rule. The Python program handles refusals
by branching or trying the higher degree tests at a leaf.

Here are overflow bounds for this optional calculation. Both
matrix entries and the new error are at most $U$ in absolute
integer units. There are at most 5,000 edges. Each trial input
is less than $512U$ in magnitude, so each sum before rescaling
is smaller than $55000\cdot2^{111}<2^{127}$. Division truncates
towards zero, after which the bound is checked again. All
converted trial entries fit signed 64 bits. For the final
tests put $d$ equal to the maximum incoming degree and $B$ the
maximum magnitude of a proposed coefficient. The sum of absolute
values in any residual test, including the error and diagonal
terms, is at most $BU(11+11\cdot12d)$. The program checks
$BU(1+11\cdot12d)<2^{126}$, so the conservative bound is
below $2^{127}$ as $d\ge1$. No trial rounding enters as an
assumed inequality. The unaccelerated proof uses unbounded
integers throughout.

## Two encodings of each winner

[confirm.py](confirm.py) also constructs an ordinary digit graph.
Remember the previous sign and emit $a_i$ followed by 1 in the
negative case. An intermediate vertex is used for the two-digit
output. Read the resulting digit graph from the set of all states,
keeping all compatible vertices on each digit, then trim as above.
The subset graph has the same finite words before trimming since
every nonempty subset admits exactly the union of the individual
continuations. Bilateral correctness after trimming follows by
compactness applied to arbitrarily long finite windows. This
presentation can have redundant components.

The [ordinary polynomial test](../2026-12-28-rational-variation/polynomial.py)
checks both dimension bounds on that graph in the original
coordinates. The maximum is enclosed by independently maximizing
the two ordinary fractions at each edge, greedily in alternating
order to 64 digits. The last digit does not need to be extremal
in a unique state. At each step take all vertices with a greedy
edge, using incoming edges in reverse. Complete both prefixes by
$[.263,.792]$ and use separate upper and lower bounds on the
overall maximum. The program verifies both are in a single bin
of size $10^{-18}$. It compares these with another upper bound
in signed coordinates from 70 simultaneous iterations of both
interval recursions, rounded outwards in units of $10^{-33}$.
For each central signed edge we use the past interval at its
source and the future at its target. Inserted 1s do not compete
with any of the reported maxima.

## No finite list in regular digits

For each of the seven regular presentations [regular.py](regular.py)
exhibits $a,b$ for which $a(11)^j b$ is a minimal forbidden word
for every $j\ge0$. Indeed the sets of possible final states
after $a$ and after $a$ without its first digit are each
unchanged by appending `11`. From the first set, $b$ is
impossible but $b$ without its last digit is possible.
From the second set $b$ is possible. We get minimality for
every $j$. A finite type shift with bans through length $k$
cannot have minimal absent words of length greater than $k$,
by the same extension argument as for the clauses. Thus none
of the regular images are of finite type.

Let $Y_k$ allow every word whose length-$k$ windows occur in
the regular image. Compute it by listing the minimal absent
words of length at most $k$. At a nonempty prefix one needs
only the possible final states for the prefix and for the prefix
with its first digit dropped. Equality of these sets rules out
all longer minimal absent words starting there. A first empty
set with a nonempty second set gives a minimal absent word
if the preceding prefix still occurred. These are precisely
the cases of `exclude`. The sets $Y_k$ decrease and all strictly
contain the image. The earlier maximum test gives the first
$k$ with ceiling below 4.1, including a strict failure of
$Y_{k-1}$ and hence of all coarser approximations. At $k=2$
the loop in the program begins, with strict failure in every
case. The two dimension tests on the graph of $Y_k$ use the
regular operator again. No optimality of $Y_k$ is assumed.
