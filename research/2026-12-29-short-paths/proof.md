# Why these budgets are sharp

We use the notation of the [statement](README.md). The starting states
are ordinary Hazel states 1 and 32 after the two fixed stems. No new
ban starts within a stem. The active edges and the original eleven
restrictions are as in the [graph description](../2026-12-29-paths/series.md).
A word banned at an ordinary state is banned there for **every** value
of the extra memory. An admissible arm has infinitely many digits.

## Exact evaluation

Every noncentral 1 or 2 gives height below 4. For the fixed 3 in `1231`
the fractions begin with `213` and `1` respectively. They are at most
$4/11$ and $4/5$, since every infinite tail is between $1/4$ and $4/5$.
This gives a bound below 4.2. The two fixed stems have even length.
At the central 3 their continuations give height at least
$3+F_{111111}(1/4)+F_{1231}(1/4)>4.3102$,
where $F_d(x)=1/(d+x)$ and concatenation denotes composition.

Use the graph of active memories, keeping every unfinished banned
word. From the two roots keep the reachable vertices and prune any
vertex without an infinite future. These operations preserve the
rooted infinite words. With the eleven restrictions start from
[eight.build](../2026-12-29-paths/eight.py), and without them use
[bare](shortest.py). Neither root disappears in the tests.

For each remaining 3-edge we compute the largest fractions read
inward from its source and outward from its destination. Reverse
copies of the edges can transfer through the fixed stems and center
to the other arm exactly as in the [earlier proof](../2026-12-29-paths/series.md#the-digit-graph-and-exact-comparisons).
All intermediate states on the two fixed strings are fresh.
At even depth from zero use the least next digit and at odd depth the
greatest, retaining all endpoints for the chosen digit. A repeated set
and parity gives an eventual period. Every finite prefix extends to
a path. When the reversed path never reaches a fixed string, each
finite part still comes from some arm, by reachability. Thus the
computed number is a supremum and no larger one is possible.

The largest sum over these edges exceeds 4.2 in all evaluations.
Use 180-digit rational enclosures with an unrestricted tail.
Any overlap at the highest value requires exact agreement of both
infinite fractions up to exchange. That test compares the digits up
to the longer preperiod plus the product of the period lengths. This
is sufficient even when the two periods are presented differently.

## Necessary hits

Let $V_k$ be the list of possible active $k$-step paths in the original
eleven-rule graph, labeled only by ordinary source and digits.
For a subset $R$ of its indices, forbid every member outside $R$,
keeping the original eleven restrictions. The resulting supremum
is a **lower** bound for any system of $k$-step bans missing $R$.
For an intended upper bound $h$, if this lower bound exceeds $h$
then some ban must hit $R$.

[shortest.py](shortest.py) gives disjoint sets $R$ for the first
budget attaining $B_k$. Each lower test exceeds $B_k$. Every choice
of one ban from each set works even on the graph **without** the
original eleven restrictions. Indeed, that upper test gives the
same pair as the restriction on the run length in
[reader.special](../2026-12-29-paths/reader.py). Since any
$k$-step bans leave at least the fully restricted paths of the
eleven-rule graph, this gives equality.

For all the intermediate budgets use [frontier.py](frontier.py).
Given the displayed clauses choose a representative of each, discard
duplicates and sort. Keep just the sets of size at most $p$. Each
survivor has size exactly $p$. This accounts also for intersecting
clauses at $k=p=3$. Among these sets compute the least upper bound $h$
with the eleven restrictions imposed, checking ties exactly. The
[record](frontier.json) lists the minimizing sets and a rounded-down
margin from the upper enclosure of the optimum to the weakest of
the necessary lower bounds. Each margin is positive, so every
minimizer has been considered. The lower bounds exceed all enclosures
of the optimum as a real number, irrespective of which identical
continued fraction expression was used. For $p\ge2$ every minimizing
set gives the same cap even on its own. For $p=1$ every minimizing
set in the table has a strictly larger cap when used on its own.
This latter test does not optimize the separate single-ban problem
without the eleven rules.

For arbitrary context, a vacuous condition can be dropped and each
other ban shortened to any of its active $k$-step subpaths, with
the correct starting state. This only shrinks the allowed language.
Conversely $k$-step bans are allowed. Hence the numerical optima
coincide, and strict improvement from the previous budget forces
**every** such shortening of an optimum to be an optimum of full
size. Once the value $B_k$ has been reached no further such ban
can reduce it.

## All optimal pairs

The largest two paths for each case are in [twobans.py](twobans.py).
For $k=1,6,7$ the sets of possible $k$-step indices in the first
and second long path, combined in pairs, give exactly the optimum
list of the preceding test. Take any such pair. Hold one ban short.
At the designated occurrence of the other index in its long path,
extend leftwards just to the first incoming edge not prescribed,
including any step beyond the start. Test every such edge from all
34 ordinary states. Do the same to the right separately. The
enumeration uses the unique occurrence with the specified state,
not just the digits. The [526 tests](twobans.json) all give a
strictly larger supremum even with the eleven rules.

Thus neither side of a proposed optimal ban can leave the indicated
path. If it did, shortening to that first mismatch and the other
ban to its chosen index would contradict one of these strict tests.
For sufficiency, the two longest bans on their own attain the
optimum. Any two indicated subpaths impose at least as much,
and the necessary bound continues to hold. All edges of the long
paths are active. For $2\le k\le5$ apply the $k=1$ result with
the additional length condition, since the two longest paths
still qualify. In a path of length 5 the numbers of subpaths of
length at least $k$ are $15,10,6,3,1$ without coincidences of
source and digits. For length 6 in the second case one may take
either of the two length-six parts of the second word, or that
entire word. For length 7 only the displayed pair qualifies.

## Realizing the three numbers

For each pair use the two longest bans alone. In the live graph
the 2-loop is at 16, reachable from everywhere within four digits.
From 16 read `1111` and `331` to reach the two roots. Thus the graph
is strongly connected. The check with **neither fixed connector**
gives the same two fractions as in the rooted computation. The
sum of 3 and these two fractions is obtained on a two-sided path.
It is a Markov value there, since all other heights are bounded
by the same maximum. Repeating ever longer centered blocks joined
by allowed paths in the graph gives a sequence with this Lagrange
value, by uniform convergence of continued fractions in the window
length. This argument also works for the ordinary one-sided
definition, where deleting an initial infinite past changes
heights by quantities tending to zero.

The periods in [the record](twobans.json) are rotations of `1323`.
Solving the quadratic for each period and applying the prefix
matrices gives the listed coefficients in $\mathbb Q(\sqrt{10})$.
For the unrotated period $F_{1323}$ the matrix is
$\left(\begin{smallmatrix}7&24\\9&31\end{smallmatrix}\right)$,
giving $(-4+2\sqrt{10})/3$ for its fixed point.
The arithmetic uses [the quadratic implementation](../2026-12-28-grouped/grouped.py)
and an independent enclosure check by squaring with the negative
sign of the radical coefficient.
