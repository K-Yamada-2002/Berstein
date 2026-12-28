# Branch-19 local-policy closure, 28 December 2026 (draft)

Continuation of [27 December](../branch19-2026-12-27/README.md)
at exact #118 predecessor f3affaec0b4e6f6c07ec21cd6c6bc6ddf56fb949.
Numerical fixed input is the independently replayed four-word #138
19-rank state, **not** the much newer #154/#156 interval. The proven
Lean reach remains 4.3118997824499431300111733. No new interval or full
formalization is claimed.

## Kernel-checked proof structure

The important change is no longer to assume a separately chosen
globally safe infinite path or a bank whose future is presumed safe
by definition. A local total selector must return an actual
geometric donor, a closed landing atom, its effective first rank,
and the entire simultaneous set of carried and fired duties.

- [HazelAdoptedAtom19](source/HazelAdoptedAtom19.lean) and
  [HazelGridSpec19](source/HazelGridSpec19.lean): closed atoms at
  shared endpoints, whole adopted band, exact first rank and
  rank cost, uniqueness and exact parsed grid specification.
- [HazelBankJoint19](source/HazelBankJoint19.lean): all fired duties
  select the same protection job if the bank is unique per
  (row, atom); merely proving each duty independently is not
  sufficient. The actual 4,487 roots are unique and match all three
  previously accepted job lists, with nonempty duties.
- [HazelFullWitness19](source/HazelFullWitness19.lean),
  [HazelLocalSelector19](source/HazelLocalSelector19.lean):
  short accepted donors are also valid under the long checker;
  retain exact donor band limits, each arm's eight-digit bound,
  actual terminal-suffix condition, all active costs, and the exact
  selected child. Normal covers choose the whole bank job; protected
  covers carry obligations through their checked child jobs or
  rank/edge discharges, rejecting new fired flags. The two local
  coverage premises are named explicitly, and only reachable
  ready cells are required. No global path is an assumption here.
- [HazelLocalSchedule19](source/HazelLocalSchedule19.lean),
  [HazelScheduledDuties19](source/HazelScheduledDuties19.lean),
  [HazelChosenPath19](source/HazelChosenPath19.lean):
  recursively assemble the local choices into an infinite
  corrected path, and retain exactly the same chosen hands to
  construct its physical words. All finite future suffixes satisfy
  all starting and landing duties by induction, including
  orientation swaps and zero-digit restrictions. The two arms
  grow unboundedly by the earlier geometric growth theorem.
- [HazelScheduledPhysical19](source/HazelScheduledPhysical19.lean),
  [HazelScheduledStream19](source/HazelScheduledStream19.lean):
  finite suffixes are exactly the appended part of the actual
  physical word, and every outstanding and landing duty is absent
  from the corresponding infinite suffix.
- [HazelScheduleAvoid19](source/HazelScheduleAvoid19.lean),
  [HazelFirstCutFacts19](source/HazelFirstCutFacts19.lean),
  [HazelScheduledCut19](source/HazelScheduledCut19.lean):
  the physical chart state and possible restriction are distinct.
  Once each first cut satisfies its exact mark/rank/flag facts,
  the checked two root prefixes and all actual finite words avoid
  all seventeen literal bans.
- [HazelScheduledGeometry19](source/HazelScheduledGeometry19.lean),
  [HazelPrefixHeight19](source/HazelPrefixHeight19.lean),
  [HazelActualHeightTest19](source/HazelActualHeightTest19.lean):
  construct the actual growing physical suffixes at any chosen
  cut; their continued-fraction sum is exactly the preserved
  height. A genuine prefix and the actual legal tail yield
  its exact cylinder hull; its normalized coordinate is in the
  checked enclosing box. The necessary height test consumes
  the full marked remainder and an actual four-digit opposing
  continuation from that same realized pair.

The main conditional theorem is
[Berstein.HazelBranchEndToEnd19.both_from_verified_local_coverage](source/HazelBranchEndToEnd19.lean).
Given the verified base/rank pack, exact grid, checked bank jobs,
normal and protected local coverage, actual first-cut necessity
(EveryCut, implied by firstCutFacts), the certified entry and
radius-35 height guard, it proves membership in the classical
Lagrange and Markov spectra. It builds the chosen infinite path
from these local obligations instead of requiring it as input.
All declarations have clean kernel axiom reports
(propext, Classical.choice, Quot.sound, as applicable);
see [axioms.log](receipts/axioms.log).

**Still required:** full normal selected-cover acceptance for all
monitored lower ranks and ordinary unmonitored parent rows;
the 19 outstanding high-rank cells below (likely clipped arrival
rather than whole-atom protection); bind every accepted recursive
child job to the full local policy; complete the actual first-cut
width and atom/flag necessity joins, including the zero-prefix
root case (no input flags on entrance 62405). A conditional theorem
and native row receipts alone do not discharge these premises.
The separate exact algebraic endpoint and later history-conditioned
#154/#156 certificates are not formalized here.

## Exact native replay progress

Three data types are kept separate: previous geometric
tree acceptance, strict/hybrid flag acceptance on those identical
original tree records, and full long-hybrid geometric replay of
regenerated trees. The kernel theorem
HazelHybridFlagOnly19.hybrid_of_checked_and_bank combines the first
two for the same tree. Each hybrid still requires the actual future
to follow the entire selected job, now handled by the conditional
local-selector theorem. A previously unprotected original row is
rejected by the new native hybrid-only checker.

- **Rank 7 complete original geometric replay:** all 403,643 first
  records, 2,602,359 proof boxes, 7,649,240 donor records. The earlier
  interrupted second 100,000-row trace now passes in five disjoint
 20,000-row partitions; byte-identical raw reconstruction checked.
  Remaining 203,643 rows regenerated and accepted. All IDs exactly
  match the fixed first19 rank-7 list.
- **Rank 7 complete direct/hybrid partition:** 403,095 unchanged
  strict-safe rows (7,572,456 donor records), 384 unchanged
  bank-safe rows (58,289 donors), 164 repaired long-hybrid rows
  (4,710 boxes, 17,923 donors). Exact disjoint IDs, zero pending.
  [Partition receipt](receipts/rank7/partition-full.json).
- **Ranks 10–19:** 87,815 exact original rows; 87,796 now have
  selected strict/hybrid cover acceptance, 19 remain (rank 11: 2;
  rank 13: 15; rank 14: 2). Ranks 10, 12, 15–19 complete.
  Flag-only and hybrid-only check every selected original
  donation; raw archives match the prior data SHA manifest and
  every selected original record is byte-identical. All successfully
  regenerated long-hybrid rows passed, including one at shape
  resolution 32. [Partition receipt](receipts/high/partition-all.json).
- Further resolution 64/128 on the 19 residual high-rank rows
  did not close them. The attempted whole-atom repair of 26
  related unprotected cells at combined digit limit 16/cutoff 2
  was stopped before any requested root completed. It is not
  included in the accepted bank. Local clipped proof regions
  remain a promising alternative.

Together with #118's previous ranks 8 and 9, the selected-cover
method covers full ranks 7–10, 12, and 15–19, selected rank-1
prefix 65,000, and most of the remaining high layers. This is
not yet a proof of the entire rank-19 interval.

## Reproduction

Use the exact pinned inputs from the [26 December guide](../branch19-2026-12-26/README.md)
and the prior 27 December scripts. Lean 4.32.1
(f054605aea4b840552cca2e725580bffd1e1b704), Mathlib
520045ab14e26149ee970e2e617ca04b09bde5d6. Prepare the ordinary,
rank-13, branch-19 and Dec 27 dependency oleans on LEAN_PATH.
Build the new sources in the listed order with tools/build-source.sh;
the build log is separate from native executable receipts.
The actual fixed four numerical inputs and regenerated full-flags
match the already documented hashes. Reproduce the native geometry
rows with the previous replay-batch.sh, splitting the old
100k trace as indicated by the exact ID partitions to bound memory.
For the flag-only rule, stream all original rank-7 records in
increasing ID order via the included run-safe.sh. For hybrid-only,
compile HazelHybridFlagOnlyReplay19.lean with exactly the old
native dependency objects (same as HazelFlagOnlyReplay19, plus
HazelHybridCore19 and the new pure hybrid module).
For long repairs use the previous hybrid-long-emitter.cpp and
long-hybrid-native, the full flags and the exact accepted bank;
the combined digit limit is 16, shape resolution 16 or 32.
Audit scripts check the fixed original trace/ID SHA manifest,
same-tree byte identities, row counts, exact disjoint partition,
and unresolved list. The large raw trace files are reproducible
from the pinned numerical and Lean sources, not replaced by
hash acceptance.

The [chosen height theorem](source/HazelChosenHeight19.lean) further
attaches the necessary candidate-height test to the exact actual
orbit: the same normalized coordinate, chosen height atom, ratio,
shape, parity, and actual two suffixes yield candidateHeight=true.
The remaining width necessity and first-cut flag joins must now
be connected to this theorem. No claim of complete cut necessity.

Rank 6 has begun bounded native geometry replays; the first
100,000 of 616,495 records accepted on five exact 20,000-record
partitions (1,314,578 boxes; 4,012,347 donors). These are ordinary ranked geometry only, not yet
the direct/hybrid safety partition.
