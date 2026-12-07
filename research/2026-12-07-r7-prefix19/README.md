# A left extension at the 4.52 component

The following **exact rational interval** is in both ternary spectra:
`[4.373473241263, 4.37347684]`. It overlaps the verified #56 interval
and joins the same component as 4.52. The lower bound is **not** the true
component endpoint. This is not a Lean claim.

Replace the 20-symbol outward ban by the shorter prefix `1312121213111312121`. The fixed marked digit and its outward roots `11133/12132`,
the atlas coordinates, knots and move labels stay unchanged. The exact
physical entry uses 1 chart group(s) on the final mask.
The Python and JavaScript guard checks independently bound all unmarked
locations, including those near the marked root. The two finite-context
separator checks validate the infinite Lagrange approximation argument.
The mark is not assumed to obey the outward language across the seam.

## Certificate and independent checks

The transitioned state map projects the new graph to the immutable
[#56 graph](../2026-12-07-r7-prefix20/). We use the old adopted bitmap
only as a starting point, not as proof of closure after removing moves.
The final mask differs from the projected one by the sorted deletion
list in `bitmap/`. Its endpoints, graph semantics and sizes are checked
independently. Clearing a necessary selected entry bit is rejected.

For 5,683,465 retained parent rows the complete collection of
available child bands is unchanged under the state map; the mathematical
cover from the independently verified previous graph transfers exactly.
All other 4,677,241 retained parent rows passed an independent
stock C++ verification on the *same* final child mask. The exact
partition totals 10,360,706; no selected row is left unchecked.
The transferred rows are not a fresh direct replay. No arbitrary
epsilon is used. Numeric search and heuristics are not assumptions.

Run `bash research/2026-12-07-r7-prefix19/verify.sh`, optionally with
`AUDIT_JOBS=1` through 4 and a fresh `AUDIT_WORKDIR`. The verifier
rebuilds the earlier data, validates pins, replays both guards and
separators, computes the disjoint row partition and checks every
changed parent. `FULL_REPLAY=1` instead directly verifies every
retained row in the unmodified stock checker.
