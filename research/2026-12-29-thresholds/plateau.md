# Why longer one-sided tests do not help near 4.31

Use $b,c,q,T$ as in the [statement](README.md). A path includes its
states. Even when the digits do not determine the entire state history,
a word and its initial state determine the path. A test is the same
on every translate, and may reject an arbitrary set of the observed
one-sided paths. It applies only at the specified nine-edge occurrences.

## The two extreme sizes of the list

An ordinary vertex has both an infinite past and an infinite future.
At a 3-edge read the preceding three and following five digits, in
both cases away from the 3. Before extending to the left, we can
use the maximum of both complete arms. Before extending to the right,
we can fix the left prefix and again take the two maxima. Any test
strictly below 4.30 eliminates the entire case. In the remaining
cases take both extreme arms for the specified paths by alternating
greedy digits. After any prefix one keeps **all** vertices still
compatible with it, in the reversed graph on the left. Repetition of
a set of vertices and the parity gives eventually periodic expansions.
This checks 28 middle edges, 75 left choices and 8,919 pairs
including the last-level rejections. The 149 survivors have maximum
strictly larger than 4.30. For every non-survivor the upper bound
is strictly smaller than 4.30. There are finitely many possibilities,
so the margin at all non-survivors is uniform. At digits 1,2 use the
upper bound $2+2(4/5)$.

All the comparisons in [positions.py](positions.py) and
[plateau.py](plateau.py) use rational enclosures or equality of
the actual infinite digit strings, up to exchanging arms.
Here and below $F_w$ means prepending the digits of $w$ to the
fractional expansion of the argument. The exact arms for $b,c$
are given in `LOW,HIGH`. For a period with digit matrix
$(a,b';c',d)$ use the positive root of
$c'z^2+(d-a)z-b'=0$, then apply the preperiod. In these two cases
the radicals simplify to rational multiples of $\sqrt{10}$.
Each calculation of `exact` in the record is the rational part
and the coefficient of this radical.

## A way to change just one side

Use [Graph](../2026-12-29-passive/models.py) for all 149 sites.
On each transition retain the unfinished suffixes and also record
a hit when one or more sites end. Even on such a transition the
other suffixes are retained. Delete hits, then remove all edges
off bi-infinite paths. The 78 remaining vertices form one strong
component $G$ including the 2-loop. For each nine-edge word take
all pairs of vertices in $G$ at its ends where the reading with
hits enabled has a hit only on the last digit. There is at least
one pair per word, 325 pairs in total, with one common exit for
each word. This follows also from equal lengths of the site words.
The actual join is checked on the finite graph, including all
overlaps.

Thus any such entrance, together with an infinite past in $G$ at
that entrance, gives a graft on the left with **no earlier site**.
The corresponding statement holds for the right, with no later
site. Sites here mean even those in $T_{4.30}$. They are ordered by
their starting positions, equivalently by their ends. The nine-edge
word itself is unaltered. In particular a left graft leaves untouched
all tests at and after the site that examine only the site and its
future. A right graft works for tests of the past. A single occurrence
can be isolated by using both grafts.

In fact for each $t\ge q$, there is a largest set of paths for
arbitrary future-only tests with list $T$ and ceiling $t$. At a
site, with the observed future, impose the following requirement.
For **every** graft with no earlier $T$ site, check the heights
at that site and all later sites. Require them all to be at most
$t$. This is a condition on the observed ray. The graft argument
gives necessity for any allowed path. For sufficiency, consider
a particular site. If there is an earliest site, apply the condition
there with the actual past. Otherwise graft at sites arbitrarily
far before the chosen one. These grafts exist by the preceding
calculation. The interval of uncertainty at the chosen site tends
to zero, proving the inequality. Sites outside $T$ have height at
most $q$ already. The argument in reverse gives the version for
arbitrary past-only tests. This general construction can involve
infinitely many inequalities, even just on one ray.

## Finite reduction on the stated range

For all 149 words perform the following tree comparison, keeping a
fixed side exposed. At the root, and at all extensions of the exposed
side that still require a decision, try the following tests in order.

1. With the entire observed finite path fixed, maximize on both
   sides in the ordinary graph. If the sum including 3 is at most
   $b$, accept. This covers every word outside $T_q$, before
   any extension. The code checks the set of sources of all
   rejections is exactly $T_q$, of size 22.
2. On the hidden side choose the maximizing graft in $G$, using
   the vertices above. On the exposed side take the ordinary
   **minimum** after the observed finite path. If this gives at
   least $c$, the entire exposed cylinder must be absent even
   with arbitrary additional information from that side alone.
   Otherwise graft onto any admitted path in the cylinder.
   Its tests would still pass and it would exceed $t$.
3. If neither test settles the case and fewer than $k$ steps have
   been exposed, extend by every possible edge. For a past test
   this includes a choice of the predecessor even when the digit
   alone is the same.
4. If already at $k$, look for a single occurrence with the same
   observed path giving at least $c$. Use the maximizing graft and
   the largest completion through $G$ on the exposed side, with
   the given prefix. The code checks success whenever this case
   is reached. Such an occurrence forces the bounded test to reject
   that observed path, since no other test can reject this example.

Compute with $k=0,\ldots,4$. At $4$ there is no use of step 4.
Consequently all rejections for this last language are necessary
even with the entire exposed ray available. At shorter lengths the
necessity claims apply at that length. Sufficiency always follows
from step 1. The checks only use sites of $T_q$ for rejections and
avoid every site of $T_{4.30}$ on the grafted side. Thus all choices
of the intermediate set give the same conclusions.

The recorded bans `graft` and `single` correspond to steps 2 and 4.
The paths for a past test are recorded **in forward order**,
starting from the earliest observed vertex. Inspect the resulting
graphs again, taking the two independent maxima at every 3. The
extreme arms and the sizes of the graphs appear in [proof.json](proof.json).
For inclusion comparisons start from each live state of one graph
and the set of all live states over the same ordinary vertex of the
other. Propagate the first state and the second set on the same
digits until an empty set or exhaustion. Every finite word found
on a live path extends in both directions. Conversely, matching
every finite window gives a bi-infinite lift by compactness.
For example the last future language has a path from 33 reading
`2113121` which the last past language lacks. From 21 the word
`21311232` witnesses the reverse difference.

## Endpoints and realization

All ten finite models after reduction are strongly connected.
A maximum therefore gives a Markov value, since all shifted heights
obey the same bound. For the Lagrange value concatenate successively
longer centered pieces of a maximizing path, connecting them in
the same graph. Every height in a bi-infinite extension is bounded
as before. At the chosen centers the errors tend to zero by
uniform contraction. Discarding the initial infinite past also has
vanishing effect.

At $c$ take the two infinite arms for `HIGH`. The test `endpoint`
checks a bridge with just one occurrence even for the list of 149,
and loops at its two ends in $G$. It also verifies the reversed
pair and the same assertions at $b$. In the forward orientation
of `HIGH` the only site is `211312112` from 31. Its inward arm
is the maximum without restrictions, and the resulting exposed
ray is therefore safe for ceiling $c$ under the unrestricted
future rule. There are no later sites. With the two arms exchanged
the site is `121311233` from 18 and the same argument applies to
the past rule. Thus both largest sets strictly increase at $c$.
For $c\in L_3$ use bridges with the number of end periods tending
to infinity, connected in $G$. Only the bridge centers can exceed
4.30, and their heights tend to $c$. In the opposite direction
at $t<b$ the last languages cannot remain unchanged, since each
already attains $b$.

<a id="roots"></a>
## Starting the arms at the 49 entrances

These conclusions on the marked arms address sufficiency. They
do not require maximality under a new class of rooted tests.
[Rooted checks](rooted.py) read the
[49 pairs](../2026-12-29-entrances/roots.txt) with their previously
verified states. The largest separate bound at a fixed noncentral
3 is $28983/6776$.

For each language, start at every one of the eight ordinary roots
with empty memory. Remove vertices with no infinite future, keeping
transient states that have one. Double the graph by adding reversed
edges on a disjoint copy. For each ordered pair of stems $x,y$
join the reversed starting vertex on the $x$ side to the forward
one on the $y$ side by the word $\widetilde x\,3\,y$.
The maxima at the forward 3-edges give the bounds on the free
arms. There can be only one connector on an inward reading.
An infinite backward path without a connector gives a stationary
value. All stationary maxima can also be approached arbitrarily far
along a rooted arm since each root can reach 16 and the live
component is strongly connected. With a connector the corresponding
edge is actually reachable from that root. The choices on its two
sides are independent.

In [rooted.json](rooted.json) the empty-memory comparison works
in all future cases and at $k=0,1$ for past tests. It fails for past
tests at $k=2,3,4$. At 4, even taking only the fourth pair
`1121133` and `12112133` gives a height above 4.31001885.
For a sufficient correction, use the two pasts at each state from
[the bracketing argument](../2026-12-29-entrances/proof.md).
The test rereads both paths from 16, checks the strict bracketing
of the entire actual inward cylinder and takes the **union** of
their unfinished obligations. Then either artificial past, preceded
by infinitely many twos, can replace the inward tail, with the
outward digits unchanged. The projective map to any edge on the
arm is monotone, so the actual height is bounded by a stationary
one. The word `22` reaches clean state 16 under both sets of
obligations. At $k=4$ for the past rule, additionally forbid at
the beginning only

* `21311231` and `21121311233` from 0,
* `1121311231` from 31.

For the future rule the direct doubled computation already works.
No bracketing obligations need be added. These are height checks,
without an assertion on the set of attainable central sums.
