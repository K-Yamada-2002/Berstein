# Four-word height guard without a rank-conditioned graph

2026-12-25 JST. This is a conditional height theorem for the fixed Hazel
chart and the four marked paths in the draft [PR #127](https://github.com/K-Yamada-2002/Berstein/pull/127),
pinned to `971a7eadc8f2f807ddc4b129a3702bfc1c98f720`.
**It does not verify the draft's rank table, local substitutions, or interval.**

Let the two outward arms start after the fixed entry words 111111 and
1231, respectively. They follow the ordinary 34-state Hazel chart.
The marked digit edges are precisely the ordinary-state masks from
`branch/branch.cpp` in the pinned draft. Require that neither arm
contains any of these four entirely marked paths with the stated initial
state:

| state | word |
|---:|---|
|17|11213112313|
|17|11312112313|
|32|32113121123|
|32|321121311231|

Then the noncentral height of every such pair of arms is at most
$$
B_* = \frac{8311159988035657-339714260\sqrt{10}}{1927537420105401}
=4.31180159050316831821968747397541338254\ldots.
$$
This value is the exact maximum in the enlarged finite-history model,
which imposes **no rank budget and no length bound on marked runs**.
An extremal pair of outward tails at a noncentral 3 is
$$
[0;12112312131133,\overline{1323}],\qquad
[0;112312131133132313231323,\overline{1323}]
$$
where the displayed strings denote successive individual digits. The
maximum is their sum plus 3; there is also the reversed extremal pair.
The expression for the periodic tail follows from its unimodular
matrix and positive fixed point. Evaluating these two finite prefixes
gives the stated quadratic number.

The associated height bound is slightly weaker than #127's
rank-conditioned numerical upper bound, but still suffices:
$$
 B_* + 2\,2^{-79} < 4.31180159050316831821970.
$$
The strict remaining margin is greater than 9.2173e-24. Consequently
the height part of the four-word proof needs neither the original 4,613
vertex rank-dependent automaton nor its rank-conditioned landing data.
It suffices to forbid the four paths and check the following 687-state
automaton. The rank and landing conditions may still be essential for
**realizing** the arms, forcing departures to select splice cuts, and
verifying the actual marked-path avoidance via local substitutions.
This result is not a gap of either classical spectrum and does not
identify the true left endpoint of a component.

## Proof and independent check

1. Regenerate the ordinary chart using its original exact data generator
   and pin the full chart SHA-256. Its ordinary states, active masks and
   entry states are checked; no rank file or accepted row table is read.
2. Keep the usual state and the last at most 11 consecutive marked
   digits **together with their source states**. On a marked transition,
   reject if a forbidden word has just ended at the specified source
   state, then truncate the history. Nonmarked transitions reset it.
   This deterministic finite automaton accepts every arm with the stated
   four path exclusions, by induction on its prefix. It has 687 vertices
   and 1,814 edges. Early pruning differs from the original graph's
   construction followed by deletion.
3. Use disjoint forward and reversed copies of this graph for the
   outward and inward tails. At reversed root states 1 and 32 add,
   respectively, the strings 11111131231 and 13213111111 followed by the
   other outward arm. This models a finite inward path all the way
   through the central block. A more general infinite reversed path
   merely enlarges the possibilities. Remove vertices not admitting
   infinite continuations. Starting from [0,1], 150 interval iterations
   bound the possible tail values at all remaining vertices: an edge
   with digit d applies x -> 1/(d+x), with exact outward integer
   rounding at denominator 10^80. For every viable 3-edge sum its
   inward and outward upper endpoints with 3. Digits 1 and 2 are below
   4. The noncentral fixed-entry 3 is separately bounded by
   4.1341247889004211387065262367288168 using its two reversed/forward
   prefix words, respecting their odd parity.
4. To recover the exact maximal value, choose the alternating
   lexicographically extremal digit at each step, maintaining the set
   of all compatible live graph vertices. The set and parity eventually
   repeat; the periodic digit string has an infinite path by finite
   branching. This gives exact extremal tails (continued-fraction
   order alternates, and the digit cylinders are disjoint for digits
   1..3 with strictly positive tails). Rational continuant enclosures
   of their first 180 digits identify the candidate above. Of the 350
   viable 3-edges, all except the two tied maxima have a strict smaller
   upper bound (or smaller extremum after exact tail enclosure).
   The two tied values are evaluated by exact rational arithmetic in
   Q(sqrt(10)), using the periodic matrix discriminant. In particular
   the result is not an extrapolation of the interval iterations.
5. All 34 ordinary states also admit a legal padding word of length at
   most four to the all-2 state 16, whose 2-edge is not monitored. At a
   cut after a nonmarked transition the new history is empty; these
   short pads followed by all 2 cannot complete any of the four words.
   The already-required arbitrarily distant nonmarked cuts and the
   central-root concatenation construction thus retain the original
   margin for 80-digit agreement. This checks the height and padding
   obligations; it does not independently prove that every target has
   a rank-and-substitution realization, nor that such cuts exist for
   every arm accepted by the enlarged graph.

## Reproduction

From the repository root (Python 3.10+, asserts enabled, standard library):

    python3 -BS research/2026-12-25-unranked-four-guard/check.py | diff -u research/2026-12-25-unranked-four-guard/check.json -

The ordinary chart, source-state digits and four words are fixed in the
preceding proof. The check deliberately never reads the unmerged rank
file or any claimed local-substitution receipt. The result therefore
can be used independently as a smaller guard in Lean once the four
state-aware path exclusions for actual realizations have been proved.
