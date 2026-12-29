# Entrances and the attainable ceiling

Use $F_d(x)=1/(d+x)$ and compose digits in written order.
Write $K_i$ for the continuations from ordinary Hazel state $i$.
A fixed word $w$ on either side is written from the central 3
outwards. The states after the two words are $i,j$.
The quantity in the table is
$$
        3+a F_w(K_i)+b F_v(K_j).
$$
Here $a,b$ are independent positive multipliers. They revert to 1
when taking actual Perron heights. On each side start checking the
extra bans after the fixed word, with no pending restrictions.

## Reading the old table

[entrances.py](entrances.py) calls
[the original reader](../2026-12-20-width/verify.py) through
[the pinned chart and rows](../2026-12-20-width/departure.py).
It checks the ordinary transition table, state, shape, integer
continuant and orientation for each word. The subsequent computation
uses only the rounded chart endpoints. For the larger side write
$m,M$ for the lower and upper endpoints before adding the other
side, and $l,L$ for those on the smaller side. These four quantities
are enclosed separately. The interval for the ratio uses the two
opposite choices of endpoints and factors $1\pm10^{-7}$. It lies
in one bin and below 1. This checks both the bin and the ordering
throughout the perturbation.

A run $[r,s)$ of cell indices corresponds to coordinates from
$r/208$ to $s/208$, with $(r,s)$ replaced by $(208-s,208-r)$
if the larger side is decreasing. At coordinate $t$ the value is
$$
       3+a((1-t)m+tM)+b((1-t)l+tL)
$$
after sorting the sides and multipliers together.
At the left end use all four upper bounds and both larger multipliers,
at the right end the opposite choices. The resulting common interval
is rounded inwards again for [the output](entrances.json).
Checking the runs in order gives the claimed overlap. All the rows
have two states with no active outgoing edges. The original ranks
require no special condition there. The test excludes whole rows
that contain any of the old deletions, the edited cuts or the
reservation. Since each of the final cuts of the
[eleven-rule proof](../2026-12-29-reserved/argument.md) is old or
in a reserved cell, none occurs in these rows either.

For the seven histories of the earlier replacement method,
`partial` traces all incoming edges back from 8 and 27 until
it hits a listed history. The only states where an unfinished
backward search could meet the entrance are $4,5,7,8,27$.
No new stem ends at one of them. This is only a check on this
classification, separate from the full backstep analysis.

## Why the same pasts work for every active length

Keep the original eleven rules on the arms. We can also drop any
of them in this paragraph. Additional banned paths are specified by
an ordinary state and a string of digits. Suppose every digit
of such a path is active in its ordinary state. Allow arbitrarily
many such paths and lengths. The active masks are verified against
the original rank record by
[reader.py](../2026-12-29-paths/reader.py).

Take as reference the height supremum $D$ **arbitrarily far from
the beginning of an arm starting at 16**. Equivalently take the
maximum at the origin over limits of such paths shifted by
distances tending to infinity. The latter formulation uses
compactness of the path space and continuity of continued
fractions. Twos can be repeated at 16.

For any of the eight states used in the new entrances we have two
words which run there from 16 using only inactive edges.
In [the record](entrances.json) they are listed **inward**.
For either oriented pair $(w,v)$ ending on the $w$ side at $i$,
write them $u_i^-,u_i^+$. Put $J=[1/4,4/5]$, containing all ternary tails.
The rational inequalities checked in `past` and `check` are
$$
   \max F_{u_i^-}(J) <
   \min F_{w^{\rm rev}3v}(J) \le \max F_{w^{\rm rev}3v}(J) <
   \min F_{u_i^+}(J).
$$

Replace the inward tail at the end of $w$ by either witness preceded,
in outward order, by arbitrarily many twos. Every continuation
originally allowed from $i$ is still legal. Indeed the added path
has no active edge, and a ban consisting entirely of active edges
cannot start there. For the eleven earlier rules the only extra
possibility is a one-digit activation immediately before the
active part. Such an activation ends at 17 or 21, whereas $i$ has
no active edges. These facts are checked in `minimum.resets`.
Thus no unfinished rule crosses the join.

At any edge of the actual arm the intervening digits act on this
inward tail by a monotone fractional linear map, possibly decreasing.
The real inward value lies between the two comparison values at
every such edge. The outward value has not changed. Taking limits
shows that the height is at most $D$. Inside the fixed words the
separate test `ceilings.fixed` checks all noncentral threes using
$J$ on both outside tails. Its upper bound is $28983/6776$.
Digits 1 and 2 always give heights at most $2+8/5$.

Every new starting state also has an inactive path back to 16,
and every such path ends with no duties. Hence each arm alone
can simulate arbitrarily remote blocks from 16. Moreover $D\ge C_1>
4.30187$ by taking **all** active edges away and applying the first
case below. Therefore $D$ is exactly the supremum off the central 3
for each entrance, independently of the other entrances.
This argument does not require that the comparison words can be
reached by a replacement in a cover proof.

<a id="lower"></a>
## Lower bounds even with arbitrary contexts

For the optimization let all eleven rules be present. A competitor
may have a longer word surrounding a consecutive run of $k$ active
edges. Require at least one starting state other than 25 or 28 on
one arm, with no initial duties. This includes all 49 pairs, both
original states and any entrance with an inactive path to 16.
This last condition is checked for all 32 other states.
For $k\ge2$ even 25 and 28 work, by their single forced digit
followed by an inactive path from 26 or 29. That first active digit
does not start one of the old eleven rules. We make no analogous
claim about arbitrary surrounding words and a pair of these two
exceptional states for $k=1$.

Strengthen each additional prohibition to one chosen $k$-digit
active subpath, remembering the ordinary state there. Stronger
systems admit fewer continuations. In a stronger system the path
to 16 just described always works and no pending duty remains
there. So its remote supremum is a lower bound for the original
competitor regardless of its stems. Only words which already
occur need count. There are finitely many choices.
For the other direction the 49 entrances achieve exactly the
remote supremum for these $k$-digit restrictions by the previous
section. In particular a minimum exists and is the same if one
allows the surrounding context. We count minimizers only for
the $k$-digit choices.

To see that the finite vocabulary suffices, follow the ordinary
graph with its full buffer of incomplete rules. From 16 one can
reach 1 and 32 without active edges by `1111` and `331`, and the
reverse reachability follows from the reset check. Thus one can
generate from 1 and 32 as in [eight.py](../2026-12-29-paths/eight.py).
A new purely active path cannot be partly read at either of these
two joins from 16. The earlier eleven rules are also clear there.
Enumerate active paths of length $k$ starting at all reachable
buffer states, retaining ordinary state and digits. This includes
every relevant choice in the infinite continuation.

## Finite comparisons

[minimum.py](minimum.py) uses
[the earlier branching lists](../2026-12-29-short-paths/frontier.py)
for lengths at most seven. At length eight it interchanges the
obligations indexed 13 and 59. Every comparison is recomputed.

For a subset $R$ of the indexed paths, prohibit every path
**outside** $R$. An optimizer with no prohibition in $R$ has a
supremum at least that of this test. If this exceeds the proposed
optimum, $R$ must be hit. For every budget $p$ we use several such
rows. Taking one representative per row and deleting repetitions
exhausts the possibilities, because the minimum size of a hitting
set of size at most $p$ is checked to be $p$. Each candidate is
evaluated. The record gives the strict minimum margin of the
necessary tests above the proposed optimum. Entries `solutions`
are zero-based indices into `paths` for the same $k$.

The finite graphs are computed as in the
[short path proof](../2026-12-29-short-paths/proof.md) with no
connectors between the inward and outward copies. For each graph
`audit_graph` checks both directions of reachability to and from
16. Hence a finite block on any bi-infinite path can occur
arbitrarily far along a continuation, and any limit of remote
blocks is a bi-infinite path. At a 3-edge we may maximize the
inward and outward continued fractions independently.
[The greedy comparison](../2026-12-29-paths/reader.py)
keeps all surviving endpoints for the extremal digit at each
parity. Repetition of the set and parity gives eventual periods.
The test uses rational enclosures and compares the actual digit
sequences up to exchange of the arms when enclosures at the
maximum overlap. In particular the comparison of two different
eight-digit budgets that separate by less than $2\cdot10^{-18}$
does not rely on rounded output.

Finally the maximum with **all** active $k$-paths prohibited agrees
with the last value of each list. Larger budgets cannot improve it.
For budgets of two or more up to these last values we also repeat
the upper tests for every optimizer, with the eleven earlier
restrictions omitted. This last statement is not asserted for
budget one.

Each remote maximum is a Markov value because the maximum is
attained on a compact bi-infinite path space. It is a Lagrange
value by joining successively longer blocks around the maximizing
position in the same graph, using strong connectivity. Heights
throughout are bounded by this same maximum and the marked block
centers tend to it.

For **unbounded** budgets at any $k$ we again take the system with
all active $k$-paths prohibited. A longer prohibition cannot do
better, by the strengthening argument. The remote maximum is then
exactly [the previously computed $C_k$](../2026-12-29-short-paths/bulk.md).
The bracketing at the new entrances does not involve $k$, so no
finite cutoff on $k$ is needed here.

<a id="use"></a>
## Conditional passage to a spectral interval

For example let $R$ be an optimal pair of seven-digit bans.
Its remote bound $d=4.3107912460141399\ldots$ belongs to the
penultimate band. Suppose for every height in the part of the
last two bands needed from $d$ to $4.3115$ there is a realization
using the corresponding fixed words and infinite arms respecting
$R$. Then $[d,4.3115]\subset L_3\cap M_3$. The old eleven rules
may be omitted in this particular statement. The off-center
estimate already gives the Markov assertion. Truncate farther
and farther out on both sides, returning to 16 within four steps
and extending by twos. Every padded word obeys the same
off-center estimate. Concatenating in the original orientation
with separating runs of twos tending to infinity gives the
Lagrange assertion by continuity on growing windows, also at
equality. Overlap with the [eleven-rule interval](../2026-12-29-reserved/README.md)
would extend the connected span.

This premise is **open**. The actual Hazel table supplies the
bands with its original tails. The rank calculation for that
table does not enforce the new bans. Even a response strategy
valid at `111111` and `1231` might use the shape and denominator
of those words when a backstep reaches the root. To apply that
strategy here one must include the new rational shapes and
possible stopping cases, or prove that those cases are never
used. The comparison pasts above are not permission to change a
fixed digit.
