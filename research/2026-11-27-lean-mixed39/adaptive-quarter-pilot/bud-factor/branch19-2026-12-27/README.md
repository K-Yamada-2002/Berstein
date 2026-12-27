# Branch-19 Lean continuation, 27 December 2026 (draft)

This follows the [26 December index](../branch19-2026-12-26/README.md)
and uses the numerical #127/#138 state without changing the certified
interval. The previous completed rank-13 Lean reach remains
4.3118997824499431300111733. **No new interval** is claimed.

## Kernel-checked advances

- `HazelCutSafety19`, `HazelPhysicalCut19`, `HazelLandingSafety19`:
  a physical marked start either crosses a cut or is blocked by an
  earlier root condition. Nonempty prefix walks agree before and after
  a restriction; zero-digit restrictions do not belong to the physical
  word. The complete marked cut is in the finite candidate census
  once the checked length condition applies. All fired landing duties
  must be respected; an unconditional deletion cannot be protected.
- `HazelResidualCensusSound19`, `HazelInverseCensus19`,
  `HazelCutResolution19`: exact first-rank atom membership implies
  residual membership at each lower level; explicit closed inverse
  ratio/bin and lower parent-rank bounds. The actual marked remainder
  in a rank-constrained arm forces the required flag by the necessary
  width/height tests and the complete flag census. A protected landing
  then excludes that remainder. These are mathematical implications,
  not a complete inverse cover.
- `HazelPathStream19`, `HazelSuffixStream19`,
  `HazelRealizedCoordinate19`, `HazelPairChunkChain19`:
  realize the actual pair path before assuming marked-word avoidance;
  the shifted tail stays in the legal state's exact hull given legal
  finite prefixes of unbounded length. Recover the row's real normalized
  height coordinate from the realized physical sum and actual shape and
  width ratio, including parity reflection. A finite paired ranked
  chain gives both physical one-arm active-run bounds with canonical
  swaps. The globally corrected choice of path and all remaining
  geometric obligations are still to be established.

All these declarations were elaborated by Lean 4.32.1, pinned Mathlib
520045ab14e26149ee970e2e617ca04b09bde5d6; print-axiom logs show only
`propext`, `Classical.choice`, `Quot.sound` as applicable. No admitted
lemmas or additional axioms.

## Concrete replay progress (native Lean)

- Entire rank 8: 205,337 first records, 1,431,795 proof boxes,
  4,012,012 accepted donor certificates. Together with prior ranks
  9–19, ranks 8–19 now complete.
- Rank 1, contiguous first 65,000 records: 65,000 boxes, 2,162,058
  accepted donors. Rank 7 first 100,000 records: 739,184 boxes,
  2,264,795 donors. These are selected batches, NOT full input
  partitions; a later rank-7 100,000-record trace was emitted but
  the replay was killed, so it is not counted.
- Phases 4 and 5 of the old local repair: exact re-emission of
  13,909 and 7,922 arrival receipts, 4,177 and 6,067 successful
  local roots, 69 and 16 discharged numerical pending cells. The
  recorded old pass outputs agree exactly. All 4,177 and 6,067
  local protection trees passed the parameterized Lean checker,
  respectively with 1,538 and 5,444 dependent child jobs. The
  missing-child controls were rejected. Phase-4 13,909 exterior
  comparisons and exact logged parent context bindings all
  passed the Lean checker; independent exact context/duty audit
  joins both full phases to the actual input rank grid and flags.
  The remaining full inverse-parent enumeration and replacement
  coverage are NOT proved by these local receipts.
- An independent tally joins every refused flag and every phase
  job: 4,807 initial refused flags on 4,577 cells, exact disjoint
  phase accounting. All 4,487 whole-atom job requests in phases
  1–3 agree with the previous actual Lean job lists. The pure
  incoming-pair census before early refusal has 2,098,923,270
  pairs and agrees with the numerical first-pass count bounds.
  This is not a proof of covering all inverse parents.

## Alternative: direct safe first-rank covers

`HazelDirectSafe19` proves the stricter donor and cached-tree soundness.
It is enough to produce a tree covering the actual requested first band
whose selected donations never fire the complete input flags; one need
not prove rerouting for *every possible* original parent hand. This
strict sufficient test may fail even for a valid row. The independent
screen of the actual accepted trees found:

| Input | Checked rows | Rows with any potentially fired flag in a selected donation |
|---|---:|---:|
| rank 1 first batch | 65,000 | 143 |
| rank 8 full | 205,337 | 258 |
| rank 9 full | 101,444 | 113 |

The direct untrusted search filtered fired atoms from candidate donors
and preserved the old rank and digit cap. It reconstructed 128 of 143
rank-1 flagged rows at S16 (15 remain), and 238 of 258 rank-8 flagged
rows at S16 plus two at each of S32 and S64 (16 remain). Permitting only
fired duties already included in the prior *whole-atom* protection bank
reconstructs all 16 residual rank-8 rows at S16; for rank 1 it recovers
5 of the 15. The hybrid soundness lemma requires that the chosen future
really follows the corresponding accepted bank protection, not an
unverified assumption that a marked flag is harmless. Unconditional
deletion is never accepted. The actual direct/hybrid replay results
are tracked separately below; coverage discovery alone proves nothing.

## Reproduction

The native replay and exact source/data pins inherit the [26 December
reproduction](../branch19-2026-12-26/README.md). All large fixed numerical
inputs must match its chart, rows, lowres, bres and full-flags hashes.
Use the private working tree layout from that reproduction: numerical
state at `rank127/state` and `rank127/run`, previous Lean data at
`restored/data19`, this stage's tools at `work19`, and new Lean sources
at `new36`. The archive manifest / raw-data hashes bind the actual
large traces separately; use the tool scripts or regenerate the traces
rather than treating a hash alone as acceptance.

`tools/arrival-pilot-early.cpp` sits beside the pinned numerical
`local/local.cpp` to resolve the relative includes. It adds a
context log and a stop-after-phase option; the exact skip lists
are produced by `phase-census.py` from the independently completed
numerical replay. Use `run-arrival-phase.sh 4` and `5`.
`protect-local-parts.cpp` is the previous untrusted local emitter with
shape/limit/cutoff parameters. `HazelArrivalParts19` separates shape
resolution 16/32/64 from 64 ratio knots and verifies each closed cut;
`HazelProtectLocalParts19` accepts the matching exact job census and
local proofs. The stronger geometry implication checks are recorded
separately and do not establish the inverse cover.

`replay-full.sh` and `replay-batch.sh` stream untrusted first-rank
proofs to both a compressed trace and the pinned native Lean checker.
Only successful complete selected-partition receipts are counted.
`audit-tree-flags.py`, `direct-emitter.cpp`, `hybrid-emitter.cpp`,
`merge-direct-trace.py` and `run-direct-zstd.sh` implement the new
direct selected-tree workflow; the kernel soundness and actual native
acceptance are independent of the discovery scripts.

Do not merge this ongoing Lean branch, change the numerical registry,
or promote any incomplete coverage to an interval.

### Additional exact direct-cover checkpoints

The rank-1 selected direct-safe replay has completed all 64,985 rows
(64,857 unchanged clear trees and 128 regenerated), 65,013 boxes and
2,161,663 accepted donor records. Fifteen original selected rows still
need the hybrid or protected clipped-arrival strategy (five are already
regenerated by the hybrid discovery). No rank-1 full partition is claimed.

For rank 8, the exact disjoint ID partition is 205,079 original clear
trees, 242 regenerated strictly safe trees (238 at resolution16, two
each at32/64), and 16 regenerated hybrid trees. The mixed checker reads
the explicit per-root shape resolution. A cheaper flag-only checker
now separates checking *every selected donor's* no-flag condition from
replaying an already verified identical geometric tree. The kernel
theorem `HazelFlagOnly19.direct_of_checked_and_flags` combines these
two acceptance premises for the same tree. This avoids unnecessary
geometric replay for the 205,079 unchanged rank-8 rows. The flag-only
executable is valid only when bound to the exact original accepted
trace and exact selected row IDs. No geometry proof is inferred from
its flag count alone. The subsequent direct mixed/hybrid/flag-only
actual receipts are tracked separately from the discovery partition.

The new generalized exterior-cut checker accepted all 7,922 phase-5
arrival conditions and their exact context bindings as well as all
13,909 phase-4 conditions. Additionally, phase4's **entire 13,909
logged axis/width endpoint bounds** are implied by the independent
Lean `axisAt` enclosures, with exact parent segment, ratio-knot and
parity bindings checked. This strengthens the local arrival geometry
trust boundary but does not supply missing inverse cover enumeration.

### Completed direct/hybrid rank-8 partition

All 205,337 first-band row IDs of rank 8 now have exact local
cover acceptance by the alternative strategy, in a disjoint
partition: **205,079** unchanged trees (old full geometry acceptance
and complete native flag-only replay of 3,905,169 selected donor
records), **242** regenerated strictly safe trees (58,536 boxes,
108,041 donor records), and **16** regenerated hybrid trees (1,390
boxes, 3,378 donors). The latter use the exact already-accepted
phase1–3 whole-atom protection bank and require the chosen future
to respect that protection. The combined receipt and exact input
hashes are in `receipts/rank08-direct-partition.json`. The original
unsafe-row negative control was rejected; no new interval is implied.

The flag-only parser uses a linear adjacent-ID test rather than
quadratic duplicate removal. Its proof combines only identical
original tree acceptance with the new all-donation flag predicate.
The old rank9 whole-tree receipt plus the flag-only replay accepted
101,331 unchanged rank9 rows, with 1,507,864 donors. Rank1's five
hybrid repairs passed the native checker, in addition to its 64,985
strict direct-safe rows.

All **21,831** phase4/5 exterior cuts, parent context checks, and
stronger independent axis-enclosure implications now pass the
Lean native checker. All **10,244** local subbox protections and
6,982 dependent child jobs pass, separately from the prior phase6
164 local protections. The full inverse-parent coverage (for the
parts still needing inverse repairs), remaining rank partitions
and global path construction stay outstanding.

### Longer safe repairs (no obsolete small-rank digit cap)

The strictly short direct donor bound is a sufficient *original*
first-rank proof restriction, not a mathematical necessity for a
corrected safe path. The new `HazelHybridLong19` checker retains
`rankBandCheck` and the independent long-donor geometry, at most eight
digits per physical arm and sixteen combined. Any long hand must pass
the existing `terminalOk` check, which bounds internally starting
terminal active suffixes by two. The hybrid bank rule still protects
every fired duty. The kernel proves the selected donor and tree
soundness without the previous small-rank cap.

The ten remaining selected rank1 rows resisted the stricter depth-eight
direct search. The long hybrid emitter reconstructed all ten at
resolution16, and the native Lean checker accepted all ten (10 boxes,
489 donors), including the checked terminal-suffix condition.
Thus the entire selected 65,000 rank1 prefix has a local covering
partition: 64,985 strictly safe, 5 short hybrid, 10 long hybrid.
This is not all 869,006 rank1 rows, nor a global path construction.

For rank9, the flag-only check leaves 113 of 101,444 original rows
requiring repair. The native direct mixed check accepted 106 repairs
and the short hybrid check accepted 5. The remaining two were
reconstructed by the long hybrid emitter; its exact native result
is recorded separately when available.

The long-hybrid rank9 native check subsequently accepted its two
remaining rows (124 boxes, 368 donors). Exact disjoint identity
accounting gives **all 101,444 rank9 records**: 101,331 unchanged
flag-only plus previous geometric acceptance, 106 regenerated strict,
5 short hybrid and 2 long hybrid. The exact rank1 prefix and rank9
partitions with receipts and hashes are in
`receipts/rank01-rank09-direct-partition.json`. Together with rank8,
this demonstrates the alternative local-cover method on two **full**
rank layers and one selected prefix. Protected-bank selection,
remaining ranks, nonmonitored ordinary parent rows and the actual
globally corrected path are still required for the interval.
