# A verified extension to 4.468395306

**Theorem.** $[4.468395306,4.47197]\subset L_3\cap M_3$.
This meets the earlier included interval at $4.47197$ and
extends its left bound by $0.003574694$. It does not determine
the left endpoint of the full component. Combined with the
previous extension and the [exact right endpoint](../2026-11-23-right-of-452/README.md),
the connected inclusion now reaches from $4.468395306$ to $\alpha$.

## Two forbidden words and a sharp background maximum

Use ternary outward tails avoiding `313` and `312131213`.
The fixed complete marked core may contain an exceptional word
across its central 3; the bans apply independently to each arm.
The legal bulk maximum is $40\sqrt{903}/269 =
4.468395301506831016\ldots$, attained on the orbit with period
`3121213121`. Both marked phases at digit 3 have the same Perron
value. The two exact replays first bound the largest tail after
each prefix by the greedy alternating continued-fraction order
in its actual suffix state. Values outside the two winning
ordered collars (one is the reversal of the other) are strictly
below the proposed maximum. Then they evaluate the extremal
tails by the quadratic field and, independently, by the trace
and continuant of the periodic orbit.

For each physical root, check that all noncentral heights
are at most the left endpoint of its adopted band. At a far
position its radius-$R$ window is fully in a legal arm. The
hybrid audit either pads this window with 2s and uses the exact
background bound plus the uniform two-tail error $2/F_{R+1}^2$,
or checks the legal radius-14 windows directly against the
common rational threshold $4.468395306$. Padding creates no
forbidden word: both forbidden words begin and end with 3.
The near positions are checked in the actual exceptional
fixed core and for all adjoining legal continuations; the
unknown extremes are evaluated by suffix-state rational bounds.
A separate raw reciprocal audit with radius 14 corroborates
the smallest required bound for each of the 29 distinct roots
up to reversal.

## Closed successor cover and concrete graft

The [elementary successor-band method](../2026-11-26-atomic-floor/README.md)
was transferred to this shorter palindrome. In a possible child
ratio bin, unite the adopted elementary bands before intersecting
over all possible child bins. The 1,547 additional non-spine
balanced moves have total length at most seven and continuant
denominator ratio at most $3/2$; all actual endpoint, shape and
ratio conditions are still tested. Here there are 30 one-sided
states, 900 ordered geometries, 13,253 offered pairs and 32
elementary types. All **6,545,435** adopted rows of the frozen
mask are checked independently with exact outward arithmetic.
The deterministically regenerated graph and the frozen mask
are verified by SHA-256. The semantic auditor binds the graph
to actual legal tails, derivative scaling and exact aliases.

The 103 concrete bands in `chain.json` have inward rational
endpoints. The root auditor binds each physical prefix shape
and derivative ratio to its actual accepted table row and
checks strict consecutive joins. Each fixed target can
descend through children with the same value and increasing
total length. The bounded positive derivative-ratio range
forces both prefixes to grow, so their diameters shrink to
zero. The all-position guards give Markov membership. For
Lagrange membership take longer copies of the same marked
core and its chosen tails, and concatenate them with growing
all-2 separators. Such seams do not create the forbidden
words. Far and near guards persist, up to errors vanishing
with copy length; the marked heights converge to the target.
This constructs a ternary Lagrange realization.

The search ran deletion rounds using cached exact anchor
comparisons and connected overlap witnesses. That search is
not a proof premise. The independent replay rebuilds each
cover from the admitted rows using the direct rational
auditor, without the search cache. This is a computer-assisted
analytic proof, not an end-to-end Lean formalization.

## Reproduce

From the repository root with the pinned upstream submodule:

    bash research/2026-11-27-nine-floor/verify.sh
    bash research/2026-11-27-nine-floor/verify.sh --raw-guard

The second also checks each root with the raw reciprocal
window audit. The full run re-enumerates transition semantics,
checks exact root joins and all-position caps, and checks all
900 geometries in six count-validated shards. The report, data
hashes and rational chain are archived with the proof.

A [shorter physical graft using eight contiguous runs](grouped/README.md)
proves the same inclusion on this exact frozen mask.
