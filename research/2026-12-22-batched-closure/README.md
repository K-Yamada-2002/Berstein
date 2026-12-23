# Closed dependency subtable extraction

2026-12-22 JST. Base main bf34db7ee7ca3d090256984c4760219d291be32a.
No interval extension or change of proof status is asserted.

Given a fixed already closed source table, begin with a required row
band, then collect and verify only its actual required successors.
Unlike breadth-first search over single height atoms, merge all currently
wanted, not-yet-proved height runs of one row into a single demanding query.
The narrow dependency trace (from #102, c5a8fca822662bc5913dd0193a27d9cd561e23c1)
keeps only the child height interval needed for the part of a parent
donor that intersects a residual demand. If the unconstrained candidate
table is not already closed, range_batch.cpp can remove failed atoms and
invalidate only proof batches referencing them. These retractions are
conservative search choices, never proofs of nonexistence. The
known-closed-only variant closed_extract.cpp stops on a failed query,
does not delete rows, and therefore only needs two compact bitmaps:
wanted and proved. Checkpoints have no independent proof status.

When every wanted atom is locally proved, the extracted table is a
candidate closed subtable. Replay the entire export with the original,
unchanged verifier; only that success establishes ordinary table closure.
The new selection order is not a proof assumption.

## Verified positive controls

| source | root seed | retained atoms | original total atoms | exact replay |
|---|---|---:|---:|---|
| Bud | 1593: [2,3]/36 | 120,572 | 224,217 | zero failures |
| Hazel | 62405: [90,91]/208 | 83,745,537 | 268,541,842 | zero failures |

Hazel: direct extraction from the pinned complete table (no preference)
took approximately 124.7 seconds, 1,780,189 batched queries, then
71.5 CPU seconds / 72.3 wall seconds for the separate unchanged
positive verifier. 964,672 retained rows, 2,838,640 runs, 83,745,537
height atoms (31.2% of the original number), 234,720,125 nodes in
the full replay. The resulting root atom physical band is
[4.311889777573900534, 4.311905355269325817] after inward rounding.
Only the portion covered by already applicable noncentral guards
and the existing infinite argument gives spectral inclusion;
the known interval is not extended by this extraction. This
is useful to the Lean port of the existing Hazel certificate,
not a new Lean proof.

Bud retained 4,968 rows and 7,664 intervals, independently tested at
depth 7; the preference for already locally proved data was enabled.
The direct Hazel replay does not require archiving the 20 MB
uncompressed output: it regenerates the deterministic fixed subtable
from the source chart and complete mask; output SHA-256 is bound in
the replay script.

## Replay

From repository root:
    bash research/2026-12-22-batched-closure/replay.sh work/local-closure-replay

Requires C++17, Python 3, and the pinned existing main resources.
Do not treat partial checkpoints or a failed search as certificates.
closed_extract_pref.cpp adds a cheap one-parameter screening before
trying to use already certified data; experimental performance variant.
