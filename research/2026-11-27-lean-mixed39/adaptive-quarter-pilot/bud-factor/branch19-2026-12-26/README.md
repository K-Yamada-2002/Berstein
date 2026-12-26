# Branch-19 and four-word local repairs: Lean progress, 26 December 2026

This is the next stage of the independent formalization of the
[Astra numerical extension](https://github.com/K-Yamada-2002/Berstein/pull/127),
independently replayed and merged in PR #138. The numerical proof uses
nineteen ranks, four monitored words, 106,093 marked landing flags and
65 unconditional atom deletions. **The Lean interval is not extended
by this draft yet.** The previously completed rank-13 interval remains
the verified reach. The exact algebraic endpoint from PR #139 is also
a separate obligation.

## Kernel-checked mathematics

All declarations in `source/` elaborate with Lean 4.32.1
(`f054605aea4b840552cca2e725580bffd1e1b704`) and the same pinned
Mathlib `520045ab14e26149ee970e2e617ca04b09bde5d6`.
No additional axioms or admitted lemmas are used.

- `HazelBranch19`, `HazelBranchPartition19`, `HazelAtomRank19`:
  the actual two-arm branch monitor, charges, first-rank closure,
  closed atom partitions and midpoint membership. A shared endpoint
  may choose a certified atom; rank is attached to the atom.
- `HazelActiveRun19.ChunkChain.active_prefix_lt`:
  any active prefix of an actual rank-constrained chunk chain is
  shorter than its starting rank. Restrictions and zero-digit
  continuations are included. `prune_sound_chunk_chain` in
  `HazelRootSafety19` connects this to rank discharges.
- `HazelBranchWidth19`, `HazelFlagHeight19`, `HazelFlagCensus19`:
  width and exact height necessity for marked words crossing cuts,
  with the bounded long-move terminal-suffix condition. All four-digit
  continuations of the other arm are included, not a selected one.
- `HazelDuties35`, `HazelProtectRecursive19`, `HazelLongTerminal19`:
  simultaneous obligations, physical arm swaps, explicit rank
  descent of carried obligations, rejection of every new flag,
  and sound local proof-tree coverage. Long donors have an independent
  8-digit cap on each arm and a total bound up to 16; the geometry
  lemma is generalized in `HazelLongDonor`. The cached checkers
  prove equality to their pure counterparts.
- `HazelLocalArrival35` and `HazelArrivalReceipt19`:
  exact outer affine bounds, strict endpoint tests for the preimage
  of the still-uncovered part of a parent atom, width-ratio inversion
  and clipped child shape boxes.
- `HazelMarkedWords35` converts the four monitored exclusions to
  six ordinary digit bans using the checked synchronizing suffixes
  32, 231, 331 in the 42-state chart. `HazelGuard35` checks the
  seventeen literal outward bans without imposing them across the
  marked central 3.
- `HazelPad35` introduces a simpler padding argument: choose digit
  1 or 3, followed by 72 threes. The forbidden suffixes which block
  these two choices are mutually suffix-incompatible (kernel check).
  This works for every legal outward prefix, with no rank-specific
  cut or minimized-state enumeration.
- `HazelPath35.both_of_path` connects an actually realized
  admissible pair path avoiding the seventeen literal bans to both
  classical spectra. It uses exact physical growth and the
  radius-35 guard / unmarked-window splice, with rational ceiling
  4.31180159050316831821968748. The ceiling is slightly above the
  exact algebraic numerical lower reach. No claim is made that the
  required global corrected path has already been formally produced.

## Actual certificate executions

All counts below refer to actual accepted data, distinct from the
kernel-checked conditional theorems.

| Check | Result |
| --- | --- |
| Rank partitions (all 19) | 5,945,479 first-band records, 194,286,030 atoms |
| Residual complement (levels 5–19) | 2,134,049 original residual records |
| Exact distinct legal axes | 531,071; 599 continued, including 25 zero-digit continuations |
| Width necessities | all 7,153 records and the long-move 1/2-digit comparisons |
| Necessary marked flags | all 106,093 recreated **exactly**, plus 65 unconditional flags |
| Radius-35 guard | all 71 actual trees, 16,784 nodes |
| Complete first-band tree replays (ranks 9–19) | 189,259 records, 914,605 boxes, 2,593,611 accepted donor uses |
| Protected roots (phases 1–3) | 4,176 + 66 + 245 roots; 15,668 actual proof trees |
| Final-phase local-arrival exterior-cut tests | all 692 exact height, orientation, ratio and shape receipts |
| Final-phase successful **arrival subboxes** | all 164 actual local protection trees, plus 706 dependent child jobs |

Selected traces at every earlier rank 1–8 also passed (992 sample records total: 128 per rank except 96 at rank 5). The earlier rank sample logs are explicitly separate from complete
rank levels. Neither all 19 rank partitions nor all marked flags
imply all first-band **trees** have been accepted. The large replay
of ranks 1–8 is still incomplete. Phase 1–3 protection receipts use
the full flagged input and exclude every new flag. Rank discharges
are checked when requested, not counted as independent tree proofs.
The 164 arrival-subbox receipts are not proofs of the entire arrival
atom and are not the full inverse-parent cover.

Negative controls reject missing necessary flags, missing required
child protection, and false/missing/trailing guard trees. A direct
kernel reduction of the bulk manifest exhausted memory; the recorded
actual guard receipt is interpreter execution of the pure Lean
checker, not a kernel reduction of every data byte.

## What remains

1. Complete all the first-band trees of ranks 1–8 (5,756,220 of the
   original 5,945,479 records, before subtracting selected samples).
2. Port the complete inverse-parent census, substitution cover and
   local repair composition. The independent numerical inverse
   replay checked 964,620,563 boxes; the above local certificates
   are useful pieces, not an assertion that this inverse replay is
   already Lean-verified. In particular, the earlier 106,158 flags
   must be globally accounted for by the repaired policy.
3. Build the selected corrected infinite pair path and connect the
   first landing of each putative marked occurrence to the complete
   flag census and the actual repaired strategy. The finite path
   growth, active run, literal word and final height/splice lemmas
   are ready for that composition.
4. Close the exact algebraic equality-case endpoint separately.

## Reproduction

Use the ordinary chart and rows and the independently replayed #127
`lowres` and `bres` from the numerical merge PR #138. The chart
SHA is `8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd`;
the rows SHA is
`97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0`.
`lowres` and `bres` are pinned respectively by
`7f633d103575bce716f580c66daa387e47aba6cc73cea824787d24f62d13c858`
and `3f81a05b2bf7be8916d799b8fe843f592fa6e390abbf4ddd9cee9388e85a9935`.
Use the exact full flags of the #127 four-word replay, SHA
`ecae2636fa186bb0ce37c75db2fb705c95a858261b84d8d2fbc1177b00a22eea`.

The tools `make-first19.py` and `export-width-limits.py` expect the
prepared numerical layout `rank127/state/{rows,chart,lowres,bres}`
and `repo/` containing the pinned numerical revision. Place them
in a working `data19/` directory and run them. That preparation is
untrusted; the native partition, residual and width checkers verify
the results. Source and raw replay digests are in the two SHA lists.

Build the previous ordinary and rank-13 modules with the pinned
Mathlib and put their compiled directories on `LEAN_PATH`, then
run `tools/build-source.sh`. The native build helper uses the same
prepared dependency objects as the [rank-13 replay](../rank-2026-12-25/README.md).
It accepts CLI names progress, partition, residual, first, width,
flags, protect, protect-recursive, protect-phase, protect-long, and
protect-local. A native executable is an optimization of the named
Lean checker, within the same parser/compiler/runtime trust boundary.

Example calls (use absolute paths to fixed data; file names here are
the prepared input names):

    ./partition-native rows first19.txt
    ./residual-native rows first19.txt bres
    ./progress-native axis-progress.tsv
    ./width-native branch-width-limits.tsv
    ./flags-native rows bres branch-width-limits.tsv full-flags.txt

    c++ -O3 -std=c++17 tools/emitter19.cpp -o emitter19
    ./emitter19 chart rows 16 DIGIT_CAP ids.txt first19.txt RANK > trace
    ./first-at-native rows chart first19.txt trace ids.txt RANK full-cached

Here DIGIT_CAP=min(8,RANK+3). The full-cached mode checks the exact
first-rank ID set; selected-cached is only a sample. The protected root
emitters `protect-phase1.cpp` and `protect-phase-long.cpp` take the exact
recorded phase job files and emit untrusted proof DAGs. The latter
takes additional total digit limit and cutoff arguments (12,6 or
12,4). Check them with the matching protect-phase or protect-long
native executable. The final `arrival-pilot.cpp` is placed next to the
pinned numerical `local.cpp`, where its relative includes resolve.
Its first-pass/skip receipts must come from completed independent
numerical replay, not fabricated acceptance counters. Set
LOCAL_RESUME_FIRST, LOCAL_FIRST_RECEIPT, LOCAL_SKIP_VERIFIED,
ARRIVAL_LOG and LOCAL_JOB_LOG as documented by its source.
`protect-local.cpp` then produces child-region proofs from the actual
local job file. The local Lean checker matches the measured job
header with its independently checked exterior-cut receipt; this
still does not verify the parent inverse-cover enumeration.

The executable receipts are recorded under `receipts/`. The
large raw data can be regenerated from the fixed numerical inputs,
these untrusted emitters and the exact checked job lists. Do not
replace a successful exact receipt with a mere hash match.

All work is confined to this draft; main, numerical registry,
figures and upstream unchanged.
