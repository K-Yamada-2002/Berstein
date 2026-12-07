# The remaining join between the two lower verified bands

The existing #52/R7/W13 (and separately #53) check ends at 4.373676789.
The completely replayed #39/#42 interval starts at 4.377195839.
The two unchanged releases covering the intervening span are:

- [#46/#44](r46/README.md), rational Lean start 4.373676788060,
  upper 4.37373; 23,754,172 adopted rows, 3,600 geometries.
- [#43](r43/README.md), lower used in Lean 4.373729, upper 4.37719584;
  16,725,724 adopted rows, 2,500 geometries.

The endpoint inequalities give strict overlaps at both boundaries. Their guarded
entry, analytic soundness, and gluing proofs are already in Lean.
Their full successor replays, not the overlap arithmetic, are the
pending checks. A pilot or a numeric C++ proof is not a whole Lean
replay.

The optional warm runner is
`verify-bridge-full.sh r46|r43 DATA_DIR OUTPUT_DIR [JOBS] [MAX_SHARDS]`
after preparing the memo build. It verifies pinned hashes and retains
disjoint receipts in the output directory. The packed-bin C++ path
is an untrusted witness generator; Lean checks every emitted tape.
Use a separate output directory for each frozen graph.

`SpineThroughSeven.connected_left_spine_sound` states the precise
conditional result from the exact #53 floor to 4.46467619. It adds
no new mathematical assumption other than acceptance of the
remaining fixed tables. Compile it with the built #53, mixed, and
seven-palindrome overlays on the pinned Lean path. The two packed
#46 pilot shards accepted 169,060 separate adopted rows in 24
geometries. The two corresponding #43 shards accepted 171,005 rows
in 24 geometries. No full replay is claimed for #46, #43 or the seven band.
