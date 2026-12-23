# Short13: ancestor clipping and local donor backtracking (22 Dec 2026)

Base GitHub draft #105 head f3094a3ed570730f23e46e89ca966b8b4a28d986.
Main bf34db7ee7ca3d090256984c4760219d291be32a. No upstream changes.
No interval inclusion, new endpoint, true spectral gap, Lean result, or proof of H.

The previous seven-level first failure can be reproduced after regenerating the
six-level mask and retaining the 267 conservative deletions. Instrumented exact
path newpath.log first fails 84886:5:4:3:29. But the second child, row 26027,
shape slot 5, cannot actually be reached by the recorded predecessor path:
the original shape r in [454774703263,458857444760]/2^40 was transformed by
one digit 1 on that arm, then only the other arm consumed digit 2.
The required upper bound is 775694251982/2^40, strictly below
2^40/(2^40+458857444760) (integer cross-product margin
107887581933554939824). Other paths into the same cell are not excluded.

New method: transfer smaller shape and normalized height boxes. The actual
child height is bounded from h=(z-s)/(e-s) using outer bounds on both cylinder
endpoints, restricting it to the donor atoms and rounding outward to a
1/(16*96) grid. Before a donor removes a parent demand, recursively verify
all its actually requested child boxes at one lower remaining depth.
Do not globally remove a failed coarse atom. Accept larger already verified
boxes when their remaining depth is at least the requested depth. All
moves consume at least one digit. In the best tested variant, ratio
subslots remain wide (WIDE_RATIOS=1). At depth zero no closure is required.

* Full [45/96,46/96] at the previous 8×8 root: 7 finite levels,
  132,331 positive frozen keys (186,501 without dominance).
* [724/1536,725/1536] at the same root: 11 finite levels,
  186,920 positive frozen keys.
* Same narrow height at the narrower root (both shapes in
  [455285045950,455540217294]/2^40, ratio slots -1..0): 11 finite levels,
  125,199 positive frozen keys. Both shape boxes contain sqrt(2)-1
  strictly. Ratio is symmetric at the all-2 hub.
* 8 levels on full height, 12 on narrow height did not complete within
  their respective budgets. Erasing whole coarse atoms in a 7-layer run
  failed to reach a complete pass even after 32 epochs.
* Candidate cyclic closure on the 3,760-key finite 8-layer table for
  the narrow band eliminated all rows in four passes. Broader cyclic
  test was stopped by the time cap (not a proof of no closure).
* New independently coded rational audit checks 34,911 sample inverse
  enclosures plus exact shape margin. Frozen replay uses same integer
  projection routine (not an independent implementation, not Lean).
  Missing root and removed leaf-table controls rejected.

## Replay

Run from the root of this branch with C++17 and Python 3.10+:
    
    bash research/2026-12-21-transfer-audit/joint-recursive/replay.sh work/joint-replay

The script checks the pinned earlier input bytes and regenerates the three
large positive-key lists, compares their SHA-256 hashes with
frozen-tables.sha256, and replays each frozen finite table. The large
lists themselves are deliberately not committed; deterministic regeneration
and the fixed hashes avoid storing millions of transient cells.
The two negative controls are also replayed. No new interval claim.

Raw elapsed times in receipts; attach/start 15:02 JST, final archive
about 15:09 JST. Overlapping execution times are not additive wall time.
Next: rather than only push finite depth, find a reusable subfamily of
boxes whose transitions stay within that family, or build an exact
two-dimensional return map for both shapes and width ratio.
