# A one-direction extension of the R7 interval

This certificate gives
[
   [4.37347670336, 4.37347684] subset L_3cap M_3.
]
It overlaps the earlier R7 inclusion starting at
(14sqrt{53295}/739=4.3734768351665217ldots).
This extends the verified range of the component containing 4.52
by about (1.3181cdot10^{-7}). The true left endpoint is not known.

## Language and finite cover

At the marked digit 3 take outward prefixes `11133 / 12132`.
Keep the seven R7 forbidden words
`1313, 21312, 311131213, 312131113, 3131, 131212131, 3121213`.
Also forbid **`13111312121213` in each arm in its outward order**.
Do not impose the additional word in the same chronological direction
on both arms, and do not impose it across the marked 3.

The new word is a phase of the former extremal itinerary; its
reflection is not additionally forbidden within an outward arm.
The split suffix product identifies exactly those old R7 move labels
that are still permitted. Both are checked: the state-product
construction and an independent rebuild of all live suffix contexts
and extension destinations. The old six-word atlas supplies the
numerical labels, and the real map, anchor coordinates, shape and ratio
grid and interval comparison lemmas are unchanged. The 82-state atlas
has 6,724 geometries. The immutable bitmap has 4,167,714 adopted rows.
The exact physical entry is g3389, bin −3, type 15, covering the whole
rational target. The stock checker validates the child chains for
every adopted row; no exploratory search outcome is read by the
checker.

In the usual recursive realization, a row containing the target
gives a nonempty legal extension of at least one side and an adopted
child row containing the same target. The certified bounded ratio
and continued-fraction denominators imply both side lengths tend
to infinity. The child-to-parent interval interpretation uses the
old atlas's labels, which are cylinder coordinates, not assertions
that these endpoint tails obey the new word. Each interval is inside
the corresponding *old* convex cylinder sum, so its diameter goes
to zero with the prefixes. The resulting two infinite digit strings
are legal in the new language, and their marked value is the target.
This is the same nested-prefix implication as in the R7 proof; only
the admissible transitions and fixed mask change.

## All-position guard and passage to L

Two exact radius-25 finite-window checks, with different arithmetic
and branching, bound every competing local height by 4.37347670336.
The bulk test uses the outward restriction; its reflection is valid
because the two tails enter the local height symmetrically. Positions
within radius 25 of the mark are checked in the actual rooted word.
In a window crossing the marked 3, test each arm only in its own
outward direction and impose no cross-mark rule. Outside each window
use the unrestricted ternary tail bracket ([1/4,4/5]); in particular
no inward infinite tail is assumed to remain in the same language.
The local heights centered at 1 and 2 are bounded by (18/5).
The marked 3 therefore realizes the Markov value.

For the one-sided construction, truncate longer and longer pieces
about the marked index and concatenate them. Pad each arm outward
with its checked legal suffix pad; then put at least 64 copies of 2
between consecutive pieces. The pad is verified for every possible
terminal suffix context, and every banned word has a non-2 digit.
Thus either arm plus its pad and an arbitrarily long 2-tail is legal
in the requisite outward direction. A radius-25 window between marks
cannot see both sides of a 64-digit separator. It is inside one
legally extended directional zone, its reflection, or the all-2
region. Along the marks, the local values converge to the selected
target. At bounded displacement from a mark they converge to the
rooted local bounds, and at diverging displacement the uniform
finite bulk guard applies. The limsup is the selected target.

Reproduce with `bash research/2026-12-06-r7-outward/verify.sh`.
`--local-only` skips the full stock successor replay. This is an
independently checked computer-assisted interval, **not** an additional
Lean theorem. In particular, the earlier Lean proof for the unmodified
R7 verifier does not by itself certify this bitmap or the new guard.

The one-direction rule is a genuine language difference. In the
explicit eventual-2 witness in `asymmetric-witness.json`, the left
outward arm contains the *reverse* of the extra word after 28 twos,
while neither arm contains the extra word itself. Its marked height
is between 4.37347677057858 and 4.37347677057860. Symmetrizing the
additional rule would reject this witness, not necessarily its
height or every other witness.
