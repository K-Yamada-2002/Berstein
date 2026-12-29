# Initial scan parallelization audit

Reviewed `make_legacy_parallel.py`, `replay_phases.py` and the
generated `preview-source/main.cpp` / `main-parallel.cpp` at the
pinned checkout cc464af683090c17b986caa100a1ce412f16be89.
This is a source/algorithm review, not a full execution replay.

## Semantic preservation

The generator requires the original main SHA
`f3824b4d0a7801dc57837e0110cb14d5451e34d2fdfa54c12534f667d9f726d2`.
Independent regeneration produced exactly the preview parallel source,
SHA
`18de12b7df919e1356381d50c86846e823ba1b05a9b28de88da4d7ff6b0403fb`.
The diff is restricted to the three system headers and initial scan
replacement; later protection passes are unchanged.

At initial-scan entry, the assertions establish nil local_proof,
empty duty/names/checked/offers, enhanced=0, good=0 and zero
six reported counters. The call graph for one flag is
replace_flag → parents → Test::solve → Query::visit / donate →
escape_row / trim. In this phase:
* `parents` reads only frozen table, ranks, histories, flags,
  widths, rule and shape data. It sets isrc/jsrc before constructing
  queries and rank0 for each query. No stale ambient globals from an
  earlier flag can affect a request. Earlier returns never use stale
  rank to determine a result.
* `Test::hit` is per Test object, not a global visit budget.
  The geometric partitions, previous-point tests, stopping limits
  and path enumeration are independent of the scan counters or clocks.
  local_proof is null throughout.
* The empty duty list makes the new residual list `next` empty for
  every donor. Thus `protect` is never entered via escape_row,
  `name(next)` is 0 without insertion, and names/checked/good
  cannot change. enhanced is not assigned by this call graph.
* `offers` is the sole persistent computational memoization modified
  here. Its key comprises row, available rank, tail signature masks,
  residual-duty name, and history masks. For an empty duty the
  returned row is a deterministic function of the fixed table and
  those key components. Actual fractional cuts are applied by
  `trim` separately. Cache misses and hits produce the same row;
  building a row increments none of the six emitted counters.
* Other accounting counters (tested/offered) may change but are not
  read as control variables, and their only output belongs to the
  disabled standalone width-library main. They need not be merged.
  Recognized ambient globals isrc/jsrc/rank0 are not persisted by a
  fork, which is harmless: subsequent `parents` overwrites them
  before querying, and top-level `protect` saves them only to
  restore after running on its own fully assigned context.
* At the first subsequent pass `offers.clear()` executes before any
  new proof queries. names and checked are still empty in either
  implementation, so the ordered staged protection computation starts
  from the same semantic state. Later counters are accumulated in
  the normal serial logic.

Therefore each initial flag's Boolean result and six-counter contribution
is independent of prior flags, except for cache performance. Isolated
forks over disjoint contiguous slices preserve them. Ordered iteration
in the parent scans the identical flag flattening, checks shard
boundaries and strictly increasing indices, and appends failures in
the original global order. Previously inserted history cuts remain
first in their respective map cells, and each cell's failed alarm
vector order is exactly preserved. The map's key order is unchanged.
No worker changes the parent's later protection state. The parent
sums additive counters before emitting the original initial JSON,
and all following code is byte-identical. It follows that the
original raw semantic JSON and ordered `unresolved`/`fail` records
must agree, if the slices genuinely computed their stated results.
Wall-clock and worker-progress stderr are intentionally different.

## Operational scope / strict verification

Fresh shards in a new directory are supported by atomic rename only
after successful completion, checked worker exit status, validated
headers and ordered indices. The independent generator reproduction
above confirms the reviewed source is the intended transformation.
The serial and parallel prefix probes are useful runtime corroboration.

One operational limitation is important if resuming: the current
C++ accepts an existing shard when RESTART_LEGACY_RESUME is present
and its range/header/indices parse. The range check is *not* by itself
a cryptographic binding to the inputs or executable that generated
the cached result. At review time replay_phases.py rechecked all
rank/plan/current source/header inputs but did not validate such a
shard manifest nor recompile/revalidate the preview binary. A resume
should use only trusted shards from this same run, bound to the
actual compiled executable, generated source, input hashes (including
cut and p0..p6 files), worker count and sample/full limit. Otherwise
re-run the scan from an empty result directory. For robust arbitrary
resume files, also check accumulator additions for overflow; genuine
counter values from the frozen computation fit Int. This caveat is
about provenance, not parallel equivalence.

The wrapper additionally demands the original complete raw JSON hash,
the exact ordered pending list and unresolved-cell list, and the
independently replayed original forward and opposite-direction mark
audits; it then compares the reconstructed full legacy receipt.
These are the right substantive acceptance checks, not mere matching
counts. For separate later legacy-finalize invocations, robustly
re-check the pending-log contents / saved pending hash and both aux
receipts as well as the raw hash, or retain a trusted same-run manifest.
The parent should not treat a completed prefix probe or a partial
shard as a complete legacy proof.

Conclusion: no unsafe algorithmic divergence in the first-scan
fork/sum/ordered-merge transformation was found. Full verification
still requires the actual disjoint slices to run and match the
complete original legacy receipt, and separately the complete restart
supplement. Resume/binary provenance must not be confused with
mere header compatibility.
