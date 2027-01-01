# Two-core continuation to H2: independent ordinary replay, candidate only

31 December 2026. **This is a draft. The interval from H2 is not yet certified.** The public two-core candidate has exact noncentral ceiling

\[
H_2=(16867-107\sqrt{10})/3834\simeq4.31106841167500871452.
\]

The established main interval is unchanged at [4.311350055452570359,4.52]. The true endpoint and Berstein's conjecture remain open. H2 is the public candidate from the earlier [two-core diagnostic](../2026-12-30-two-core-diagnostic/README.md), not a result imported from an uncommitted local computation. All calculations here use the fixed public source and the pinned previous independently replayed rank cache. No Lean claim.

## Complete global stages 0–4

Eight disjoint same-stage slices have finished over the complete frozen 23,803-item residual from the ordinary partition. The exact residual counts after successive fully partitioned global stages are **4,377 → 1,421 → 919 → 788 → 638**. Every other response was accepted under the prior-response test against the entire frozen open list. Stage 5 is interrupted at its explicit wall-time budget: 264 of 638 targets in auditable completed prefixes, 18 accepted and 246 deferred; 374 targets were not completed. This is a partial stage, not an updated residual ledger. The complete stage-4 residual remains 638. No final closure yet. `global0-audit.json` through `global4-audit.json` bind the exact full inputs, all raw output slices, and exact ordered next residuals. The reassembled receipt archive was separately audited for all five stages.

## Exact initial partition

The complete disjoint six receiver ranges process **all 1,167,207** flags. Independent generation matches the previous exact sorted input hash `3692d43c11ea4afdbe0fea172f4d7801ee187494c55a8e3b125958336da70787` in two implementations. The final received initial/ordinary and no-reuse supplement prefixes are combined in [global-initial-audit.json](global-initial-audit.json): **23,803** remaining obligations, exact sorted pending SHA256 `9d03fa49655452b94bbeb75b2fb9839ece75cd8cab647cb6addd271550e508a6`. No unprocessed receiver range, but nonzero unresolved obligations. This is not a closed cover. The full dual flag generation, guard, entry, exact whole-cell and ordered initial-prefix receipts are checked; the [proof audit](proof-audit.md) explains what would be sufficient for a certified interval, including substitution and compactness.

The uninterrupted initial scan and cold continuations were complemented by exact physical-past support (base language only), positive source coverage caching, grouped spans of identical flag type, and conservative budget refusals. Every positive response proves the original needed region, and every unsuccessful/unfinished item is accounted for in the residual list. These are not extra assumed hypotheses. The 15-two finite tracker is rebound to the pair language but remains conditional on complete pair coverage. The exact H3 guard, 1/1000000-coefficient entry check, and third-alarm census are recorded as a potential next, lower candidate, with no closed cover claim.

## A smaller context mask (noncentral guard only)

`source-context-guard.py` enumerates all 256 subsets of the first core's eight source contexts, keeping the second core fixed. The six contexts 8, 11, 13, 22, 27, 33 are necessary and sufficient within this family for the noncentral H2 ceiling; contexts 30 and 31 can independently be omitted. The other 252 masks have noncentral maximum strictly above even the previous E11 threshold. `source-context-ties.py` checks the four exact H2 ties by quadratic-field continued-fraction evaluation. Dropping contexts 30 and 31 removes exactly the literal words `23211312112` and `33211312112`. The independently checked rooted-product equivalence and shortest distinguishing prefixes in `reduced-mask-literal.py` show that the 31-ban language is genuinely larger than the 33-ban language, with all-2 padding distance still at most four.

### A next-digit refinement

One can weaken additional restrictions without raising the H2 guard. Keeping the six mandatory first-core contexts, test all thirty ways of allowing one digit after the two triggering words. Exactly six are safe: first core at states 11, 13 and 22 may be followed by 1; second core at state 7 may be followed by 1 or 2 and at state 18 by 1. Their union is also safe, with exact H2 ties checked in the quadratic field. The remaining 24 single omissions raise the ceiling strictly above H2. Monotonicity yields precisely 64 safe omission subsets within this family. The subsequent full 36-option classification in post-mask-tradeoff.py and post-mask-tradeoff-ties.py shows that restoring either or both optional first-core contexts does not change these six relaxations: all three post-digits at each optional context can also be allowed. Thus there are precisely 4,096 safe subsets of the 36 elementary source/post-digit omissions, with one unique maximal relaxation (all twelve safe omissions); the other 24 are strictly unsafe. This is a complete guard classification within this specified finite family, not a classification of arbitrary longer extensions. The refined literal language (36 bans, maximal length 17, 76 live monitor vertices, 189 edges) is an independently audited strict enlargement of the original; padding distance remains ≤4. See `post-context-guard.py`, `post-context-ties.py`, and `post-context-literal.py`. This is a guard-only optimization, and all central coverage for this weakened language remains unproved; prior full-language receipts cannot silently be reused for its newly permitted histories.

### A second-post-digit refinement and symbolic entropy

Refining the 24 remaining mandatory first-post restrictions by one more digit gives 68 legal elementary restrictions. Exactly ten can be independently omitted, their union still has exact H2 guard, and the other 58 omissions strictly raise it. There are precisely 1,024 safe subsets in this fixed second-stage family. The compact literal formulation has 55 irredundant-by-substring bans, maximal length 17, 99 live monitor vertices and 242 edges; every live state pads to the all-2 loop in ≤4 moves. Rooted products verify strict enlargement over the first-post language. All proofs are in second-post-guard.py, second-post-ties.py and second-post-literal.py.

Exact Collatz–Wielandt brackets from 300 integer iterations certify strictly increasing symbolic growth rates for the original, six-context, first-post and second-post languages (spectral radii approximately 2.92202037, 2.92206646, 2.92207320 and 2.92207703). This makes the progressively loosened guard objectively more permissive, not a claim about the continued-fraction Hausdorff dimension or central interval.

### Intermediate guard thresholds

The exact cap need not be H2. For the same 68 second-post restrictions, the unique maximal safe omission sets under rational caps 4.311075, 4.3111, 4.31112, 4.3112 and 4.3113 have sizes 11, 12, 14, 20 and 26 respectively. Each union passes with exact outward rational height upper bound, approximately 4.311070833, 4.311099292, 4.311107761, 4.311178204, 4.311232918 respectively; every individually unsafe omission exceeds the specified cap by a strict lower enclosure. All these ceilings improve on current E11. This offers several potentially easier intermediate central-cover targets rather than an all-or-nothing H2 closure. See guard-cap-tradeoff.py/json. No interval asserted.

### A search-order pilot (negative)

`make-flex-order.py` explores both possible next-arm choices when their widths are close, using exact candidate deduplication and retaining every original offer, rank, geometry and history test. It may omit candidates at a budget limit but cannot credit a false cover. On the same three hard targets (indices 150–152 of frozen `global-active4.txt`), the original stage 4, flexible stage 4 and ordinary stage 5 all deferred all three. Their individual raw logs and counts are retained; none is credited as an additional proof.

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

The exact complete initial pending count is 23,803, and complete stages 0–4 reduce it to 638. Restore the global stage archive similarly using `global-archive.sha256` and `global-members.sha256`. Reproduce stage 0: `python3 -BS audit-global-stage.py global-active0.txt 0 rebuilt-active1.txt global0-{0..7}` (the sorted reconstructed residual is byte-identical to `global-active1.txt`; only the output path differs from the archived command). Subsequent complete global supplemental stages use the *entire* prior residual set as the frozen list of open flags, then discharge disjoint slices. No partial stage can be treated as completed; `audit-global-stage.py` verifies exact whole input partition, deferral order and counts before a new stage. This draft keeps actual interrupted attempts distinct from completed proofs; new registry changes require all residuals to be discharged and the full mathematical argument. No change to upstream, figure, or established interval is made here.

## Cold continuation of partial stage 5

The seven original slices reached the wall-time limit, with no whole stage claimed. Reassemble the distinct global-partial-stage5 archive from its parts, verify both SHA manifests, and run audit-partial-global.py against the exact global-active5.txt and global5-slices.json. Its resume_ranges give each unprocessed suffix. Treat each saved *-prefix.json/.raw/.log as a prefix receipt and run the corresponding suffix using the original complete active list, same stage 5, and the specified bounds. Then audit the union of prefixes and suffixes with audit-global-stage.py. A new active list is allowed only after an exact complete partition; no prefix is a proof of closure.

## Evening update (supersedes the morning partial count)

The [evening cold continuation](evening/README.md) independently completes
stage 5: 638→593. Stage 6 has 586/593 complete target records (56 accepted,
530 deferred, seven unprocessed). The formal current active6 list remains
593, not 530 or 537, until its complete partition is audited. Exact physical
box and short-forward-donor diagnostics expose a particular second-core
rank deficit of one, and record local protection candidates for further
research. This does not close the central cover; the established interval
is unchanged. All new raw receipts, exact audit, and cold-resume ranges are
in the linked archive.

## 1 January update

[Stage 6 completed](jan1/README.md): 593 -> 533 with all previously missing
rows checked and complete exact disjoint audit. New stage 7 frozen list.
A third-post literal relaxation is strictly larger and preserves exact H2;
its guard is independently bounded with outward integer DP. It has no
central-cover certificate.

## 1 January contextual continuation

[Contextual repair and stage 7](jan1-context/README.md): the complete
frozen pass is 533 -> 531, and no global cover is closed. The independent
fixed-right local fiber theorem is on main (#202). A one-right-digit
rewrite repairs an entire failed source box for three incoming contexts;
the exceptional live-suffix context retains 67 exact partial-partition
leaves after necessary preimage trimming. Coupled moving-band overlap
gives independently checked additional local coverage. The actual
activated residual correction and all exact audit receipts are recorded.
