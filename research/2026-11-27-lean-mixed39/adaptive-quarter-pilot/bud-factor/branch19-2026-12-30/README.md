# Branch-19 partitioned certificate and ordinary-row replay (30 December)

**Draft.** No new full interval acceptance is claimed. The exact
previously accepted Lean endpoint remains 4.3118997824499431300111733,
and the certificate implication concerns the newer rational endpoint
4.31180159050316831821970 through 4.312. The numerical registry and
upstream are unchanged.

## Kernel-checked additions

[HazelPartitionedCertificate19.lean](source/HazelPartitionedCertificate19.lean)
proves `partitioned_interval_subset`. Instead of requiring one
monolithic call checking every normal ranked tree at once, it checks
exact disjoint partitions of the first-rank IDs and the nonempty
ordinary unmonitored IDs. It then checks the selected trees, all on
the *same* certificate object. The completeness and selected-tree
checks together imply the previously required normal-coverage
premises. The accepted statement includes the unchanged bank,
recursive jobs, exact grouped residual census, root entry, base-tree
and noncentral guard checks. The optimized list does not construct
the unoptimized direct census merely to use list take/drop. It still
requires successful actual finite checks, not just the counts of
the supplied partitions.

[HazelOrdinaryRank19.lean](source/HazelOrdinaryRank19.lean) proves that
ordinary parent rows have zero rank cost/follow when both states are
unmonitored, and an accepted ordinary short-tree geometry certificate
also passes the ranked geometry at rank 19. The new tree transport
shows independently that checking a long-hybrid tree at such a row
with an empty mask lookup is equivalent to the same check with the
actual ranked masks. This enables the ordinary repair executable to
avoid reading a huge rank pack unnecessarily.

The two transport lemmas in `HazelPartitionedCertificate19` combine
an unchanged accepted ordinary tree with the separate exact
all-donation clear or bank-safe check. They do **not** infer safety
merely from the absence of an active monitor at the parent.

## Actual data checkpoint

- Ordinary unmonitored rows: exactly the first 25,000 of the
  405,592 nonempty ordinary row IDs (sorted). Old-style geometry,
  regenerated with the pinned ordinary inputs, passed all 25,000.
  The same trees pass 24,871 strict and 79 bank-safe selected row
  checks. All 50 remaining rows were regenerated using the new
  ordinary-target emitter and accepted by the new ordinary long
  hybrid native checker (8 and 42; zero remaining). See
  [exact partition](receipts/ordinary/ordinary-0-25000-complete.json).
- Rank 6: 160,000 rows have independently accepted geometry, including
  the already recorded first 100,000, two additional 20,000 ranges,
  and the first 20,000 of the new streaming-batch replay. Of these,
  159,966 have accepted local coverage, using the exact separate
  flag-only/hybrid-only check on the same tree and the accepted
  143 regenerated long-hybrid repairs. 34 remain in this particular
  selected partition. See [partial census](receipts/rank6/rank06-current-summary.json).
  The row 1116484 originally uses an unconditional excluded atom;
  resolution 32/64 and the alternative all-pairs traversal did not
  close it. The search failures do not establish nonexistence.
- The [rank-batch checker](source/HazelRankBatchReplay19.lean) loads a
  rank pack once for multiple explicitly ordered ID/trace batches,
  with a fresh geometry cache per batch. The native parser emits a
  receipt only after every selected root is checked and exact EOF;
  the full mode additionally checks the entire rank partition.
  The original and new parsers use the identical geometry checks.
  A duplicate manifest is rejected. If a later batch is interrupted,
  only the earlier complete per-batch receipt and exact trace may be
  retained; no partial batch or whole-run success is inferred.

The large original trace files are kept out of the Git commit; the
receipt bundles give exact per-file hashes and the text of the
checked logs. The small regenerated ordinary repair traces are
included. All byte-level inputs or generated traces must be matched
before using a prior native receipt in the same-tree theorem. A
hash/partition by itself is not a mathematical check. The full
ordinary/first-rank/recursive/census/base certificate remains
unfinished, so the new numerical interval is not yet Lean accepted.

## Reproduction and trust boundary

The exact [input and source pins](receipts/pins.json) use the existing
four-word #127/#138 numerical data, prior Branch-19 guides, Lean
4.32.1 and Mathlib at the same commits as 29 December. The [verified
dependency manifest](receipts/verified-dependencies.json) lists
all 142 custom dependencies. Their current source bytes were
compared to the 29 December clean-source manifest: 119 compiled
artifacts match a previously checked resumed/clean SHA and 23
missing or nonmatching modules were rebuilt from those pinned
sources. The intermediate clean build also found and fixed the
adapter-lookup duplication in the old reproducibility script
(import-only adapters are selected explicitly, not considered
candidate originals). The new theorem builds succeeded; their
axiom logs contain only propext, Classical.choice and Quot.sound.
This run did not redo every unchanged prior 142 custom build.
For a fresh independent build, the old script now accepts explicit
targets:

```sh
python3 ../branch19-2026-12-29/tools/rebuild.py \
  --repo /path/to/Berstein --upstream /path/to/verify-freiman-constant \
  --mathlib /path/to/mathlib4 --lean-bin /path/to/lean/bin \
  --build /path/to/empty/build \
  --target HazelPartitionedCertificate19 --target HazelRankBatchReplay19 \
  --target HazelOrdinaryHybridReplay19
```

The pure theorem sources have no `sorry`, additional axioms or
native-decide dependency. Native replay is the executed checked
arithmetic, not a kernel reduction of the whole data input. The
streaming IO parsers, exact input/trace matching and Lean native
compiler/runtime remain the operational trust boundary.

For native executables use [build-native.py](tools/build-native.py)
with the exact prior core (Dec24 lean-core-restart), rank (Dec25
rank-complete core), and branch (Dec26 native19) object caches,
validated against their manifests. Pass `--mode batch` or
`--mode ordinary`, the `--repo`, `--lean-bin`, `--core`,
`--rank`, `--branch`, `--out`, and `--lean-path` arguments.
The path must include the verified build/import directories and
the pinned Mathlib build.

In the working layout of the previous replay guides, the tools
[run-persistent-batches.sh](tools/run-persistent-batches.sh) and
[process6safe.py](tools/process6safe.py) can resume the ranked
geometry and selected flags. Copy the prior 27 December
`audit-tree-flags.py` into the same work directory; use the pinned
full-flags file, protected bank and exact native checkers named
in the tools. For ordinary IDs, enumerate the base row table in
increasing ID order, retaining nonempty rows whose two state
indices have zero monitor mask (row structure is in
`canonicalRow`). The ordinary base geometry and flag subsets
use [run-ordinary-range.sh](tools/run-ordinary-range.sh).

Repairs can be emitted with [make-ordinary-emitter.py](tools/make-ordinary-emitter.py),
which modifies only the untrusted earlier emitter's target
selection, then run as:

```sh
g++ -O3 -std=c++17 ordinary-emitter.cpp -o ordinary-emitter
DIRECT_FLAGS=full-flags.txt DIRECT_PROTECTED=protected-bank.txt \
  ./ordinary-emitter chart rows 16 8 repair.ids ignored 19 > repair.trace
./ordinary-hybrid-native rows chart full-flags.txt protected-bank.txt repair.trace repair.ids 16
```

The ordinary checker requires the original canonical box and
whole base need, verifies the unmonitored parent, and uses the
empty mask lookup only by the proved rank-mask invariance.
The old rank checkers and numerical artifacts remain untouched.

## Sparse residual census and streamed witness assembly

The large residual complement has previously been checked with
rank-local dense arrays (see the pinned 26 December complement
receipt: 2,134,049 ordered records, ranks 5–19). The new
[HazelResidualArrayBridge19](source/HazelResidualArrayBridge19.lean)
proves that the exact parser updates and absent-row conventions match
the sparse lookup constructed from the same records. Thus the
complement and the required-flag test cannot refer to independently
chosen residual sets.

[HazelSparseCensus19](source/HazelSparseCensus19.lean) verifies the
flags only on supplied residual records, using a complete grouping
of the possible marked cuts. The exact complement requirement is
unchanged. [HazelStreamingWitness19](source/HazelStreamingWitness19.lean)
then derives interval membership from the actual disjoint row witness
batches and rank-local residual-array checks on those same records.
It does not require retaining all the chosen covering trees in one
global lookup. Its sparse_census_append theorem allows independent
exact record chunks to be combined. The theorem still requires all
ranked, ordinary, recursive, base, width, root and guard obligations.
All new implication proofs are kernel checked; see the axiom logs
under [receipts/sparse](receipts/sparse/).

The first interpreted sample of 1,033 exact residual records
passed (260 rows with nonempty candidate groups, 295 atoms in those
rows). Changing one required flag to an unconditional flag of
another form, retaining the total flag count, caused rejection at
rank 8, row 12601. This is a targeted negative control, not a
completeness test. The reference full residual stream was superseded by the exact prepared replay below.
Two native linking attempts were stopped before a sample acceptance;
the successful sample was run using Lean's interpreter.
The exact input, source and previous complement pins are in
[sparse/pins.json](receipts/sparse/pins.json).

Run the interpreted checker with the verified build on LEAN_PATH:

    lean --run source/HazelSparseCensusReplay19.lean \
      branch-width-limits.tsv full-flags.txt bres full

The width table is the exact earlier certified finite bounds from
the 26 December guide. Use sample instead of full only for an
explicit subset. The run checks the order, range and validity of
each record and all its necessary flags; it does not itself prove
the equality of file bytes to the earlier complement input (check
the pinned SHA-256), nor independently validate the width-bound
theorem or normal coverage.

As a checkpoint, the completed selected local geometry and safety
receipts now cover **205,000 / 405,592 ordinary rows** (all required
repairs accepted), and **279,999 / 616,495 rank-6 rows** (280,000
geometry rows, one unresolved repair). The exact partition and
accepted repair counts are in
[streaming/partial-205k-280k.json](receipts/streaming/partial-205k-280k.json).
The majority of earlier accepted ordinary rows reuse byte-identical
base geometry with independently checked donation flags. This is
not acceptance of the complete nineteen-rank certificate.

The measured interpreter bottleneck was repeated computation of
coordinateBox and the exact four-digit otherBounds language for
each ratio row. [HazelPreparedCensus19](source/HazelPreparedCensus19.lean)
adds an exact prepared-case cache: the continued-fraction coordinate
enclosures and width threshold are prepared once, while the
ratio-dependent projections and atom tests retain their original
exact arithmetic. The prepared coverage check explicitly checks
that every required cached case matches the reference values.
[HazelPreparedAssembly19](source/HazelPreparedAssembly19.lean)
proves the same full interval implication using this prepared
census instead of the reference sparse census. The core and
theorem modules were separated so the interpreter need not load
the full interval proof merely to replay the flag census.

    lean --run source/HazelPreparedCensusReplay19.lean \
      branch-width-limits.tsv full-flags.txt bres full

This is a checker optimization, not a different numerical
construction or a new endpoint. The final prepared full replay passed: see the completed receipt below. The earlier reference sparse sample and dense complement are separately accepted as stated above.

For an independent rebuild use the same pinned rebuild command
described above, additionally selecting targets
HazelSparseCensus19, HazelResidualArrayBridge19,
HazelStreamingWitness19, HazelSparseCensusReplay19,
HazelPreparedAssembly19 and HazelPreparedCensusReplay19.
The refactored old grouped checker imports the shared sparse
computational core; its proof, the partitioned theorem and all
new proof modules were rebuilt successfully.

## Completed prepared residual replay and ordinary census (30 December)

The final exact prepared group checker shares the reference
continued-fraction coordinate boxes once per cut candidate and
the other-arm boxes in an exact 42-entry array. The kernel proved
prepared_coverage_fast_exact and prepared_fast_census_exact, so
the faster runtime computes the same Boolean premise of the
prepared interval implication. All updated proof modules were
recompiled; only the standard axioms were reported.

**The prepared Lean interpreter has accepted all 2,134,049 pinned
residual records in one full run (exit 0).** There are 5,096
complete candidate groups, 583,546 residual rows with a nonempty
candidate group and 1,292,857 atoms in those rows. These counts
refer to candidate groups before the width filter, not the count
of individual marked flags. The negative control again rejected
rank 8, row 12601. The prior exact dense complement replay uses
the same SHA-256-pinned residual input; the dense/sparse lookup
theorem proves the mathematical binding. See the [full output](receipts/sparse/prepared-census-fast-full.log)
and [pins](receipts/sparse/pins.json).

The independent native [ordinary ID census](source/HazelOrdinaryIdReplay19.lean)
also accepted all **405,592** exact unmonitored nonempty IDs.
[The binding theorem](source/HazelOrdinaryIdBinding19.lean) proves
that this enumeration equals the required partition target. Use
build-native.py --mode id and run ordinary-id-native rows ordinary.ids.
This verifies the complete target list, not every local cover.

The updated [partial normal-coverage receipt](receipts/streaming/partial-latest.json)
counts only completed selected geometry and accepted flag/hybrid
repairs. Ten ordinary repair rows failed both finer S=32 and the
alternative all-pair traversal at S=16. These are unresolved
sufficient-certificate searches, not a gap or mathematical obstruction.
The complete normal, recursive and remaining global obligations
are still not all accepted. **No new Lean interval endpoint is
claimed.**

Final 30 December checkpoint: **405,592/405,592** ordinary geometry rows and **405,580** selected safe ordinary covers; 12 unresolved ordinary repairs. Rank 6: **370,000** geometry and **369,999** safe selected covers, 1 unresolved within these batches. Exact per-batch and repair receipts are indexed above. The overall interval claim remains unchanged.
