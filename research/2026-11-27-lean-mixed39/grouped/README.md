# Grouped successor replay on the original #39 bitmap

This addition keeps #39's search output fixed. The archived proof still
concerns [4.3775, 4.44537]. This directory proves and tests a reusable
part of its Lean replay; it does not formalize the entire interval.

## The representative cell

At geometry 0, ratio-bin index 139 (exponent −1), the actual root pair is
1211/1211. The original tape has 27 adopted parent atoms. Eight child
vertices in three originally exported paths cover those 27 atoms.
A path can serve several different adopted atoms if its first and
last verified knots enclose their hull. Each assigned atom must lie
within that span, and every adopted parent atom must be assigned. Merged child bands are still checked using the
unchanged upstream FiniteCover operation.

The finite buffer only records original geometry/bin addresses. Parent
lookup requires the full equality with the original row, including
unadopted types. Every positive destination bit used by a grouped
vertex must be true at the corresponding address in the original
bitmap. The all-bin check is kept; testing a single representative
destination bin would not suffice for the generic verifier.

The Lean kernel proofs are independent of the stock exporter's search.
In particular:

- The original path theorem verifies each group's span and the actual
  endpoint comparisons. Specializing the abstract bitmap lookup to
  upstream's original lookup gives the unchanged vertex checker by
  definitional equality.
- Tail values, shape and prepared differences for the physical root
  are **reused from the existing Cell4 proof**. The grouped side has
  a different successor list, but its seven tail boxes, anchor,
  orientation and prepared differences are the same. Five explicit
  periodic child records check endpoint transport for this cell only.
- `actual_grouped_successor` shows that every real point of each
  adopted parent atom has a successor with the same height, an
  explicitly admitted destination atom from the original bitmap,
  and the actual derivative ratio in its certified destination bin.
  This is one physical successor step, not an iteration theorem.
- The kernel rechecks the 544 exact source bytes in the 17-row slice,
  and rejects deletion of a required parent or child bit. The separate
  Lean executable reads the complete original DAT, tape, and flat
  bitmap, checks the compact geometry and tape projections against
  their source records, checks all 544 bytes at their original
  addresses, and rejects the same two modifications to the full
  bitmap (offsets 4449 and 27137). The physical theorem's input
  `hrows` is the byte agreement condition exercised by this run.

All concrete kernel goals here use kernel decision procedures, not
`native_decide`. The full bitmap-loading program, global input
extraction, and source hashes are distinct from those kernel proofs.
The layout and bitmap binding are not silently assumed to be a full
formalized parser or full-table closure.

## Reproduce

```sh
bash research/2026-11-27-lean-mixed39/grouped/verify-grouped.sh
bash research/2026-11-27-lean-mixed39/grouped/verify-grouped.sh --slice
```

Use the unchanged pinned upstream submodule and Lean/Mathlib pins. Set
`LEAN_PROJECT_ROOT` to a separate checkout of the pinned Lean project
if build artifacts should stay outside the submodule, and
`LEAN_BIN_DIR` if necessary to point at the toolchain. Only the build
cache is written by Lake; the wrapper does not alter tracked upstream
files. A narrow import-only overlay avoids rebuilding unnecessary
Mathlib modules, using the unchanged upstream theorem bodies and the
pinned Mathlib convergence theorem. The stock parser definitions are
extracted byte for byte from the pinned Replay source, without its
old-example-specific top-level checks. The stock exporter is
untrusted: its output is checked again.

With `--slice`, the same original and grouped Lean finite checks are
also run on four whole geometries, original indices 0–3. This is an
executable measurement, not a kernel certificate for the four
geometries. It includes every active bin in the range and uses the
actual original mask and original graph, with no compact projection.
No interval, figure, upstream, or main-branch changes are part of
this draft.

Successful fresh replay on the pinned inputs; see [verification.json](verification.json):

| Whole geometries 0–3 | Original | Grouped |
| --- | ---: | ---: |
| Active cells | 1,124 | 1,124 |
| Adopted parent atoms | 28,124 | 28,124 |
| Paths checked | 28,124 | 3,084 |
| Path-node visits | 58,397 | 7,235 |
| Replay phase wall time, one run, excluding input preparation | 51.13 s | 8.14 s |

Independent parsing of the stock tapes reproduces the operation counts. Timings
are not a projected full-table runtime. On the single compact pilot, the
path-only kernel checks including Lean startup took 8.16–8.71 s for the original
paths and 4.85–5.10 s with grouped paths in two runs each.
