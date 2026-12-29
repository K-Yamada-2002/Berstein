# Branch-19 complete checker implication (29 December 2026)

**No new numerical interval extension and no completed full-certificate
replay are claimed.** This proof-only package closes the analytic
first-cut and root-entry obligations that remained in the 28 December
conditional theorem. It also binds those obligations to a single pure
finite certificate checker.

The target is the previously independently replayed numerical extension
from PR #138, specifically its rational lower endpoint and local
overlapping band:

\[
 [4.31180159050316831821970,\;4.312] \subset M\cap L.
\]

The main theorem is
`Berstein.HazelBranchCertificate19.checked_interval_subset` in
[HazelBranchCertificate19.lean](source/HazelBranchCertificate19.lean).
Its sole certificate premise is `c.check = true`. For an efficient
grouped residual census with cached interval projections, use
`Berstein.HazelGroupedCertificate19.cached_grouped_checked_interval_subset`
in [HazelGroupedCertificate19.lean](source/HazelGroupedCertificate19.lean).
The implication is kernel checked. It is not an assertion that any
particular full input has been accepted.

## What changed

1. [HazelChosenWidth19](source/HazelChosenWidth19.lean):
   the focused width ratio after the *actual selected donor* is the
   canonical child ratio or its reciprocal. Both short legal moves and
   long terminal-safe moves yield the same checked bound; the six-digit
   cutoff follows from positive width and zero support outside length 6.
   A genuine interior marked occurrence supplies a complete census
   candidate, the correct actual-ratio test, and the firing flag.
2. [HazelChosenCutJoin19](source/HazelChosenCutJoin19.lean):
   actual row/atom indexing, active rank, attained height, residual
   complement, flag completeness and selected duties are joined.
   `every_cut_of_exact_census` removes the previously assumed
   `EveryCut` for all selected finite tails. Strictly interior starts,
   starts exactly at a cut, empty restrictions, side swaps, and the
   initial boundary are treated separately. The residual row predicate
   applies only to monitored rows, as in the prior replay; candidate
   ranks are kernel checked to be at least five. Empty initial flags
   imply the zero-prefix initial duty obligation.
3. [HazelBranchCertified19](source/HazelBranchCertified19.lean):
   the actual fixed entry 62405 and its band 22..199 are kernel checked
   against the exact stated endpoints. A real entry coordinate and a
   closed elementary atom are constructed for each point of the band,
   attaching its rank from the same grid. The theorem
   `branch_both_interval_of_certificates` no longer assumes a safe
   infinite path, `EveryCut`, or a chosen entry existential.
4. [HazelCertificateBinding19](source/HazelCertificateBinding19.lean):
   exact whole-box tree acceptance on first-band rows and ordinary
   unmonitored rows implies normal coverage; the latter can be relevelled
   to any positive rank because both active follow and cost vanish.
   Exact recursive trees on selected atoms and pruned job duties
   imply recursive coverage. A clipped subbox alone is not a whole
   coverage certificate.
5. [HazelFiniteChecks19](source/HazelFiniteChecks19.lean) and
   [HazelBranchCertificate19](source/HazelBranchCertificate19.lean):
   finite Boolean checks bind the first-rank grid, unique bank, accepted
   jobs and nonempty duties, normal/recursive trees, residual complements,
   direct census, supported width lookup, axis/height geometry, base
   covers, fixed root, and radius-35 guard to one certificate object.
   The checker uses bounded index functions, supplied tree lookups and a
   finite job list. A parser may provide these functions from finite
   arrays/maps, but parser-to-input binding must be established on the
   actual data.
6. [HazelGroupedCensus19](source/HazelGroupedCensus19.lean) and
   [HazelGroupedCertificate19](source/HazelGroupedCertificate19.lean):
   each direct candidate is checked to appear in the correct
   (rank,row-prefix) group. The decimal ratio-bin index is recovered
   exactly from that row. The grouped residual-row checker implies
   the direct reference check, and caching projected other-arm
   intervals before intersecting atoms is proved exactly equivalent.
   This permits the grouped native implementation without assuming
   its candidate enumeration is complete.
7. [HazelReceiptTransport19](source/HazelReceiptTransport19.lean):
   the exact same-tree geometry and flag-only checks of prior stages
   imply the common long hybrid check; short cached recursive checks
   imply the long terminal-safe recursive check. The result applies
   to the same row, rank, needs, box, tree and data, not to a count or
   an unbound hash.

## Remaining finite work

- Complete the outstanding normal selected-cover acceptance (including
  lower ranks and unmonitored ordinary rows).
- Resolve the outstanding 19 high-rank cells and bind recursive
  accepted jobs to whole coverage for the actual selected atom and
  pruned duties. Clipped arrival boxes must be composed or the
  coverage statement strengthened to the actual ready geometry.
- Bind the exact parsed data and previous optimized receipts to the
  finite checks on the same input object. In particular a row partition
  or count is not proof-tree acceptance; the complete grouped census
  must be checked on every relevant residual atom, and the bank/job list
  and all referred certificates must agree.
- Run/justify the full checker on those actual data. The direct
  reference checker is intentionally not a performance claim; the
  cached grouped version removes one important computational
  bottleneck. A successful native execution is still distinguished
  from a kernel evaluation of the entire large certificate.

No previously announced Lean-verified left endpoint is changed.
The exact algebraic endpoint and subsequent history-conditioned numerical
extensions are separate.

## Reproducibility

Pinned source base of draft PR #118:
`1588ea85630ed01e36fe6a9c74cd404c37739eb8`.
Upstream verify-freiman-constant:
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Mathlib: `520045ab14e26149ee970e2e617ca04b09bde5d6`.
Official Lean 4.32.1, commit
`f054605aea4b840552cca2e725580bffd1e1b704`.

The previous project build artifacts were initially restored from the
24–26 December checkpoints and checked against matching source bytes.
**All 142 custom modules in the transitive import graph were then
independently rebuilt from source**, with the pinned Mathlib cache and
no previous custom oleans on the clean Lean path. The two previously
documented import-only adapters are available in
`tools/import-adapters/`: upstream `HallRay.Basic` has no declarations
and uses a narrower Mathlib import list; `AdaptiveWidthProjection`
has an unchanged theorem body and imports its actual direct dependency.
Every other source hash agrees with its pinned source or new package file.
The source and binary hashes are in
[receipts/clean-source-manifest.json](receipts/clean-source-manifest.json)
and [receipts/clean-olean-comparison.json](receipts/clean-olean-comparison.json).
Of the 142 previous/restored-versus-clean binary comparisons, 114 are
byte-identical and 28 are not; no old binary identity is assumed.
The independent clean build succeeded for all modules.

All nine new modules were elaborated in that independent build.
The kernel axiom reports in [receipts/axioms.log](receipts/axioms.log)
are restricted to `propext`, `Classical.choice`, and `Quot.sound`,
as applicable. No admitted lemmas, extra axioms, unsafe definitions,
or native-decide trust enter the new theorem. The clean module build
record is [receipts/clean-build.log](receipts/clean-build.log).

For a new clean source build, obtain the official Lean release and
pinned Mathlib, run `lake exe cache get Mathlib` (the historical Azure
legacy endpoint may be needed: set
`MATHLIB_CACHE_GET_URL=https://lakecache.blob.core.windows.net/mathlib4`), and invoke:

    python3 tools/rebuild.py --repo /path/to/Berstein \
      --upstream /path/to/verify-freiman-constant \
      --mathlib /path/to/mathlib4 --lean-bin /path/to/lean/bin \
      --build /path/to/empty/proof-build

The tool copies the transitive source modules into a separate tree,
checks the pinned Mathlib/upstream commits, and builds them in
dependency order. It does not run any numerical table replay or modify
the repository. Use the full clean source build to avoid relying on
previous custom module artifacts.
