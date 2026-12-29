# Why the high positions separate

Use the two nine-digit paths in [the statement](README.md), with
source $i$ and label $z_i$. A trigger is a traversal of such a path.
The exit label $e$ is the next digit. Number the nine digits starting
at zero, so the mark has index 3. A directed path includes the
ordinary states, even if two paths have identical labels.

## Exhaustive upper bound

Take the ordinary 34-vertex graph with all digits and also take its
double with the reversed copy joined to the forward copy by the
two connectors. The extra paths in the double take into account
the old marked center between the fixed words `111111` and `1231`.
At the only noncentral 3 in those words the height is below 4.2,
by enclosing both free tails in $J=[1/4,4/5]$. For digits 1 and
2 it is at most 3.6. A mark on either free arm reads inward in the
reversed copy and outward in the forward copy. Enlarging the set
of paths in the double can only increase our upper bounds.

Let $P$ be the pair $[0;121123,\overline{1323}]$,
$[0;112323,\overline{1323}]$. Their sum plus 3 equals $D$ by
the fixed point equation for the repeated block.
In each graph, maximize the height at every 3-edge, keeping only
possible strict exceedances of $D$. Then do the same with three
more digits fixed inward, and finally six outward. Out of 28 edge
tests, 38 past tests and 5,554 final tests, the only final tests
exceeding $D$ are precisely the **24** conditions in the first
table. Each is found once and has the same maximizing pair in both
graphs. In particular no high mark was attributed to a trigger
starting inside the fixed part of an arm. The inward test starts on
the reversed copy and must end on that copy after three steps,
with the state at the start of the full nine-digit trigger verified
by [exits.find](exits.py). Every possible height above $D$ is
therefore controlled by the listed triggers at their marks.

For each maximization the next digit is chosen by alternating
order, advancing the whole set of available states with that digit.
Each finite prefix extends, and the pair consisting of this set
and the parity eventually repeats. The tests use outward rational
bounds. When a comparison with $D$ does not separate, the exact
pair of arms agrees with $P$ up to exchange. Equalities of the
other tabulated values are likewise verified by comparing both
infinite digit strings, and inequalities by disjoint enclosures.

## Realization with one occurrence

In [exits.join](exits.py), retain a memory of all unfinished
ten-digit words (activation plus exit) in the ordinary graph.
For the test with the earlier [eleven rules](../2026-12-28-run/README.md),
also keep all their unfinished words. [The path reader](../2026-12-29-passive/models.py)
can report a completion and keep updating all other pending words,
even across such a completion. For legal extensions from both
directions take the strong component through the repeated 2.
The empty-memory state 16 lies in it.

For each high pair of maximizing arms write them as $x\overline p$
and $y\overline r$ (digits read from the new peak). Test a loop
$p^{\rm rev}$ on the left and $r$ on the right, with the following
bridge read from left to right between their basepoints:

$$
 (x p^{18})^{\rm rev}\,3\,y r^{18}.
$$

The only completion is the selected one, with the correct ordinary
source at offset $-3$ from the mark. With the eleven rules in
force, exclude simultaneous completions of their words at that
position too, and independently check the same infinite arms
with the indicated exit permitted. For the baseline pair $P$
there is no completion at all. The two loops can be repeated
arbitrarily often, as the vertices include the memory.

The older rules themselves exclude precisely the last 14 exits
of the list among the 36 possible ones. This follows by reading
each ten-digit word from every possible live state with its source,
in the older graph. For all the other high exits the simultaneous
loop tests above succeed. The exclusion test also applies on the
old rooted arms. The two empty initial states belong to the same
component, and a finite path admitting infinite continuation from
there is included in the stationary test.

This proves the lower bounds on the maximum over all positions,
including the case in which every high exit is forbidden. For the
limsup, concatenate the bridge with increasing numbers of repeats
on both sides and intervening paths through 16 in the low component.
The upper bound holds throughout, and the central heights of the
bridges converge to the listed value. Thus all 17 levels occur in
$L_3\cap M_3$, with the asserted realization on each restricted
graph. This proves the maximum rule for arbitrary subsets of the
36 exits.

For a supremum on the original arms, the same construction is
possible arbitrarily far from either starting state. Use `22` from
1 or 32 to reach 16, then enter the loop along the low component.
The available inward digit at the beginning need only approximate
the periodic past, since the chosen height converges as the
number of left periods increases. This argument about the
supremum does not require every supremum to be attained at a
finite distance on a rooted arm.

<a id="one"></a>
## A one-sided rule of arbitrary length

For each trigger $i$, split $z_i$ into a length-three word $u$,
the mark 3, and the remaining five digits $v$. At the mark write
the two fractions $x,y$ in the inward and outward directions.
They start with $u^{\rm rev},v$, respectively. Write $A_i,B_i$
for their respective maxima with no restrictions outside $z_i$
in the ordinary stationary graph. The contributions for individual
exits are computed with $e$ fixed in the outward maximum.
Let $t\ge D$.

Consider first an arbitrary rule that tests, at each occurrence
of the trigger, $i,z_i$ and the full infinite path **after** it.
It need not have finite memory. No other bans may be added in
this assertion. The largest shift-invariant path set obtainable
by such tests with every height at most $t$ is given by

$$
                  3+A_i+y\le t
$$

at every trigger. Sufficiency follows from the exhaustive test.
For necessity, suppose an allowed path has $3+A_i+y>t$ at a
trigger. This source has a high exit in our table. The isolated
realization of an exit with the maximal inward tail at $i$
supplies an infinite past with $x=A_i$ and with **no trigger
starting earlier**. Graft it onto the unaltered path starting
at $i$. Every earlier trigger, even one overlapping the start,
would be completed before the end of $z_i$, which is unchanged.
So none has been introduced. At the chosen and all later
triggers the tested future is exactly the old one. The grafted
path is allowed but now has height $>t$. This proves necessity.
The argument is about the allowed paths, with no requirement that
two descriptions forbid the same redundant words.

For a rule that tests only the past **before** $z_i$ together
with $i,z_i$, use $3+x+B_i\le t$ instead. When it fails,
choose the maximizing outgoing ray at that trigger, preserving
the given path through the end of $z_i$. The isolated witness
shows that no later trigger starts. All earlier tests, including
any overlapping ones, are unchanged. The maximizing ray is
verified in [filter_right.pasts](filter_right.py).

At $t=D$ both tests have finite descriptions. Split the variable
side by the next edge as long as both outcomes remain possible.
For a whole safe branch its upper value is at most $D$. For
a forbidden branch its lower value is strictly larger. The
one-sided opposite tail remains fixed at its maximum in these
comparisons. The forward tree ends by depth six, with 30 bad
and 26 good leaves. The backward tree ends by depth two.
For the 30 bad leaves compute the actual minima as well,
now minimizing both tails. Eighteen exceed $D$. For each of
the other twelve a loop test as above realizes the minimum at
the specified trigger with no other trigger. This gives examples
in the actual sublevel set.

The forward rule also gives the exact noncentral supremum
on the two original rooted arms. [The graph check](filter_right.py)
recomputes this upper bound directly in the double of the new graph,
with the same pair $P$ at the maximum. It checks paths back to 16
from **every reachable state**. The lower bound uses the same
baseline loops with no triggers. The same checks work for the
24-exit list. Codes in which all three exits are prohibited are
implemented there by forbidding the corresponding trigger.
The two strict inclusions in the statement use paths from state
7 reading `1213112311` and from state 8 reading `2113121121`,
respectively, with extensions in the larger graph through the
component of 16.

For the [49 newer entrances](../2026-12-29-entrances/proof.md)
the same upper bounds and suprema apply to the rules testing
exits or the entire future. The inactive comparison paths create
no trigger across the join, since the opening digit of each
trigger leads to 17 or 21 and is followed by an active edge.
The states of the new entrances have no active outgoing edges.
Thus the bracketing argument applies to an unchanged continuation.
The reverse direction uses the inactive returns to 16 followed
by the trigger-free past in the realization. The fixed digits
were already bounded there. No central interval claim is used.
