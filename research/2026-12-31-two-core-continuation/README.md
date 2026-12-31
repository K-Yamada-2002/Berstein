# Two-core continuation to H2: independent ordinary replay, candidate only

31 December 2026. **This is a draft. The interval from H2 is not yet certified.** The public two-core candidate has exact noncentral ceiling

\[
H_2=(16867-107\sqrt{10})/3834\simeq4.31106841167500871452.
\]

The established main interval is unchanged at [4.311350055452570359,4.52]. The true endpoint and Berstein's conjecture remain open. H2 is the public candidate from the earlier [two-core diagnostic](../2026-12-30-two-core-diagnostic/README.md), not a result imported from an uncommitted local computation. All calculations here use the fixed public source and the pinned previous independently replayed rank cache. No Lean claim.

## Complete global stages 0–3

Eight disjoint same-stage slices have finished over the complete frozen 23,803-item residual from the ordinary partition. The exact residual counts after successive fully partitioned global stages are **4,377 → 1,421 → 919 → 788**. Every other response was accepted under the prior-response test against the entire frozen open list. Stage 4 is in progress. No final closure yet. `global0-audit.json` through `global3-audit.json` bind the exact full inputs, all raw output slices, and exact ordered next residuals. The reassembled receipt archive was separately audited for all four stages.

## Exact initial partition

The complete disjoint six receiver ranges process **all 1,167,207** flags. Independent generation matches the previous exact sorted input hash `3692d43c11ea4afdbe0fea172f4d7801ee187494c55a8e3b125958336da70787` in two implementations. The final received initial/ordinary and no-reuse supplement prefixes are combined in [global-initial-audit.json](global-initial-audit.json): **23,803** remaining obligations, exact sorted pending SHA256 `9d03fa49655452b94bbeb75b2fb9839ece75cd8cab647cb6addd271550e508a6`. No unprocessed receiver range, but nonzero unresolved obligations. This is not a closed cover. The full dual flag generation, guard, entry, exact whole-cell and ordered initial-prefix receipts are checked; the [proof audit](proof-audit.md) explains what would be sufficient for a certified interval, including substitution and compactness.

The uninterrupted initial scan and cold continuations were complemented by exact physical-past support (base language only), positive source coverage caching, grouped spans of identical flag type, and conservative budget refusals. Every positive response proves the original needed region, and every unsuccessful/unfinished item is accounted for in the residual list. These are not extra assumed hypotheses. The 15-two finite tracker is rebound to the pair language but remains conditional on complete pair coverage. The exact H3 guard, 1/1000000-coefficient entry check, and third-alarm census are recorded as a potential next, lower candidate, with no closed cover claim.

## A smaller context mask (noncentral guard only)

`source-context-guard.py` enumerates all 256 subsets of the first core's eight source contexts, keeping the second core fixed. The six contexts 8, 11, 13, 22, 27, 33 are necessary and sufficient within this family for the noncentral H2 ceiling; contexts 30 and 31 can independently be omitted. The other 252 masks have noncentral maximum strictly above even the previous E11 threshold. `source-context-ties.py` checks the four exact H2 ties by quadratic-field continued-fraction evaluation. This may simplify a future variant, but no central cover has been shown for any reduced mask.

## Reproduction and pins

Use a scratch directory with these siblings:

- `reserved/`: checkout of owner public pin `443542328f41d41fa0f630e4a5a6fd294cac20e4` with pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`;
- `berstein31/`: current repo public source for the previously independently replayed [rank instructions](../2026-12-29-restart/independent-2026-12-29/README.md) and [15-two tracker](../2026-12-29-twos/README.md);
- `rescache/state/`: old independently replayed chart, rows, bres, lowres, with exact hashes in the earlier [two-core diagnostic](../2026-12-30-two-core-diagnostic/README.md). Regenerate per the earlier rank instructions if no verified cache is available;
- `e11/`: copy [independent reserved proof source](../2026-12-29-reserved/independent-2026-12-30/README.md), with sibling symlink `resrun` pointing to it. Run its exact `prepare.py` at `reserved/`, verify all previous input hashes. `e11/normal.cpp` SHA256 `275cb47f3e6a853e967d77fe9e047f096db355894d4aabb21203f508a4c06df0` is the full generated earlier checker, not an input guessed from the proof result;
- `pair31/`: this package, including all scripts and immutable receipt archive parts.

In `pair31/`, run the earlier independent flag generators and plan construction:

```sh
python3 -BS short-comparison.py > /tmp/short-comparison.replay.json
python3 -BS independent-guard.py | diff -u independent-guard-replay.json -
python3 -BS implication.py | diff -u implication-replay.json -
python3 -BS alarm-pilot.py > /tmp/alarm-pilot.replay.json
python3 -BS independent-alarm.py > /tmp/independent-alarm.replay.json
bash make-plan.sh
cp pair.plan pair-live.plan
sha256sum pair-live.plan
python3 -BS entry-independent.py | diff -u entry-independent.json -
python3 -BS twos-pair-binding.py | diff -u twos-pair-binding.json -
python3 -BS base-shape-masks.py | diff -u base-shape-masks.json -
```

Elapsed fields differ in the exact flag/width replays; all substantive counters/hashes match. The base support is independently regenerated by two directed integer recurrences. The optional pair-specific support diagnostic `physical-shape.py` generates a large derived JSON, followed by `physical-masks.py`; it is not necessary for the accepted base-support pruning.

Generate sources in this same directory in the following dependency order: `make-pilot.py`, `make-full.py`, `make-shape-checker.py`, `make-bundle-checker.py`, `make-span-checker.py`, `make-positive-cache.py`, `make-bounded-initial.py`; then `make-supplement.py`, `make-noreuse.py`, `make-supp-fast.py`, `make-global-fast.py`. Verify the corresponding source SHA manifests. Compile `full-tree/research/2026-12-28-escape/pair-full.cpp` and the corresponding shape/span/positive/bounded variant with `g++ -std=c++17 -O3` to `pair-full.bin`, `pair-shape.bin`, etc. Compile the generated monolithic supplemental sources likewise to their matching `.bin` names. `run-*.sh` bind the full rank/plan inputs and exact target partitions; `PAIR_INITIAL_ONLY=1` requests just conservative initial checking. A cold resume receives the exact previously frozen remaining flags and explicit stage, never a modified global plan. The original ordinary/shape/supplement pilot receipts remain separate from any full range. The independent exact all-range verifier selects only its declared actual inputs.

Reassemble the immutable initial receipt archive and verify every member:

```sh
cat initial-receipts.tar.zst.part-* > initial-receipts.tar.zst
sha256sum -c initial-archive.sha256
tar --zstd -xf initial-receipts.tar.zst
sha256sum -c initial-members.sha256
python3 -BS audit-combined.py global-initial-manifest.json | diff -u global-initial-audit.json -
```

The exact complete initial pending count is 23,803, and complete stages 0–3 reduce it to 788. Restore the global stage archive similarly using `global-archive.sha256` and `global-members.sha256`. Reproduce stage 0: `python3 -BS audit-global-stage.py global-active0.txt 0 rebuilt-active1.txt global0-{0..7}` (the sorted reconstructed residual is byte-identical to `global-active1.txt`; only the output path differs from the archived command). Subsequent complete global supplemental stages use the *entire* prior residual set as the frozen list of open flags, then discharge disjoint slices. No partial stage can be treated as completed; `audit-global-stage.py` verifies exact whole input partition, deferral order and counts before a new stage. This draft keeps actual interrupted attempts distinct from completed proofs; new registry changes require all residuals to be discharged and the full mathematical argument. No change to upstream, figure, or established interval is made here.
