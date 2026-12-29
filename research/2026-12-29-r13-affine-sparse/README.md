# Actual-hull affine seed for R13-B (29 December night)
This is **candidate search, not an interval proof**. Base main 5c7fb84d517f15ffb31a0a9762f3a78738b4ff47. The public original R13 round34 mask is bound to SHA-256 3a2dcb1528e362fafa0f4057c33f26e8331d7a9bbaa1a7d35e214bb5d0e0fb15. Restore source from the existing 2026-12-29-r13-context-restriction archive, and copy the scripts in this package into its unpacked root. Use the already generated true-hull B chart and exact ordinary state map. See commands below. No new forbidden word is asserted.

The old normalized coordinate at tail t is P(s,t;m,M) = (t-m)(1+s M)/((M-m)(1+s t)). New hull offset o=P(s,m';m,M), k=P(s,M';m,M)-o and reflected offset f=1-P(s,M';m,M). Each P is monotone separately in each variable with the others fixed, since the denominator is positive and its dependence on each scalar is fractional-linear. Thus the corners of the independent rational enclosure box suffice. k conservatively subtracts separate P bounds. Round bounds outward to Q=2^40. Clamp to [0,1] using known restricted hull inclusion. Full shape boxes are used. The independent per-atom audit reproduces the strict seed using exact Fractions over the already-rounded axis enclosures. Old ratio rho=rho_new k_L/k_R; split around 1 and use reciprocal when needed. For a reversed axis use f instead of o; swapping with sign 1 reflects the normalized coordinate. For each compatible old ratio bin, intersect inverse images of retained old runs under the bounds (strict seed), or retain any atom whose image may intersect at least one old run (permissive heuristic seed). The latter is deliberately an overapproximation and grants no proof credit. Both are subsequently tested using the same exact physical checker. Old-index baseline uses original lifted mask despite changed coordinate meanings; also heuristic.

B strict seed 460,715,210 atoms; permissive 510,419,626; original lifted index seed 488,145,933. All 11 root bands survive the permissive heuristic, with exact guarded conditional union [4.310836359469628143,4.311648145496025150]. Strict seed splits the lowest roots; exact conditional union has three components, largest starts near 4.31083635987672. Independent strict affine audit: 1,300 sampled rows, 451,865 exact per-atom compatibility queries, 185,395 retained atoms, 2,251 referenced original rows, all match.

Actual exact closure-check pilot on **identical** common target atoms selected by row mod 73, in true B hull chart: 36,656 rows / 6,147,661 atoms.
| donor seed | deleted | trimmed rows | exact queries | checker measured seconds |
|---|---:|---:|---:|---:|
| strict affine |3790|2220|43001|81.7438|
| permissive affine |1049|284|38011|5.14321|
| old-index baseline |1341|519|38552|24.8981|
All finish; no unfinished rows. This is exact local replay only, not a closed mask. Measured time varies with concurrent activity; query count and result deterministic. All 11 root rows independently pass their retained root targets (strict 1777 atoms, other seeds 1786), zero local deletions.

Sparse root-demand variant: start only from accepted root queries, recursively demand recorded donor dependencies. If a parent atom has not yet been proved, enqueue it. The existing root-repair traversal already treats missing captures as needing replay. The modified merge-lazy-sparse drops the requirement that a non-targeted parent have an earlier cache file; it copies only captures that actually exist. Missing proof remains unproved and is requested whenever reached. The modified root-repair-sparse skips formatting atoms in an empty output row, preserving the same output; initial demand matched the original byte-for-byte. All retained local replay proofs are still exact, and independent full replay of any final nonempty closed mask remains mandatory.

## Reproduction
From the unpacked earlier R13 archive with this package's source scripts copied into its root, link `repo` to an exact checkout of main at the pinned commit. Reconstitute original mask and B baseline:

```sh
cat repo/research/2026-12-28-r13-closed/mask-parts/rows.round34.zst.part-* | zstd -dq > stable/rows.round34
sha256sum stable/rows.round34
python3 context-chart.py lowerB 27:231 42:21
python3 true-hull-chart.py lowerB lowerB_true
python3 - <<'PY'
import json
open('lowerB_true/map.txt','w').write(' '.join(map(str,json.load(open('lowerB/map.json'))['R13_map'])))
PY
python3 affine-axis.py lowerB/chart lowerB_true/chart lowerB_true/axis.tight
g++ -O3 -std=c++20 affine-seed.cpp -o affine-seed
for mode in tight permissive; do
  extra=; [ "$mode" = tight ] || extra=permissive
  ./affine-seed stable/aux/chart lowerB_true/chart lowerB_true/axis.tight lowerB_true/map.txt stable/rows.round34 lowerB_true/rows.$mode $extra 2>lowerB_true/$mode.log
done
python3 audit-affine.py
g++ -O3 -std=c++20 -fopenmp lowerA/trim-tiered.cpp -o trim
python3 common-targets.py lowerB_true/rows.tight lowerB_true/rows.permissive lowerB/rows.round0 > lowerB_true/pilot.targets
for mode in tight permissive index; do
  mask=lowerB_true/rows.$mode; [ "$mode" != index ] || mask=lowerB/rows.round0
  python3 root-seed-audit.py "$mask" lowerB_true/audit.$mode
  python3 true-context-root.py lowerB_true/chart "$mask" lowerB_true/audit.$mode/roots.json > lowerB_true/audit.$mode/exact-guard.json
  for test in root pilot; do
    dir=lowerB_true/$test.$mode; mkdir -p "$dir"
    target=lowerB_true/pilot.targets; [ "$test" = pilot ] || target=lowerB_true/audit.$mode/targets
    OMP_NUM_THREADS=1 HAZEL_GEOMETRY_MASK="$PWD/lowerB_true/geometry" RISK_TARGETS="$target" RISK_DEP_DIR="$dir" RISK_UNFINISHED="$dir/unfinished" ./trim lowerB_true/chart "$mask" stable/aux/safe8-corrected.txt 16 8 2 1 0 >"$dir/trim.rows" 2>"$dir/trim.log"
  done
done
```

Use the exact generated `lowerB_true/audit.permissive/roots.json` to derive one root target per line (`row lower upper`). Compile root-repair-sparse.cpp as `root-repair`, merge-lazy-sparse.cpp as `merge-lazy-sparse`, apply-trim-fast.cpp as `apply-trim`. Generate the first root-demand with `./root-repair lowerB_true/rows.permissive 208 lowerB_true/roots.targets lowerB_true/sparse1/wanted lowerB_true/sparse1/targets lowerB_true/root.permissive`, then `bash sparse-run.sh`. The script records each full finite wave and temporary candidate. The final full check is still required.

## Complete root-directed rounds 1–10; interrupted full pass
The permissive first full pruning wave was deliberately interrupted because projected wall time exceeded two hours; it is **not** a full replay. At the final printed progress, 368,640 rows were tested, 153,219 fully retained, 215,421 trimmed, 545,454 atoms deleted. The file has 370,473 structurally complete capture records and one 816-byte incomplete suffix, discarded by complete-capture-prefix.py. Only the complete prefix is optionally used as oldest donor cache in subsequent root-demand repair. It originates from the same immutable seed and exact checker; the current candidate's retained donor spans are checked before use. All local protection still requires exact replay; no final closure.

Sparse root-demand rounds 1–10 finished normally and all target lists completed. Round 10 requested 175,185 rows / 3,630,428 atoms and removed 69,761, leaving 510,253,009 candidate atoms. Root demand at round 11 (not yet a completed replay) reaches 318,268 rows / 15,732,148 atoms, 247,068 repair rows / 6,560,510 atoms. All eleven root targets remained present through completed round 10. The full local coverage machine has not closed.

## A true-hull permissive experiment
This separate candidate has 484,794,773 atoms. Keep A's original state indexing (identity map to R13), hub 16 and 46 ordinary state labels (43 reachable), and use the old_map already in stable/aux/map.json. Generate the true A hull chart with true-hull-chart.py and then the same exact axis transport. Floating root search context-chain.py (cap 4.308910302014802, target 4.311575038801259) identifies twelve candidate roots; exact true-context-root.py checks their all-position guards and root spans as a continuous conditional union [4.308910302015167113,4.311888047710706788]. This is a potential 0.0026647 extension below current main. Exact local proof checks with S16 depth8 initially delete 5 of 2,149 root atoms; S32 depth8 also fails all five singletons. Removing the five leaves the same continuous exact union because of overlapping roots. All 2,144 retained root atoms again pass using the trimmed candidate. This does not imply closure.

Use lowerA_true/chart, lowerA_true/axis.tight and an identity map.txt of integers 0..55 with affine-seed.cpp permissive mode. Search using ROOT_CAP=4.308910302014802 ROOT_CHART=lowerA_true/chart ROOT_MAP=lowerA_true/map.json ROOT_ROWS=lowerA_true/rows.permissive python3 -u context-chain.py 4.311575038801259 lowerA_true/chain.affine.json 20. Validate the resulting proposed roots with true-context-root.py, create target atoms from their bands, run exact trim as for B. Apply the five deletions with apply-trim-fast.cpp; use root-seed-generic.py lowerA_true/rows.roottrim lowerA_true/audit.trim lowerA_true/chain.affine.json to intersect root bands anew. Repeat guard and local exact root checks. Sparse A then uses the same root-directed procedure, **without** B's optional prefix cache. No certificate closure claimed.
A sparse rounds 1–2: 99/357 repair rows, 7,871/16,765 target atoms, 37/92 deletions. One additional root atom in row 906195 disappeared in round2. The exact guarded candidate union after re-intersection has two components; largest still reaches from about 4.308910302297708 to 4.311888047710707, with a ~4.1e-12 conditional hole just below it. This is only a hole in the candidate, not a gap of either spectrum. A root first-line failure was a legitimate missing candidate atom; use refresh-A.sh to adjust root targets and independently recheck their guards before resuming later sparse rounds.

B round11 completed: 247,068 repair rows / 6,560,510 atoms, 113,860 deleted, leaving 510,139,149. Round12 demand 444,555 active rows / 23,274,831 atoms with 335,018 rows / 7,978,131 requested atoms. Exact B guard replay on the frozen round11 candidate still has all eleven roots. A rounds 1–8 completed; round6 left a ~1.17e-5 hole around 4.31183, which lies entirely above the current independently proven main endpoint. We therefore retained only the candidate component that intersects main and extends left. Nine root bands give candidate [4.308910302297707425,4.311829374014525053], exact guard replay through round8. Round8 requested 62,681 rows / 1,398,294 atoms and removed 32,434, leaving 484,730,561; round9 demand 120,645 active rows / 4,566,036 atoms, 102,110 rows / 2,351,990 repair atoms. Neither candidate is closed; these are local verification and quantitative direction-of-search results only.

A final complete snapshot at round10: 151,212 repair rows /3,445,310 atoms, 84,466 deletions, candidate 484,591,168 atoms. Exact replay accepted the nine root targets on the frozen mask as a conditional connected union [4.308910302297707425,4.311829374014525053]; this is a guard/entrance check, not closed coverage. Round11 demand reaches 254,972 active rows /11,278,428 atoms with 206,391 repair rows /4,247,767 atoms. Round11 was intentionally interrupted after a few thousand local checks; it is NOT an accepted round. Resume from frozen A10 using the included exact root list and merged cache records.

B final complete round12: 335,018 repair rows / 7,978,131 atoms, 167,817 deletions; remaining candidate 509,971,332 atoms. Complete exact local replays with no unfinished rows and merge new_uncovered=0. All 11 root bands remain, exact guarded conditional union [4.310836359469628143,4.311648145496025150]. Round13 demand 569,626 active rows /29,564,446 atoms and 417,553 repair rows /7,562,544 atoms; round13 intentionally interrupted after initial 4,096 logged target rows. It is NOT an accepted replay or checkpoint. Resume from frozen B12 only.

Study started 12:58 UTC, numerical work stopped 13:54 UTC, ~56 minutes elapsed (additional package/checkpoint preparation after that), actual exact checks and no paid compute. A10/B12 masks and all completed merged capture records are in the separate durable compressed checkpoint. The public source archive intentionally excludes large masks and raw cache. These experiments established improved local candidate selection and a sparse root-directed path, not a new spectral interval, true gap, or proof of impossibility. Full closed candidate still absent.

## Packaged source and independent review

The source/receipt directory referred to above is bundled as
`r13-affine-sparse-code.tar.zst` with [archive hash](archive.sha256).
Extract into a scratch directory, verify its `SHA256SUMS`, and use the
included scripts as described above. The larger actual captured masks
and dependencies are preserved as a separate private durable
checkpoint for continuity of this project's scheduled search; this
public bundle contains the full replay instructions and exact small
receipts, not the large search-state archive. A fresh observer can
regenerate the candidate from the public pinned R13 inputs.

The independent root review reproduced the frozen B12 and A10 root
guard receipts exactly; see [B12](independent/B12-root-replay.json)
and [A10](independent/A10-root-replay.json). In the context of the
main interval this remains an unclosed candidate, not evidence of a
new spectral interval.
The independent root rerun also reproduced the 1,300-row,
451,865 per-atom rational affine audit exactly:
[receipt](independent/affine-sample-replay.json).
