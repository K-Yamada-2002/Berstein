# Proof of the two graph classifications

All graphs below use the ordinary edges of the
[pinned Hazel chart](../2026-12-20-width/hazel.json).
[The setup](trimgraph.py) regenerates the chart, checks its digest
and numbers the edges by source and digit. A graph in the theorem
is specified by its nonempty edge set and has just the incident
vertices. We require strong connectivity and allow a single vertex
with a loop. The edge labels are deterministic from each source.
There is no prescribed start for bi-infinite paths.

## Necessary deletions

For any finite path through a chosen 3-edge record its two words
read away from that edge. Give both omitted tails the interval
$[1/4,4/5]$, containing every allowed continued fraction. Evaluate
the two finite prefix matrices on the endpoints and sort, so the
sum with 3 has a rational lower bound. Whenever this exceeds the
cutoff, some edge in the path must be absent. Indeed, a strongly
connected graph containing the whole path can extend it in both
directions. The conclusion holds even if labels occur repeatedly
or have more than one lift to the chart.

`short_cuts` in [trimgraph.py](trimgraph.py) generates enough
such necessary deletions using paths of at most ten edges.
At each step it extends the side with larger remaining range.
The choice of side is just a way to obtain short witnesses. It
never treats an unresolved path at the length limit as safe.
Each recorded set of indices must lose at least one member.
Remove protected edges from these sets and discard redundant
supersets.

[The checker](verify.py) starts from all 87 edges. A node carries
an upper edge set $U$ and an obligatory subset $F$. Ignore a
deletion condition already met by $U$, and remove $F$ from each
other condition. An empty resulting condition is a contradiction.
For a chosen remaining condition $x_1,\ldots,x_m$ branch by
the first missing edge. In child $i$ discard $x_i$, and require
$x_j$ for every $j<i$. Split into the strongly connected components
of the remaining graph. A sought graph lies in one component, which
must contain all required edges. Discard any upper set contained in
an answer already supplied, or with a proved dimension below the
threshold when that threshold is in force. A branch with no
condition left and no such deduction raises an error. This proves
completeness by finite descent in the number of edges.

## Keeping all binary words

Here $F$ initially consists of all edges with digits 1 and 2
reachable by those digits from 16. These 20 edges are necessary,
since `22` whenever readable always ends at 16. Follow it by
arbitrary binary digits. Conversely the indicated binary subgraph
reads all binary sequences, by taking limits of finite segments.
Thus it suffices to use the component of 16. For cutoff $41/10$
we obtain 73 necessary conditions. The test visits 1,134 nodes,
of which 288 are already contained in one of the 16 answers.
Every child discarded at component reduction fails the required
edge test. The 16 supplied edge sets are pairwise incomparable,
strongly connected, and have maxima strictly below the cutoff
by the separate computation below. This proves maximality and
exhaustion without any dimension restriction.

## Requiring dimension at least $7/11$

There are no protected edges initially. With cutoff $207/50=4.14$
the list has 730 conditions. The 958 nodes include 478 upper
dimension certificates and 28 inclusions in an answer. The
possible graphs are contained in one of the four final rows of
[graphs.txt](graphs.txt), denoted $B,C,D,E$ in file order.
We use $A$ for the ninth row.

Now process each of $B,C,D,E$ and recursively every proper
strongly connected subgraph by removing any one edge and taking
components. This step needs no new height test for discarding a
graph. Retain every graph unless already processed or certified
to have dimension below $7/11$. Containment in an already rejected
edge set suffices, by monotonicity. Of 1,400 distinct tests 1,341
certify small dimension. All 59 others pass the height test, and
the 33 inclusion-minimal survivors pass a strict lower dimension
test, hence all 59 have dimension strictly above $7/11$.
See the [dimension proof](pressure.md).

## Attainment and exact values

For every 3-edge, independently maximize the two tails by the
alternating order of continued fractions. In the reverse direction
use the reversed graph edges. From a set of possible starting
vertices, retain all endpoints on the least digit at even depth
and greatest at odd depth. There are no dead ends. Repetition of
the same set with equal parity supplies a periodic suffix. Every
finite prefix is realizable, so the infinite word is realized by
compactness. Incoming and outgoing paths join at the chosen edge.
Other central digits have height below 4. Every listed graph has
maximum above 4. Enclose the two fractions after 180 digits with
free tails in $[0,1]$. In the 59-graph calculation, all ties at
the top, including across graphs in a group, are resolved by exact
equality of the two infinite digit sequences, allowing exchange.
Comparison up to the larger preperiod plus the product of period
lengths suffices. The six groups have disjoint enclosures.

The following gives independent exact expressions for the two
lowest groups. In the convention $F_d(x)=1/(d+x)$, if a period
starting at the peak has matrix $\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$
of determinant 1, the height is
$\sqrt{(a+d)^2-4}/b$. Indeed the forward continued fraction
including the peak and the negative of the reverse fraction
excluding it are the two roots of $bX^2+(a-d)X-c=0$.
This follows by the fixed point equations for the period and
its transpose. The difference gives the formula.
The checks for $A,B,C$ match the greedy tails with the periodic
ones and read the corresponding cycle. This yields
$4\sqrt{26}/5$ for `311132` and $3\sqrt{93}/7$ for `3122`.
The first value occurs only for $A$. The second occurs 26 times.
In particular a graph meeting the dimension condition and having
maximum strictly below the latter value must be $A$.

For any of these strongly connected graphs, follow a two-sided
maximizing path for the Markov value. For the Lagrange value
concatenate longer centered blocks joined within the graph.
All heights are bounded by the maximum, which is approached at
the chosen centers. Uniform continuity in the finite window
justifies the limit, also when using finite pasts for a one-sided
continued fraction.

[The second test](cross.py) also encloses every listed maximum
by 92 iterations of the endpoint recursion, rounding out in units
of $10^{-45}$. At a vertex the new minimum uses successor maxima,
and the new maximum uses successor minima. This test requires no
period identification.

## Recovering the digit restrictions

From all possible starting states follow a nonempty word and its
suffix obtained by removing its first digit. If the full set of
possible endpoints is empty but the suffix set is nonempty,
and the previous prefix was readable, record a minimal forbidden
word. If the two endpoint sets coincide, no extension can be a
minimal forbidden word. Otherwise continue with the next digit.
All branches terminate as checked by `restrictions`. Since any
finite readable path in the strongly connected graph extends,
these are precisely the minimal exclusions, and compactness
recovers the whole digit language from them.
