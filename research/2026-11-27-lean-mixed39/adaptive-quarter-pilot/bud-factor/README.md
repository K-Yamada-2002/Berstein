# Bud: derivative-free width geometry and a concrete geometric row

Pinned numerical main: `bf34db7ee7ca3d090256984c4760219d291be32a`.
Chart SHA-256: `4484f60cd7d2f8dc9247668c0a6ac3cf57d5eb5d10d6aec2d8170bb33d1c963b`.
Decoded table SHA-256: `cfb543cb728aacae1c6bda499b8ee18ee99cd20d0711a572f31bee4376d909dc`.
Lean 4.32.1, commit `f054605aea4b840552cca2e725580bffd1e1b704`;
Mathlib `520045ab14e26149ee970e2e617ca04b09bde5d6`.

## Method change (experimental, not an interval extension)

For an increasing oriented normalized axis with parent tail hull [m,M]
and shape r, write

    C_r(x) = ((x-m)/(M-m)) * ((1+r*M)/(1+r*x)).

For a child hull [u,v] contained in [m,M], its width factors as

    C_r(v)-C_r(u) = ((v-u)/(M-m)) * ((1+r*M)/(1+rv)) * ((1+rm)/(1+ru)).

The first shape-dependent factor is increasing, the second decreasing
in r. Taking opposite endpoints for their two extrema gives elementary
two-sided bounds on the entire shape interval. This avoids the original
log-concavity/interior-maximum correction in span(). The conservative
bound is sometimes wider; increasing allowed total appended digits from
5 to 7 makes the **same fixed 7,200-row Bud table** pass without any
zero-digit donor. Depth 5 fails 57 rows, depth 6 fails 5 rows, depth 7
passes all rows with 16 shape parts. The depth-7 result also agrees under
GCC -O1 with undefined-behavior sanitizer. The chart and rows did not
change; neither did the projection algorithm. No claim about Hazel.

The trace exporter records only donors removing positive-length unmet
demand. The independent Fraction replay checks the literal **167,232
useful donors**, 16,900 closed boxes, 4,850 splits and 12,050 successful
leaves covering all 7,200 original rows. It recomputes each projection
and ratio enclosure from the chart, verifies legal digit progress,
intersects every child mask, checks the exact interval residual and both
closed halves of each partition. The 10,113,706-byte trace is generated,
not committed. Five altered traces (digit, projected endpoint, ratio,
box, root demand) are rejected. This is independent exact finite closure
verification in Python; not full Lean kernel replay. The same full trace
also passed the new executable Lean rational checker (7200 rows,
16900 boxes, 167232 donors). The trace was not reduced by the kernel; the checker soundness
theorem below is a separate, kernel-checked result.

## Lean results

* `AdaptiveWidthGeometry.lean`: the exact normalized Möbius identity
  for either determinant sign, monotone factors, shape-independent width
  bounds, and interval arithmetic for the endpoints of a word.
* `AdaptiveBudPacket.lean`: all 15 literal chart state records, 17
  negative ratio knots (positive ones reciprocal), the root row 1593
  and 11 relevant child rows. A kernel check recomputes the four positive-
  digit donors, ratio-bin inclusions, every needed child run (including
  parity reflection), and closed coverage of [2/36,33/36] and
  [34/36,35/36]. The broken donor claiming start 0 is rejected. Donor
  geometry over the entire parent shape and ratio box needs no bisection.
  The independent Python rational search found a four-donor chain, as
  opposed to the earlier seven from the original checker traversal.
* `AdaptiveBudSound.lean`: casts the checked rational bounds to real
  endpoints, using the actual prefix maps and previous weighted projection
  soundness; `bud1593_geometric_cover` proves the one-step cover
  conditional on the chart's true extrema brackets and child hulls.
* `AdaptiveBudExtrema.lean`: explicit quadratic endpoints for all 15
  states, rigorously in the chart bounds, and exact hull inclusions for
  every donor in row 1593. `bud1593_exact_cover` has no conditional
  assumptions about those endpoint values; only the shape and ratio box
  and requested target height remain. 
* `AdaptiveBudShape.lean`: kernel verifies shape-box propagation of
  every digit edge and subset restriction, with real-valued soundness.

* `AdaptiveBudBellman.lean` verifies the exact greedy recurrence and
  hull inclusion for **all 36 digit transitions**, including the five
  restricted states. `AdaptiveBudTailSemantics.lean` reuses the original
  upstream common-prefix estimate to prove that the quadratic endpoints
  are indeed the extreme values of every legal infinite path in the
  chart, with legal infinite paths attaining both extrema.
* `AdaptiveBudLanguage.lean` checks that an infinite chart path avoids
  all three banned words at every offset (not just at an aligned block).
  This is the needed implication for paths we construct; it is not a
  proof that every sequence avoiding the bans is represented by the chart.
* `AdaptiveBudRoot.lean` proves both root anchors, shape enclosure,
  root ratio bin, and that the inward rational height interval
  [4.377195833022159576,4.37739] maps to the first demanded band.
* `AdaptiveBudTransfer.lean` proves the affine child coordinate change,
  inverse band map, reflection and swap identities, bin landing, and
  semantic membership in the actual reflected child row. The theorem
  `bud_root_lands_in_row` takes any desired height in this rational
  entrance and outputs a positive-digit donor, a normalized child
  value and a concrete admissible child row with the affine equality.
* `AdaptiveBudLandingShape.lean` proves that the shape parameters remain
  inside the selected child state boxes after any checked donor word
  and any allowed terminal digit restriction.
* `AdaptiveBudExactAnchors.lean` justifies endpoint-zero/one optimization
  in that replay: following the extreme choice and retaining the
  extreme digit at the optional restriction preserves the exact parent
  endpoint. It uses the verified state recurrence, not an interval
  arithmetic guess.
* `AdaptiveBudCoverTree.lean` proves the generic closed residual and
  recursive bisection proof checker sound for any sound donor test.
  The full trace is replayed by the executable checker below; the
  parser constructs proof trees which are checked by the abstract tree
  checker; the reader and compiler remain in the runtime trust boundary.
* `AdaptiveBudLegalHull.lean` proves legal digit word and optional
  restriction hull containment for the literal chart, not only the four
  root donors.
* `AdaptiveBudTraceCheck.lean` executes rational bounds, all masks,
  child-bin ranges, residuals, and split geometry on the complete trace.
  Its result is the recorded runtime receipt, not a kernel theorem of
  the full table. The final pure checkAll checks a complete 7200-element
  array of certificate trees at canonical root rows/boxes. The parser
  independently checks specified states, bands, partition boundaries and
  row count, and checks the designated row 1593.
* `AdaptiveBudTraceSound.lean` proves axis soundness with exact anchor
  optimization, soundness of the general donor and actual row masks;
  `checkAll_sound` proves every accepted row has a geometric successor.
  The finite checker soundness theorem is for arbitrary parsed inputs,
  separate from execution of the checker on the pinned data.
* `AdaptiveBudCanonicalLanding.lean` proves the state/ratio/shape landing
  in the canonical child row, including reciprocal ratio and swapping,
  and `infinite_rows` builds an infinite path of admissible normalized
  parameter rows with positive digit consumption.
  `bud_root_infinite_rows` connects the specified inward rational entrance
  to such an infinite path whenever the full-table checker and root
  row check accept.
* `AdaptiveBudBalancedGrowth.lean` gives a uniform positive lower hull
  width estimate for bounded-length words and reuses the upstream
  common-prefix contraction. Bounded physical width ratios and growth
  of the total digits imply both individual word lengths tend to infinity.
* `AdaptiveBudPhysicalWords.lean` binds the rational chart geometry to
  physical continued-fraction prefixes using the exact Möbius matrix,
  determinant and reversed-word shape; its width-update theorem gives
  the physical hull ratio after an appended legal word.
* `AdaptiveBudPhysicalGrowth.lean` constructs the actual paired prefixes
  along the normalized path (recording each append and canonical swap),
  maintains the shape and true width-ratio invariant, and applies the
  balanced-growth lemma. `bud_root_physical_growth` gives both word
  lengths tending to infinity from the checked root.
* `AdaptiveBudOrientation.lean` and `AdaptiveBudHeightInvariant.lean`
  prove that the physical height is preserved under every canonical step,
  including swaps and parity changes.
* `AdaptiveBudInfiniteWords.lean` and `AdaptiveBudLanguageConcat.lean`
  align the growing prefixes, construct two infinite words, and prove
  avoidance of the three forbidden words at every offset.
* `AdaptiveBudSumRealization.lean`: `bud_sum_realized` proves that, given
  acceptance of the full table and designated root row, every height in
  [4.377195833022159576, 4.37739] is exactly 3 plus the values of the two
  infinite ternary continued fractions, with the prescribed roots and
  forbidden-word avoidance.
* `AdaptiveBudGuardCases.lean` instantiates the previously proved
  radius-20 noncentral guard and padding lemmas with the Bud root and
  cap 4.377195833024. All 41 guard cases (2,819 tree symbols total),
  and the pad table, are accepted by kernel reduction.
  `AdaptiveBudGuardRooted.lean` copies the generic rooted-sequence lemmas
  from the existing `PrefixSpectra.lean`, omitting the unrelated prefix
  path construction.
* `AdaptiveBudSpectra.lean`: `bud_interval_spectra` combines the
  verified physical sum construction, the guard, and the existing
  Perron splice and classical approximation proofs. From
  `checkAll rows certs = true` and `rootRowCheck rows = true`, it proves
  every t in [4.377195833024, 4.37739] belongs to both the Markov spectrum
  and the classical Lagrange spectrum. The large table is the
  executable-checker trust boundary; the 41 guard trees themselves are
  checked by the kernel.

* The generalizations `sum_realized_from_entry`, `spectra_of_entry`
  and `spectra_from_band` no longer hard-code the root words or
  the root row. `AdaptiveBudEntryArithmetic.lean` proves the
  executable exact-rational checks for the root legality, shape,
  parity, ratio (including the equal-width case), and inward height
  endpoints are sound. These are reusable for the remaining entrances;
  the guard and interval chain are handled by the next module.
* `AdaptiveBudSpan.lean`: `Entry.sound`, `chain_sound`, and
  `bud_span_spectra` connect all 197 continuation entries, including
  their fixed row identities, legality, width ratios and shape bounds,
  inner height endpoints, 8,077 noncentral guard cases and overlap
  inequalities. The full executable Lean span checker accepted all
  197 entries, ending at 4.5200442775182 (exact rational
  22600221387591/5000000000000). All six changed-input controls
  were rejected. The theorems establish, conditional on the concrete
  table and manifest checks,
  **[4.377195833024, 4.52] ⊂ L ∩ M** (classical spectrum).
  In particular, the whole Bud continuation, not just one entrance,
  is now covered. The original algebraic lower endpoint lies about
  1.84e-12 below this inward bound and is not claimed here.
  The manifest is checked by Lean execution, as is the 7,200-row
  table; the proof that acceptance entails inclusion is kernel-checked.

All reported theorems use only propext, Classical.choice, Quot.sound.
No `sorryAx` or native-decide claims. This is a **sound finite successor/closure checker, full executable Lean
replay of 7200 rows, and a sound certificate-to-spectral-membership theorem**.
The actual fixed data acceptance uses the executed checker and the
file/parser/toolchain boundary, not kernel reduction of all trace bytes.
The inward Bud interval [4.377195833024, 4.52] is now established by the sound certificate
checker and the kernel-checked all-position and Perron proofs. It lies
inside the previously verified interval; this is not a left-endpoint
extension. No interval ledger or main changes.

## Reproduction

With pinned main, pinned upstream (3d149dc34f94e67fee0bd2a9a51642a9ba8fd537),
a cached Mathlib checkout, and the matching Lean binary:

    bash replay-bud-factor.sh /path/to/main /path/to/mathlib /path/to/lean /path/to/upstream

This hashes the actual chart and decompressed table, regenerates the
literal packet using Python's Fraction implementation, compares the
generated Lean source byte-for-byte, reconstructs the derivative-free
C++ variant, tests its rejecting and accepting depth settings, regenerates and
independently replays the full trace with five negative controls, and
compiles the Lean proofs in a fresh temporary directory, and executes
the Lean trace checker over all 7200 rows (with five rejected controls). The existing
`AdaptiveWidthProjection` proof is reused with only an import replacement.
No data are read from main by Lean at runtime: the exact source comparison
binds the literal packet to the pinned certificate.

The script then compiles the existing generic guard/Perron modules and
the three Bud-specific final bridge modules, including the kernel
reduction of the exact 41 guard trees. The guard trees were generated
using the existing `guard-tree-reference.cjs` with the Bud profile
(`111132`, `13321`, `1313 3131 21312`, scaled cap `4377195833024n`).
The generation is not trusted: the independently kernel-checked
encoded pilot trees suffice. For the larger continuation manifest,
the generator regenerates all original entry pairs, canonical widths,
rational inward endpoints (a 1e-11 inward adjustment to the chain
boundaries), and radius-20 trees; the script compares the stored manifest,
runs the Lean span checker, and rejects six mutations. No requirement
on the searcher's correctness appears in the soundness theorems.

Next: port the adaptive machinery to other certificates (including
Hazel); the Bud certificate is verified up to the stated inward bound.
The current overall Lean interval coverage remains unchanged.

## Hazel continuation (2026-12-23)

The generalization now gives the full conditional Hazel
certificate-to-classical-spectrum theorem and checks all 810 entry
profiles. New certified quadratic chart data, the Bernstein common-shape
width bound, exact endpoint-width intersection, and a proof-carrying
cached streaming verifier are recorded in
[the Hazel port report](hazel-port-2026-12-23.md). Full actual table
replay is still pending.

## Branch-19 finite certificate implication (2026-12-29)

See [the new conditional theorem and complete clean build](branch19-2026-12-29/README.md).
One decoded finite certificate accepted by the pure checker now implies
the entire previously numerical band [4.31180159050316831821970, 4.312]
is contained in both spectra. Actual full-data acceptance and receipt
binding remain unfinished; the Lean-verified endpoint has not moved.

### 30 December – partitioned certificate and ordinary rows

[Proof and replay index](branch19-2026-12-30/README.md): exact
partitioned certificate implication, native rank batching with a
single parsed pack, and ordinary-row transport plus actual selected
ordinary checks. No new fully accepted interval.
