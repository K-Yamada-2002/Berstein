# The right attachment including the exact endpoint α (2026-12-11)

`RightFullyJoined.fully_joined_right` combines the checked 93 finite
grafts, the 45 annuli at **every positive insertion count**, and the
exact limit point. In particular the right attachment is

    [4.52074679392250, α] ⊆ M₃ ∩ L.

The same theorem accepts an already checked left spine ending at the
exact 4.52074679392250 contact, so the exact previously established
B19 lower reach g is not rounded away. It uses classical L and
three-symbol two-sided witnesses for M. Here α is the value of the two
specified periodic arms in [RightPeriod](../RightPeriod.lean);
it is approximately 4.52079422589200137769698475050.
This verifies the **inclusion** part of the existing numerical result.
It does not newly extend the interval, establish the left endpoint
of its connected component, or formalize exclusion of the adjacent
right gap.

## Why the endpoint needs its own phase check

At α take the infinite 12-symbol periodic arms. Near the mark, each
of the two radius-24 observed prefixes agrees with an actual
five-period reference whose collar is realized by the already
checked numerical graph, so the exact same pointed tree comparison
applies. Far from the mark, a separate kernel check looks at radius 12:
there are only 12 phases of the period. This works for the true
periodic arm and for its truncation followed by 2s, provided the
truncation is phase-aligned. It is not valid to assume that the period
avoids the two shorter forbidden words, or that arbitrary padding can
only decrease a height.

The phase-aligned splice chooses marked blocks of radius 51+12k in the
endpoint case. Starting after the 15-symbol head, the cut then completes
an integer number of periods. The same seam comparison remains valid
as before: the margin of 2s grows, so the portions of a read window
that cross a slot boundary agree with the padded reference. A useful
negative control is the wrong cutoff phase following three outgoing
digits at phase 10: its radius-12 lower enclosure proves a local
height **strictly above 4.521**, already above α, for every compatible
residual in the unrestricted ternary box. The proof uses the safe
phase rather than requiring a closure theorem for either spectrum.

## Checks and trust boundary

* The length-four input, bitmap and atlas hashes match the prior
  all-row replay (5,851,660/5,851,660). That replay is reused, not
  repeated in this run or represented as kernel reduction.
* Fresh Lean executions accepted the 93 finite physical roots, 186
  collars and 2,449 finite entry instances, and the joint periodic
  data (45 physical seed families, 225 reference roots, 9,960
  pointed trees and 44 successive joins). Removing a necessary
  finite row, changing a collar, deleting a periodic reference or
  skipping a neighbor is rejected. The individual ratio and band
  arithmetic gate receipts are in [open-annuli](../open-annuli/README.md).
* A fresh build of the changed proof units and all their affected
  dependents checked the finite proof, the all-level geometry and
  the α witness together; `fully_joined_right`, `alpha_member`
  and the wrong-phase theorem depend on the usual three
  Lean/Mathlib axioms only. [Clean build and gates](alpha-receipt.txt).
* No new successor rows, interval searches, numerical registry,
  main/upstream modifications or release publication.

## Reproduce

Use the pinned Lean 4.32.1 overlay and rebuild in order
[finite-graft spectra](../fixed-collar/spectra/README.md),
[periodic guards](../periodic-guard/README.md), and
[open annuli](../open-annuli/README.md) with the current draft's
phase-aligned `RightSpliceGeometry.lean` and `RightFixedSpectra.lean`.
With the resulting `LEAN_PATH`, compile
`RightAlphaWindows.lean`, `RightAlphaPeak.lean`,
`RightAlphaEndpoint.lean` and `RightFullyJoined.lean` in that order.
`verify-exact-endpoint.sh` checks the frozen inputs and repeats both
executable gates after the new proof build.
