# Hazel Lean port, 2026-12-23 JST

Base Lean draft #40: `4434d49694a87d0b6b1befaa690600020d53f559`.
Source table: main `3dc70f67542719cef9f9ceff07a284e932ac3c45`;
the ordinary Hazel files in `research/2026-12-20-width` are unchanged.
Upstream Lean resources are read only at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Mathlib `520045ab14e26149ee970e2e617ca04b09bde5d6`; the actual
official Lean binary is **4.32.1**, commit
`f054605aea4b840552cca2e725580bffd1e1b704`. Older records sometimes
called this commit 4.32.2; the commit, not that label, is authoritative.

## What is now proved and what is still an execution obligation

`HazelComplete.hazel_span_spectra` is a kernel-checked theorem:

* If `checkAll rows certs = true` for the full 1,478,232-row table and
  `spanCheck` accepts the actual entry/guard sequence, then
  **[4.311899782451, 4.52] is contained in both the Markov and classical
  Lagrange spectra.**
* The proof goes from exact geometry through canonical swaps, balanced
  growth of both arms, legal infinite continued fractions, preserved
  physical height, noncentral guards, the symbolic splice, and classical
  rational approximation. The former abstract `ClosurePremise` in
  HazelEntryGeometry is now supplied by `HazelComplete.closure_premise`;
  it is not an axiom or a missing theorem.
* `HazelStreamReplay.hazel_span_from_nonempty` and
  `partition_to_all` permit a bounded streaming replay of all nonempty
  rows, including partitioned runs. They prove that actual acceptance of
  every row supplies the full `checkAll` premise.
* All these theorems have only the standard Lean axioms (propext,
  Classical.choice, Quot.sound).

**The full concrete table has NOT yet been replayed by Lean.** The
conditional theorem is not a claim of newly formalized interval
membership. The inward lower bound above is slightly higher than the
ordinary Hazel algebraic endpoint; the more recent periodic departure
rank extension (#106) and its sharper guard are not part of this port.
No registry, figure, main, or upstream changes.

## Verified data and new techniques

- `ExactTailChart.lean`, `ExactTailChartSemantics.lean`,
  `ExactTailChartShape.lean` use a data-driven finite chart checker.
  Each extremum is represented as rational coefficients of one square
  root with a certified rational enclosure. Instead of hand-proving
  one real algebraic identity for every possible edge, the checker
  verifies the two rational coefficients of q(d+r)=1. The extreme digit
  choices suffice for all other edges: for tails in [0,1], distinct
  digit branches are ordered. The contraction proof establishes actual
  attained extrema, not merely a Bellman approximation. The literal
  42-state chart, 84 endpoint formulas, shape/restriction transitions
  and forbidden paths are kernel checked. Four changed endpoints,
  choices, transitions and shapes are rejected.
- `GuardSpliceParam.lean` parameterizes the single-digit pad and
  thirteen identical separator digits. For Hazel use 13 threes, not
  13 twos; the 37-context pad lemma is reused. Actual Lean execution of
  all 810 entries (3 initial and 807 continuation), all 33,210
  radius-20 guards, their exact overlaps and binding to the fixed row
  masks passed. Final chain height 4.5200579514111. Four altered
  geometry tests and eight altered guard/overlap/manifest tests reject.
  The arithmetic of root shapes, widths, parity, and inward endpoints
  and legal root paths from any starting state is proved.
- `WidthBernstein.lean` gives a tighter elementary bound on the
  normalized width. The two shape factors have the *same* parameter:
  write their product as a ratio of two quadratic polynomials. On a
  shape interval the ratio is a positive weighted average of the three
  corresponding Bernstein-coefficient ratios. Checking the rational
  extrema of those three ratios avoids the adverse independent shape
  endpoints and the original logarithmic concavity estimate. No
  calculus is needed. The actual last difficult entrance row 577945
  failed the previous factor method even at finer subdivision, but
  the original trace passes the new exact bound. The derivative-free
  Bernstein generator covers all 788 distinct entrance rows at the
  original 16 shape parts / depth 8.
- The final width bound also intersects with the difference of the
  certified endpoint-coordinate boxes (`tight_sound`). This matters
  in particular when both landing extrema equal both parent extrema:
  the normalized width is exactly 1, not a tiny interval around 1.
  The 22 difficult second-hop rows rejected by the factor generator
  even at 64 subdivisions were traced to 70 original donors whose
  two axes had both endpoints exact. All 70 pass the corrected bounds;
  the new tight generator closes all 22 directly without shape splits.
  This is a geometric soundness improvement rather than parameter
  tuning.
- `HazelCachedCheck.lean` memoizes expensive axis computations with
  proof-carrying cache entries, rechecking the key on lookup. Kernel
  theorem `checkCachedTree_eq` proves the cached Boolean result equals
  that of the pure checker for arbitrary cache contents. The streaming
  reader stores only one proof tree at a time, and full mode rejects a
  proper subset of the required sorted row list. The selected 788-row
  run with 75,311 donors, 2,502 boxes, 1,645 leaves and 857 splits passed
  both cached and uncached checked replay. The measured wall times
  (including setup) were 50.8 s and 108.6 s on this host before the final
  endpoint-width tightening; concurrent load is not controlled.
- The first entrance row and every one of its 218 distinct referenced
  successor rows passed actual Lean replay (219 rows, 1,107 boxes and
  17,962 donors). The second-hop set contains 13,781 distinct rows.
  The final tight generator **and cached Lean replay passed all of them**
  (83,563 boxes, 1,049,740 useful donors, 48,672 leaves, 34,891 splits).
  The weaker checker had already replayed 13,759 of these rows.
  Together with the 788 entrance rows, 14,537 distinct fixed-table rows
  are verified. The first deterministic table batch, ids 0–4095,
  independently passed actual Lean replay (4,096 rows, 14,196 boxes,
  336,725 donors). A resumed batch of 4,096 previously unchecked ids
  (4096–8206 with earlier accepted ids omitted) also passed. A further resumed 4,096-row batch exposed two zero-restriction
  rows; its other 4,094 rows passed actual Lean replay. Accounting for
  overlaps, **26,803 distinct rows** have accepted certificates.
  This is about 1.81% of the full table,
  not a closed subtable. The list is archived in
  `hazel-accepted-2026-12-23.ids.xz` for resumption.
  Generating candidate third-hop ids from the second-hop trace already
  requests 286,791 rows: the dependency expansion demonstrates why
  simply extracting a tiny entrance proof does not close the table.

The final tiny periodic rank improvement on main is not included in the
stated inward interval. The current theorem consumes certificates
requiring positive digit consumption in each step. During the resumed
batch the actual ordinary table exposed a second obstacle: rows 12275
and 12276 do not close with the positive-digit-only generator at the
tested refinement. Allowing the original zero-digit restriction moves
closes both directly: 4 useful donors have neither arm appended. They
are NOT accepted by the current positive-growth checker. This is not
a numerical proof failure or a spectral gap.

`HazelZeroGrowthPilot.lean` proves the reusable fix in the kernel:
when a zero-digit move makes a nontrivial restriction, the number of
arms still eligible for a restriction strictly decreases; it is at
most two. A genuine digit step may reset that number, but
3 × (total digit length) + 2 − (number of eligible arms) strictly
increases at every step, hence total digits tend to infinity.
Swapping arms preserves the potential. Next: wire this into the
donor legality, successor/physical path and balanced-growth proofs;
then replay actual zero-digit rows. The pilot alone does not accept
those rows. The full concrete table replay is also still outstanding.

## Reproduce

Use a clean directory, fixed main checkout and pinned Mathlib/Lean.
For the older Mathlib on this date, the official legacy cache was
needed (`MATHLIB_CACHE_FROM=legacy`). Then:

    bash replay-hazel.sh /path/to/main /path/to/mathlib /path/to/lean /path/to/upstream /new/workdir

This regenerates the chart literal, exact mask, compressed manifest,
selected row proofs; compares SHA-256 values; builds every required
module; checks actual guards, entrance geometry, selected rows and
negative controls. The searcher's C++ emitter is untrusted. The
runtime file reader, compiler, and execution of the literal data
remain the trust boundary; the implications from accepted finite
data to spectral membership are kernel checked.

The default script is a bounded **selected-row** pilot. The actual
combined replay accepts the span and entry rows using the very same
parsed array (810 entries; 788 row proofs). The optional `second`
mode additionally replays the 13,781 second-hop rows. The optional
`full` mode streams the entire proof through a FIFO so no enormous
trace file is required. It has not been completed; either the generator
or the checker may still reject a row, in which case it fails closed.
A practical alternative is `plan-hazel-batches.py` plus
`replay-hazel-chunk.sh`: generate a deterministic partition of the
1,478,232 nonempty rows, keep a receipt only after the exact requested
batch was accepted, and resume later. At 4,096 rows per batch there are
361 batches from scratch; optionally exclude the previously accepted
ids from the new plan. Starting with the verified set archived here:

    xz -dc hazel-accepted-2026-12-23.ids.xz > prior.ids
    python3 -B plan-hazel-batches.py /work/hazel-rows /work/hazel-chart /new/plan 4096 prior.ids

This leaves 1,451,429 rows in 355 batches before any subsequent
additional acceptance. `merge-hazel-receipts.py` checks the digests and
success counts in actual local batch receipts and extends the sorted
resume index; this does not verify untrusted receipts. The first full 4,096-row chunk was rerun through the final wrapper,
and the resumed 4,096-row chunk was executed once through it.
The final 4,094-row complete subtrace was replayed and recorded
separately, excluding the two failed rows. Successful JSON and
build-file manifests are in `hazel-batch-receipts/`. If the
untrusted emitter fails some demanded rows, use `split-complete-trace.py`
and check the complete rows separately; the original-mode emitter or a
finer refinement can be tried for the remaining rows. They are not
credited until accepted by Lean. The kernel theorem `partition_to_all` checks the
mathematically required exhaustive partition (sorted union with no duplicate
or omitted id), and neither a subset
nor an interrupted run constitutes acceptance.

Artifacts: `hazel-guard-manifest.txt.xz` expands to the actual
810-entry input; `hazel-verified-receipt.txt` records exact hashes,
checks and selected proof counts. The fixed table and the much larger
regenerable traces are not copied here.

The source was also rebuilt in a fresh directory with the pinned toolchain,
regenerating the chart, rows, entry data and entrance traces byte-for-byte.
The clean build's combined entrance/guard and 788-row replay and first-hop
219-row replay passed. All six trace mutations were independently rejected.
