# R7: shorter outward restriction and exact transfer of unchanged rows

The certificate proves [4.373475935474, 4.37347684] in both ternary
spectra. It overlaps the verified component of 4.52. Its exact lower
bound is 4.373475935474, not the true component endpoint.

Replace the last #54 outward forbidden word `13121212131113121212121`
with its first 21 digits, `131212121311131212121`. The restriction
is stronger. Retain the fixed mark and prefixes `11133/12132`,
all original coordinates, knots, ratio bins and move labels. The
state projection maps each of the 136 new states to one of the 140
states at #54. It suppresses 206 old transitions on 10 sides.

## Verification split

The old input and independently verified bitmap are pinned from
[the third-outward certificate](../2026-12-06-r7-third-outward/).
The new adopted bitset is determined literally by a deletion delta
after pulling that bitset through the checked projection. Graph
semantics and the exact entry, guards and seams are checked
separately with the new bytes. The projected seed is not assumed
to be closed after transition removal.

For each retained elementary parent cell, the transfer checker verifies
that the parent was adopted in #54. It compares the complete inventory
of available child bands under the same coordinates, moves and directed
ratio-bin enclosures. A dropped move counts as a change only if it
supported a nonempty band before the change. For the other moves, the
common child bands are the intersection of adopted elementary bands
across the same range of ratio bins. If these intersections are
identical for every move, the parent's previous cover proof applies
to exactly the same intervals under the state projection. This
accounts for 8,564,972 selected rows. The other 2,487,354 rows receive
a fresh direct run of the unmodified independent stock verifier on the
final child mask, with exactly the changed rows supplied as the
parent probe. The two disjoint groups account for every selected
row; the transferred group is not described as a fresh stock replay.

The infinite nested-prefix and periodic-separator arguments then apply
as in #54. This interval is not a Lean result.

Run `bash research/2026-12-07-r7-prefix21/verify.sh`. The normal
path verifies the old pins, reconstructs both inputs and the new
mask, replays the analytic checks, obtains the exact row partition,
and checks every changed parent. To bypass transfer and directly check
all 11,052,326 adopted rows in the unmodified verifier, run
`FULL_REPLAY=1 bash research/2026-12-07-r7-prefix21/verify.sh`.
