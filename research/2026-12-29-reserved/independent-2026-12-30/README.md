# Independent replay of the reserved eleven-rule extension

**Owner source:** `443542328f41d41fa0f630e4a5a6fd294cac20e4`; fixed upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. This audit concerns the extension to the exact (E_{11}) in the [parent proof](../README.md), not the rest of owner PR #152.

The numerical guide and registry may be updated **only** after the complete ordinary partition has been verified and its remaining obligations are a subset of the supplemental input. The [independent mathematical review](math-audit/proof-review.md) separately verifies the conditional finite-to-infinite implication, the exact height guard, entrance, reservation and final-cut inclusions. No Lean verification is claimed for this extension.

## Status

**Status: complete independent replay.** All seven disjoint receiver ranges account for 2,512,758 marks and 5,772 baseline cuts. Their 4,285 actual residual obligations exactly equal the pinned owner residual list and are a subset of the exact independently verified supplemental input; no residual lies outside it. The exact guard and entrance and the finite-to-infinite implication were independently checked. This proves the inward-rounded interval **[4.311350055452570359, 4.52] ⊂ L₃ ∩ M₃** in combination with the earlier overlapping interval. The registry and figure reflect this result. Not Lean-formalized; no claim about the true component endpoint.

The evening independent continuation ran from 22:00 to 23:23 JST (83 minutes), reusing the separately completed morning supplemental and prior rank replays. The final accepted primary replay needed several exact retries after memory exhaustion; failed runs are recorded but not credited.

## Pinned input and replay scheduling

The previous independently completed 19-layer rank replay is reused, not regenerated. Its SHA-pinned archive and entire manifest have been independently rechecked, as have all 12 freshly prepared files. The published [rank provenance](../../2026-12-29-restart/independent-2026-12-29/provenance.sha256) and original rank replay instructions provide the four unchanged input pins. The alarm list with 2,512,758 flags is unchanged relative to #177, as is the previously completed forward/landing audit; we regenerate the inputs rather than crediting only the saved counts. The final cut file has 5,829 constraints (57 new, 15 enlarged). The baseline ordinary input has 5,772 cuts and 265 reserved whole donor cells. All modified obligations are included over the final enlarged domains.

The heavy ordinary replay is decomposed by disjoint receiver row-ID ranges. Independently recreate all source builders in a scratch copy. Arrange the following siblings:

- `reserved/`: checkout of the pinned owner source, with its pinned upstream submodule;
- `rescache/state/`: the independently reproduced rank cache with chart, rows, bres, lowres and the full rank receipts;
- `resrun/`: copy the scripts in this directory and restore the raw receipt archive there (the scripts expect those exact sibling names).

Copy the receipt archive parts and the two SHA-256 manifests alongside the scripts in `resrun/`. Assemble `cat receipts.tar.zst.part-* > receipts.tar.zst`, verify `sha256sum -c receipt-archive.sha256`, extract `tar --zstd -xf receipts.tar.zst`, and verify `sha256sum -c receipt-members.sha256`. The immutable archive contains the actual completed supplemental outputs, complete and interrupted ordinary prefixes (explicitly distinguished), and frozen selected-batch inputs; live mutable work is not included.

From `reserved/`, run `python3 -BS ../resrun/prepare.py`. The four rank files and all newly generated inputs must match `input-hashes.txt`. The full original source's direct serial replay is also available under the parent README; it does not require the splitting or cache optimization.

From `resrun/`:

```sh
sha256sum -c input-hashes.txt
python3 make-shard.py
python3 make-shard-resume.py
python3 make-supp-slice.py
sha256sum -c archived-checkers.sha256
python3 bound-cache.py
g++ -std=c++17 -O3 shard-bounded.cpp -o shard-bounded.bin
g++ -std=c++17 -O3 shard-resume-bounded.cpp -o shard-resume-bounded.bin
python3 make-select-verify.py
python3 augment-partial-verify.py
python3 make-batched-verify.py
python3 allow-skip.py
python3 allow-chain32.py
python3 allow-batch-resume.py
python3 allow-post-chain.py
python3 make-32.py
python3 make-compact-grid.py
python3 make-packed-grid.py
sha256sum -c mesh32-sources.sha256
sha256sum -c compact-grid-sources.sha256
sha256sum -c packed-grid-sources.sha256
g++ -std=c++17 -O3 shard-resume-32.cpp -o shard-resume-32.bin
g++ -std=c++17 -O3 shard-resume-compact-grid.cpp -o shard-resume-compact-grid.bin
g++ -std=c++17 -O3 shard-resume-packed-grid.cpp -o shard-resume-packed-grid.bin
```

A full cold-free replay can run `run-bounded.sh` on each disjoint range listed in the final report, including the ranges covered by the archived prefixes. The bounded cache code changes only memo eviction between complete outer calls, not any coverage predicate, coordinate or donor admissibility. A selective cold continuation can omit only whole pending cells already belonging to the exact verified supplemental backing list; the target group containing any unproved item remains fully checked. A partially completed pass can preserve only positive whole-cell arrays already fully emitted. All source alarms, cuts, ranks and reserved donors are loaded and enforced in every run, including when only a selected target range is processed. Counters and raw deferral order need not match the owner's serial cache ordering, but every actual unresolved record is explicitly accounted for. No extra absent donor is inferred from omission. See the [proof review](math-audit/proof-review.md#selective-ordinary-continuation-backed-by-the-already-checked-supplement).

The lower-resolution last-stage probe can contribute only fully emitted positive whole-cell results; every remaining selected cell is retried at resolution 64. The lossless compact/packed grid variants preserve exact grid endpoints and the original checks, rebuilding or decoding every endpoint and comparing to the original calculation. The bounded-memory retries on disjoint batches preserve the full global inputs and use exact residual set equality at each handoff. An interrupted attempt never contributes unfinished output. These are representation and scheduling changes, not a relaxation of the coverage predicate.

## Supplemental replays from the morning session

The fixed 18,971-item amended plan was fully executed in a complete pass 0 followed by exact disjoint frozen-input slices at passes 1–6. The actual ordered deferrals (16,297) match the owner's SHA `a6926b587916b02ff5a1c60731a215c462e1934bf5ddf8393bbd651cd4bb3721`; total residual sequence 18,971→13,467→1,958→564→204→77→27→0. This is not a fresh full cross/UBSAN replay: the morning cross attempt was interrupted and not credited. For independent handoff verification (`normal-interrupted.raw` includes a complete stage0 object; its log contains the exact end-pass marker; later incomplete work is not counted):

```sh
python3 make-resume.py
for j in 1 2 3 4 5 6; do
    active=active-$j.txt
    if [ "$j" = 1 ]; then active=resume-jobs.txt; fi
    python3 verify-supp-slices.py "$j" "$active" s${j}a s${j}b s${j}c s${j}d \
       | diff -u stage${j}-reviewed.json -
done
```

The selected plan, old baseline residual and final-cut input are regenerated in `prepare.py`, with their exact digest. Each slice must include the full *same-stage* active list in `level` so that an old response may be reused only if discharged before the stage; splitting the execution does not make current-pass successes available to other slices. For the original full supplemental replay, see the parent README.

## Independent guard, entrance and exact partition checks

In `resrun/math-audit/`, run `python3 -B bind.py ../../reserved`, compare to `input.json`; `python3 -B literal-build.py`; `python3 -B audit-literal.py`; `python3 -B entry-cuts.py`; and `python3 -B twos-binding.py`. The base chart and literal contextual monitor are compared by complete rooted products. There are 211 possible variable digit-3 edges, 209 strictly below the cap, and two exact ties equal to (E_{11}). The two noncentral tails and radical arithmetic are reconstructed by CF matrices. Every state can reach an all-2 hub in at most four digits, the actual row 62405 is a strict entrance under all allowed small coefficient perturbations, and 72 cut additions/enlargements lie in the reserved set. The prior sixteen-2 stable-interior finite tracker was checked on main in #181; exactly the same 268 state-16 cells are omitted in both baseline and final cut plans, and none of the reserved cells touch that state. The complete E11 replay now discharges its conditional cover hypothesis. Other applications in the owner's `applications.md` are not asserted by this review.

To reproduce the independently accepted ordinary complete result:

```sh
python3 verify-batched-shards.py  \
  shard0aselect:shard0a-prefix.json:select \
  shard0bmulti:shard0bfinish-postchain-prefix.json:multi \
  shard1multi:shard1select-batch-prefix.json:multi \
  shard2cold:shard2-prefix.json \
  shard3a32:shard3aselect-chain32-prefix.json:select \
  pilot \
  shard3bmulti:shard3bselect-chain-prefix.json:multi \
  | diff -u ordinary-replayed.json -
```

The final `shards-pending.txt` is the sorted union of all remaining obligations, not an unverified remainder: every entry is in the fixed, independently completed supplemental plan.
