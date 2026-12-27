# R11 bridge entrance search (2026-12-27)

Same R11 chart as the previous day's 81-state actual-language envelope, W=160, D=128, T=64, unit=2^40; physical entrance pair 112212 / 12111211. See roots.json for root 23 and root 24. Independent raw language/guard audit by the parent researcher covers both. Neither a physical entrance nor a local proof receipt establishes inclusion until closure of every demanded donor is verified.

Matched baseline and Lu–Tang clipped-corner variants, G1, S16, depth6, 16,384 queue pops, optimistic full rows, midpoint candidates enabled, single-process cap 900 MB. Four independent capture replays all pass, but closure cores are empty:

| atom | mode | checked blocks | local atoms | missing atoms |
|---|---|---:|---:|---:|
| 24 | base | 6853 | 109223 | 180284 |
| 24 | clipped | 6342 | 113008 | 192141 |
| 23 | base | 6421 | 105114 | 184645 |
| 23 | clipped | 7334 | 116052 | 190303 |

The clipping lemma changes which sufficient donors are used here, unlike the earlier matched short21123 fixture, but deficits increase by 6.58% and 3.06%. This is evidence on the bounded search, not a counterexample to the mathematical lemma or the language.

The exact seed shape coordinates are state 1 = 17/46, state 12 = 40/69. Independent invariant-mask audit at 4096 fine cells/state and S16 coarse slots passes 59,471 fine cells, 828/1296 coarse cells, 11,249 image checks.

Refining only the target grid to D=2048 yields an exact conditional fine root 385 in row 29854:
[4.3118015874321949722778849835746, 4.3118017030714323908987486131197].
This crosses B* with about 3.07e-9 on its left. The physical guard from the parent entrance applies. Fine root binding was recomputed from the original chart class and same literal words, and the finer chart is identical outside its D header field. At 16,384 pops baseline has 134,651 checks, 1,422,697 local atoms, 2,069,191 missing atoms; independent audit all 7,462 blocks passed, core empty. The missing width in coarse-grid units (129,324.4375) is about 28.3% less than broad root24 baseline, not an interval extension.

Routine searches were bounded and did not claim a new result. Use original R11 roots/geometry from the envelope package. For the fine variant regenerate chart and binding using `python3 -BS fine_binding.py /path/to/Berstein/research`, create 2,099,520 lines of '0 2048' for full candidate mask, and use empty lines for independent capture auditing. Work from the patched clipping/discovery sources in the accompanying Hexagon ablation package. Example commands:
```
export HAZEL_GEOMETRY_MASK=/path/to/r11/geometry
PRODUCT_MIDPOINT=1 ./discovery chart rows 1 16 6 29854 0 0 24 16384 180 24-base.bin
PRODUCT_MIDPOINT=1 CLIPPED_CORNERS=1 ./discovery chart rows 1 16 6 29854 0 0 24 16384 180 24-clip.bin
./audit chart empty.rows 24-base.bin 0
CLIPPED_CORNERS=1 ./audit chart empty.rows 24-clip.bin 0
PRODUCT_MIDPOINT=1 ./discovery fine-chart fine-rows 1 16 6 29854 0 0 385 16384 180 fine385.bin
./audit fine-chart empty.rows fine385.bin 0
```
Use root atom 23 for analogous second runs; source file lists exact same chart/hash from previous R11 envelope. Local certificates with exit status 2 indicate no closed result.

## Coarser ratio mesh, support and small frontier

W80 (same exact 2.42 logarithmic span) binds the same physical root band to row14927, bin−33, atom24. At 16,384 pops: 50,160 checks, 130,899 local atoms; 8,123/8,123 local blocks independently accepted; 204,667 missing (+13.5% vs W160 raw), no core. W160 root-specific support yielded 117,242 locally proved atoms, audit 7,107/7,107, missing 199,215, no core. Its midpoint sample was chosen in a retained support cell, not simply the unrestricted hull midpoint.

The W80 run transiently compressed after precisely 2,048 pops. Exact repeat establishes 71/71 accepted blocks, 678 atoms, 843 missing across 19 rows, and root locally proved. Neutral saturation with fixed wanted set and four move orders at S16 yielded +60 accepted atoms, missing 783 and no new demands; orders 1–3 added none. Rebinding to S64 verifies all 91/91 blocks; two neutral orders add none. Three fixed-W rewire modes (proved-only donors, exclude missing heavy pair, exclude entire heavy pair) re-proved 41/47/47 targets but did not reduce the actual root-reachable deficit. Relaxed heavy-pair replacement re-proved all 44 directly affected blocks with alternate donors, exact audits pass, but deficits rose to 1065/1056. A small OR-of-AND MILP selected among 136 independently accepted alternatives, 239 missing-atom incidence classes, 969 constraints; solver reports optimal at original 783 deficit. Selected capture audited 91/91, no core.

Independent finite depth-4 outer hull exclusion across nine exact shape/ratio samples per missing row performed 562,248 rational rectangle comparisons for all 783 missing atoms. Of the 671 missing atoms in the heavy pair (64,63,sign1), none excluded by these samples. One atom, row852659 atom42 (65,64,sign0), was shown impossible for uniform coverage by the chart rectangles at the lower/lower/lower sample, with exact rational witness in w80-exact-holes.json. This is a local uniform-row impossibility, not a global spectral gap.

Targeted repair: re-prove only the two direct consumers of the excluded atom after removing that atom from the wanted donor table. Both re-prove in fixed W (mode5), and under the relaxed tiered variant (mode6). Each rebuilt 91-block capture passed exact independent audit, all 738 target atoms unchanged; wanted1521→1520 and missing783→782. An exact finite set comparison finds no new demand and exactly the excluded atom removed. Both cores empty. This is a genuine local repair but not a new spectral interval.

The midpoint pruning exact integer-run rewrite was matched against the original fine-root run at all 16,384 pops: captures byte-identical SHA ecc71ac615b04b7a252518777f7cd1a2059dcb98531ae7963cc4ab435d1e72bb. The old loop checks D*l<=z*Q and (z+1)*Q<=D*h; the equivalent integer run is [ceil(D*l/Q), floor(D*h/Q)). Four thousand exact randomized cross-comparison controls passed. Concurrent wall time 147.8 vs153.0s is not evidence of a robust speedup.

For portable replay decode *.bin.xz.b64 with base64 -d | xz -dc, check CAPTURE-SHA256SUMS. Regenerate W80 chart with `python3 -BS w80_binding.py /path/Berstein/research`. The chart geometry file is identical to W160 and generated by the R11 envelope package. Compile rewire*.cpp in this directory (same source rewire-product.cpp and run-mask.hpp). Example:
```
python3 exact_holes.py w80-chart w80-optimized.bin 4
g++ -O2 -std=c++17 rewire-hole.cpp -o rewire-hole
CLIPPED_CORNERS=1 ./rewire-hole w80-chart w80-rows w80-optimized.bin repair.bin 5 64 6 0 120
CLIPPED_CORNERS=1 ./audit w80-chart w80-empty.rows repair.bin 0
python3 optimize_choices.py optimized.bin w80-s64-graft-1.bin w80-rewire-0.bin w80-rewire-1.bin w80-rewire-2.bin w80-relaxed-3.bin w80-relaxed-4.bin
```
Set HAZEL_GEOMETRY_MASK to the exact R11 geometry path prior to search/audit. w80-rows contains 1,049,760 lines of '0 128'; w80-empty.rows the same number of empty lines. The independent audit is from the separate clipping-corner ablation package, and every result cited here was independently replayed. No interval ledger changes warranted.
