# The gain just past the upper endpoint

Keep the scales and path estimates in [loss.md](loss.md).
Put $\eta=r^{2\delta}$. We use the two different periodic
positions $P,R$ and the crossing $T$ in [attainment.md](attainment.md).

## Adding the crossing

There are vertices $i_P,i_R$ of $C$ with residuals $m_P,m_R$
and closed paths emitting $P,R$ respectively. The exact
[loop check](check.py) follows the next digit on the scheduled
stream for twelve edges in each case. Choose the smallest
positive $k$ with $l_{P_X^k}\le c r$, for a sufficiently small
constant $c>0$. The two periods are cyclic permutations of
each other, so both $l_{P_X^k}$ and $l_{R_X^k}$ are comparable
to $cr$ with uniform constants. This also follows by moving
a fixed prefix around the product and applying bounded
distortion. The same words occur on the other stream.

Use all blocks of the form
$$
          p\; P^k T R^k,\qquad p:i_R\longrightarrow i_P
             \text{ any finite path in }C.                     \tag{4}
$$
Every concatenation gives actual related futures at $m_R$, by
the matrix identities and the limiting argument using the
period at the final vertex. At the two distinguished positions
of $T$ the errors from the ideal crossing are bounded by $Ccr$
by the two periodic parts, hence by $r$. At all other positions
of $T$ and in the closer halves of the periodic parts the error
from the ideal crossing tends uniformly to zero. For the rest
of the sequence compare to two-sided ordinary $C$ paths. The
intervening pieces $R^k p P^k$ are ordinary paths and can be
extended in both directions. At the sites in question at least
half of each periodic buffer is retained between the site and
the nearest cut to a crossing. Thus the error tends uniformly
to zero there too, giving the bound $B+r$ since $A<B$.
For a one-sided beginning one may first extend by any preceding
blocks. The limsup is independent of the finite left boundary.

The $X$ words of (4) form a prefix code. The factor
`12331213212` occurs once at a fixed offset in each $T$, with
no other occurrence. In fact any factor meeting $T$ is checked
in its fixed periodic surroundings for $k\ge4$, and away from
$T$ we have ordinary paths. Hence if one block word is a prefix
of another their ordinary portions have equal $X$ length.
Equality of those portions implies equality of the ordinary
paths. Extend both paths by the same future $P^\infty$
at their terminal vertex. The full $X$
futures now agree, hence so do the $Y$ futures by their initial
matrix. The schedule fixes the entire edge path. Two different
stopping times at $i_P$ with the same $X$ length would give a
loop reading only $Y$, which is impossible.

For $\delta<s\le\delta+1/2$ the sum of $L(p)^s$ over all
$p:i_R\to i_P$ is at least $c_0/(s-\delta)$. At each edge
length the total $\delta$-weight from $i_R$ is comparable to
one, and a bounded connector to $i_P$ changes it by a bounded
factor. Sum over lengths spaced farther apart than the connector
bound, using $L(p)\ge16^{-|p|}$. Thus the sum of the minimum
absolute branch derivatives to power $s$ for (4) is at least
$$
                      c_1 r^{2s}/(s-\delta).
$$
Take $s=\delta+c_2\eta$ with $c_2>0$ small and fixed. Since
$r^{2c_2\eta}\to1$ the bound exceeds one. It still does for
a finite subfamily. Disjoint cylinders and probabilities
proportional to the minimum derivatives to power $s$ give
dimension at least $s$ by stopping at any small scale. After
the Smith transformation this proves $d_{100}(B+r)\ge s$.

## The price of ordinary stretches

For the upper bound discard a finite beginning of a pair with
limsups at most $B+r$, where $r$ is small and positive.
Use $G_{33}$ and the [stability estimate](gap.md) at every
remaining occurrence of a word in $R_{39}\setminus R_{33}$.
Call an occurrence on $X$ a mark, indexed by the distinguished
3 in `12331213212` or its reversal. There are just these two
possibilities. Each occurrence on $Y$ has a mark on $X$
within boundedly many edges. Indeed the second marked site
appears in the short recorded path, and closeness to the
unique crossing forces the entire corresponding 11-digit
word on the other stream for small $r$. The run bound converts
the bounded digit offsets to bounded path offsets.

We claim that all finite $X$ stretches containing no mark in
their interior have total weight, summing over all distinct
possible words and all lengths, bounded by
$$
                  C_3/(s-\delta),\qquad \delta<s\le\delta+1/2. \tag{5}
$$
Here weight means $l_w^s$, and a mark is assigned by its index
in the full stream. Delete a bounded number of edges on either
end. Both streams on the remaining portion avoid all 39 words
internally, by the preceding pairing. Read this portion from
its $G_{33}$ vertex with two additional initially empty suffixes
for $R_{39}$. The [product graph calculation](check.py)
retains the original schedule while also checking the stronger
suffix constraints. There are 7,322 vertices. After trimming
sinks and sources the graph agrees exactly with $G_{39}$
by the map keeping the two new suffixes and the original matrix.
The code checks a bijection of vertices and equality of every
labelled outgoing row. Thus removal of another bounded length
from both ends leaves an ordinary path. Indeed a path with at
least the graph size on either side of a vertex can be extended
infinitely through that vertex using repetitions. A path with
these margins at both ends of a segment extends the whole
segment.

At edge length $n$, the sum of weights in $G_{39}$ is bounded
by $C\exp(-c(s-\delta)n)$ by the level estimate at $\delta$
and exponential contraction. The two simple cycles satisfy
the same upper bound. Summing over $n$ proves (5), with the
bounded end pieces absorbed by a constant. This argument
neither assumes a common schedule in the two original graphs
nor estimates the cost of ordinary pieces by a larger
dimension.

## Counting overlapping crossings

At every mark in $X$, fix the two prefixes of the corresponding
ideal tails stopped at scale $K_0r$ with $K_0$ sufficiently
large. As in [the lower estimate](loss.md), these digits
are forced by the $O(r)$ closeness. Include the central 3
between them. This gives two possible words with a specified
index, each of weight $O(r^{2s})$ and length $O(\log(1/r))$.
For the reversed type use the destination at its distinguished
3. In either ideal two-sided word there is exactly one mark,
and both ends are eventually periodic.

Group consecutive marked intervals into connected clusters
by overlapping or touching. Inside a cluster a new mark after
the preceding one must lie past the preceding right endpoint
up to an additive constant. Otherwise its entire 11-digit
word would be visible in the preceding ideal word, impossible
by the uniqueness check. Here the preceding fixed left part
is longer than 11 for small $r$. In particular right endpoints
increase strictly and every added mark extends the union by
at least its own right part minus a fixed number of digits.
That portion has weight $O(r^s)$. Removing or adding bounded
end pieces costs only a bounded factor. Given the previous
word and index there are $O(\log(1/r))$ choices of the next
index and type in the same cluster. Thus the sum of weights
of full clusters, counting even their decompositions, is at most
$$
       C_4 r^{2s}\sum_{j\ge0}(C_5 r^s\log(1/r))^j
                            \le 2 C_4 r^{2s}.                   \tag{6}
$$
The bound uses $l_{ab}\le l_a l_b$. It allows overlapping
periodic parts and unbounded numbers of visits.

For clarity, apply this count to finite prefixes, retaining
the marks indexed in the prefix and trimming their fixed words
at the two ends. A boundary cluster with clipped words costs a
factor depending only on $r$ since at most $O(\log(1/r))$
digits are cut from each end of the full cluster. The same
bound covers a single cluster meeting both ends. There are
at most two boundary clusters. Ignore finitely many initial
sites if needed to use the estimates on both sides. All gaps
between clusters, including empty gaps, satisfy (5).
The sum of weights over prefixes of *all* lengths is therefore
finite if $C_6 r^{2s}/(s-\delta)<1$, by the geometric series
alternating (5) and (6). For $s=\delta+C_7\eta$ with $C_7$
sufficiently large this holds. The level sums tend to zero,
which bounds Hausdorff dimension above by $s$. The discarded
beginnings require only countably many unimodular changes.

This proves the upper-end estimate. Monotonicity as $r$ tends
to zero also gives $d_{100}(B)=\delta$.
