# Ranked Hazel continuation — 25 December 2026

This extends the [December 24 ranked pilot](../rank-pilot/README.md).
It does **not** change the published numerical interval, and it does
not yet verify the tiny rank-improved endpoint. The ordinary pre-rank
Hazel interval remains fully replayed as described in the
[fixed-table receipt](../hazel-replay-2026-12-24/README.md).

## Proof obligations now checked by the kernel

- [HazelRankFirstBound.lean](../HazelRankFirstBound.lean) enforces the
  actual `min(8,rank+3)` total digit cap of the December 23 verifier,
  and selects the **least** available landing rank, not a reset to rank
  13. The same selected donor pays the common rank drop. This corrects
  an omission in the earlier *partial formalization*, not a finding of
  a false numerical interval proof.
- [HazelRankPhysical.lean](../HazelRankPhysical.lean) produces growing
  real continued-fraction words using the same donor and bin; both arms
  grow without bound. Canonical swaps are tracked by the actual bin,
  not inferred from possible prefix equality.
- [HazelRankArm.lean](../HazelRankArm.lean) proves that each monitored
  physical arm's continued periodic digits are paid by that rank drop,
  including zero-digit restrictions; its phase and exact append are
  preserved across swaps.
- [HazelRankPartition.lean](../HazelRankPartition.lean) proves that the
  pure finite pack checks imply validity, monotonic cumulative masks,
  full rank-13 ordinary-row coverage, and coverage at **exactly the
  selected least rank** by a first-band. Combined with accepted first
  trees, these imply the capped ranked path premise.
- [HazelRankCached.lean](../HazelRankCached.lean) reuses the ordinary
  proof-carrying cache, proves equality to the capped pure checker,
  and proves the exact first-rank ID partition implication.
- [HazelRankExitReach.lean](../HazelRankExitReach.lean) and
  [HazelRankExitPhysical.lean](../HazelRankExitPhysical.lean) connect
  exact finite exit comparisons to the selected donor, using the
  chart's rational ratio floor rather than the coarser 1/12 bound.
  [HazelRankStartReach.lean](../HazelRankStartReach.lean) formalizes
  the corresponding finite start comparison interface. Concrete
  start/exit replay and the full word-occurrence composition are
  separate obligations.

All completed proof modules were elaborated with Lean 4.32.1 and
printed the standard axioms, no `sorryAx` or additional axioms.
The previous `checkAll` result still refers to the ordinary table;
do not substitute it for ranked first-tree acceptance.

## Complete first-rank **partition** check

The previously regenerated first-rank file
(SHA-256 `63b51e682d7715aae2117ea7d3c8f3637319c5437d586d488ceb74015db21aeb`)
was parsed by [HazelRankPartitionReplay](../HazelRankPartitionReplay.lean).
It reconstructs all 13 cumulative masks and executes the pure checks
above. The native Lean executable accepted every one of the 1,398,344
first-rank row records representing 71,423,449 monitored atoms. All
validity, containment, disjointness, closed-band union coverage, and
full maximum-rank tests passed. A shared-endpoint control passed;
three malformed local partition controls were rejected. See
[actual log](partition-native.log). This proves the input-pack
premises by executing the verified checker, **not** acceptance of all
1,398,344 first-band cover trees.

The rank cap was also added to the previous small pilot: the actual
rank-2 row and all 51 dependency rows at rank 1 still passed the Lean
interpreter. New [streaming first-band replay](../HazelRankFirstReplay.lean)
checks the *newly earned* bands, rather than cumulative targets. The
first 256 rank-1 rows, 64 rank-2 rows, and all five rank-13 rows passed
with the native cached checker. These are concrete controls, not a
claim of full batch coverage. The numerical and checker executable
digests are recorded in [build manifest](build-manifest.json).

## Reproduction and trust boundary

Start with the same pinned ordinary build and prepared rank inputs
as the previous [rank pilot](../rank-pilot/README.md). The scripts
and source modules here reuse the existing fixed table without
changing its source or accepted receipt. For the complete pack check,
prepare the ordinary table and the exact first-rank file, compile
the rank modules in dependency order, and execute:

    lean --run HazelRankPartitionReplay.lean /fixed/hazel-rows /fixed/first-rank.txt

This can be very slow under the interpreter. The recorded large pack
result was from native execution of the same Lean definitions, not
kernel reduction of the file. The full interpreter attempt was
interrupted to allocate resources to the ranked row replay. The
parser, compiler/native runtime, actual input digests and acceptance
logs form the operational trust boundary; mathematical soundness
is proved separately. The C++ first-band trace emitter is untrusted.

For a first-rank row batch, generate the emitter from the same
original-zero or tight-zero emitter used in the ordinary replay,
select a rank and a sorted ID list from the exact first file, and
use:

    python3 make-first-emitter.py /fixed/original-zero.cpp > first.cpp
    c++ -O3 -std=c++17 first.cpp -o first
    ./first /fixed/hazel-chart /fixed/hazel-rows 16 DIGIT_CAP ids.txt /fixed/first-rank.txt RANK > trace
    lean --run HazelRankFirstReplay.lean /fixed/hazel-rows /fixed/hazel-chart /fixed/first-rank.txt trace ids.txt RANK selected-cached

Here `DIGIT_CAP=min(8,RANK+3)`. The exact first-rank target is
reparsed and checked in Lean. The `partition-only` mode checks all
expected IDs for a rank and **does not accept any row certificate**.
A complete rank requires successful trace replay of every required
ID with no omission/duplicate, then the pure partition implication.

Remaining: every first-band cover tree (with a complete acceptance
partition), exact reach computations and composition into the full
19-digit forbidden periodic match bound, radius-34 noncentral
height and periodic-break padding/splice. The newer four-word
monitored landing repair in PR #127 is still a separate numerical
candidate and needs its own formalization.
