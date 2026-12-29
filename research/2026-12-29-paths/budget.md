# The exact cost of the eight-digit restrictions

An additional forbidden path is a pair (ordinary starting state, digit
string), applied at every position in either arm after its stem, with
the prescribed state. Each path must contain a run of eight active
digits. We keep the [11-rule background](../2026-12-28-run/marks.py)
unless an equivalent reduction is proved. We charge once per pair.
No restriction on total length or on the positions of the active digits
is needed in the second part.

## First use only eight-digit paths

[The counter-free calculation](eight.py) enumerates 73 such paths
which can actually occur. A path of the ordinary graph that never
occurs has no effect. Indices in [the result](eight.json) are zero-based,
ordered by source first and then by the string. These are the indices
needed for the optimizers.

|Index|Source|Digits|
|--:|--:|:---|
|6|17|`11213112`|
|9|17|`11312112`|
|13|17|`31323132`|
|17|20|`12131123`|
|23|21|`21311231`|
|59|30|`13211312`|
|66|32|`32313231`|
|72|33|`23132313`|

For a budget of one the only optimal singletons are 66 and 72.
For $k=2,\ldots,6$ take the first $k$ entries of this list, choosing
one alternative when indicated.

$$
          23,\quad 9,\quad (6\ \text{or}\ 17),\quad 13,\quad 59,\quad 66 .
$$

Here is a proof requiring very few upper and lower comparisons. For
any set $R$ of indices, forbid every path **except** those indexed by $R$.
The resulting supremum is a lower bound for the supremum of any
system which does not prohibit any member of $R$. These bounds are
computed by keeping the reachable states with infinite continuations,
adding the two inward connectors, and reading greedily as in
[the proof for all lengths](series.md#the-digit-graph-and-exact-comparisons).
The highest pair is compared exactly by rational enclosures and
alternating order. For the lower bound it is enough to approximate a
backward infinite reading by paths from the roots.

* For one prohibition use the two sets
  $\{12,13,23,59,60,65,66,71,72\}$ and
  $\{5,9,47,51,56,61,66,72\}$. In each case the lower bound
  exceeds the value obtained by banning 66. Hence we must hit
  both, leaving only 66 and 72. The two give the same pair of
  extreme fractions up to ordering.
* For $k\ge2$ take as $R$ each of the first $k$ entries of the
  list above, with the alternative entry interpreted as the
  two-element set $\{6,17\}$. Each lower bound is strictly
  greater than the value achieved by the first $k$ entries
  choosing 6 when applicable. Thus we have to meet all $k$
  disjoint sets. All remaining possibilities are evaluated
  and give the same optimum.
* The value for six has exactly the two fractions giving $B_8$,
  so no more prohibitions of this kind can improve it.

All the upper and lower comparisons, including the narrowly
separated fifth and sixth optima, are stored in [eight.json](eight.json).
For clarity, the first test for $k=2$ allows only 23 out of the
73 eight-digit paths. It gives a supremum above $4.31135005531$.
Allowing only 9 gives a supremum above $4.31135005542$.
Both exceed $H_2$ even with all the other 72 paths excluded.

## Now allow arbitrary contexts

Take any active eight-digit subpath of each proposed prohibition.
Forbidding just these subpaths makes the condition stronger. Thus the
optimum cannot be lower than it was in the eight-digit problem, and
the same optimum is attained. At an optimum every such choice must
give one of the eight-digit minimizers. In particular every prohibition
is needed, the chosen subpaths are distinct, and none is vacuous.
This follows also from $H_{k-1}>H_k$ for $1\le k\le6$.

The following table gives the longest paths used to describe **all**
optimal sets, including their starting states. In a row take the
entire displayed path or any contiguous subpath containing the named
index, keeping the actual ordinary state at its new starting point.
For a row with two possible indices the subpath must contain at least
one. The choice in every row can be made independently.

|Budget|Required index or alternative|Source|Longest string|
|:---|:---|--:|:---|
|1|66 or 72|32|`323132313`|
|2–6|23|21|`21311231`|
|2–6|9|17|`11312112`|
|3–6|6 or 17|17|`1121311232`|
|4–5|13|17|`31323132`|
|6|13|30|`231323132`|
|5–6|59|30|`132113122112131123231323133`|
|6|66|30|`2313231333132313231`|

For instance the five options for the third path are
$(17,11213112),(17,112131123),(17,1121311232),
(20,12131123),(20,121311232)$.
Each longer option has to contain one of the two allowed subpaths
at the indicated starting state.

**Sufficiency.** Forbid the longest displayed path in every required
row. [Direct evaluation](contexts.py) gives the very same pair of
fractions as for $H_k$. Forbidding any of the indicated subpaths
can only lower the supremum, which already equals the minimum.
This proves sufficiency and the existence of a greatest allowed
language among optimizers.

**Necessity.** Choose an eight-digit minimizer by shortening as above.
Focus on one of its indices and keep the other $k-1$ paths shortened.
The chosen index has a unique occurrence with its prescribed state
in the corresponding longest path. Suppose its original left extension
goes outside this path. Keep only the left extension through the
**first** differing incoming edge or the first step beyond the
beginning. Omit the right extension. Do the symmetric test separately
for the right extension. The shortened offending condition makes
the resulting cap a lower bound for the proposed cap. Enumerate every
such incoming edge with its source, or every such outgoing digit,
including nonactive edges. For each test find a reachable 3-edge
with two compatible continuations giving a sum strictly above $H_k$.
An unattained supremum strictly above the threshold also suffices.
This proves that neither side of the original path can go outside
the display. The [checks](contexts.json) total 640 across the six
budgets. All inequalities are established with rational endpoints.
The smallest certified margin exceeds $2.99\cdot10^{-33}$.

The counts of distinct prohibitions in a row are respectively
$3$ for the one-path case and $1,1,5,1,20$ through budget five.
At budget six the counts are $1,1,5,2,20,12$. This gives the
counts in the [summary](README.md). If every digit of every
prohibition must itself be active but length can vary, the counts
at budgets one through six are $3,1,3,3,3,3$.

## Recovering the old rules

[The inclusion check](reduction.py) follows each of the 21
ordinary-source choices in the eleven-rule system. Each forbidden
path contains index 9 or index 23 with the correct originating
state, as listed in [the record](reduction.json). Thus these two
paths imply all the earlier prohibitions. The checker also compares
the reachable state pairs from both roots with and without the old
rules, for the two and three longest-path choices.

The digit entering 17 is always 2. Its possible ordinary predecessors
are $8,11,13,22,27,30,31,33$. The digit entering 21 is always
1 with possible predecessors $7,18,19,20$. Neither state is a root.
So we can also test these paths after a specified preceding digit
without losing the first occurrence. Equivalence with this version
is checked on 47 state pairs for the two-path case and 54 for three
paths. These observations concern the language. The number of
alarms or ranks needed to prove a cover can depend on which equivalent
list is used.
