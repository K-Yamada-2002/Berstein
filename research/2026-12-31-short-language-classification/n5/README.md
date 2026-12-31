# Five-digit safe backgrounds: exact classification and larger high-dimensional languages

31 December 2026. Fixed main `92d338f73e217600475597cf36b237d01e5b2ee9`. (The numerical classification uses no external mathematical code.) This package extends the ordinary n≤4 background classification. Scope: reversal-symmetric SFTs of memory at most 4 (all bans length ≤5), containing the full binary shift on 1,2, restricted to the strongly connected component containing the all-2 history. All heights here are ordinary continued-fraction Perron heights on that background. **This is not a new spectral interval, a true gap, or a Lean result.**

| threshold | maximal actual 5-block languages | largest number of actual length-5 blocks |
|---:|---:|---:|
| 4.2 | 19 | 220 |
| 4.25 | 2 | 222 |

`refined-all-5-4.2.json` and `refined-all-5-4.25.json` have the complete classified live languages. Distinct maximal candidates are compared by actual edge sets (not differently written syntactic bans). For 4.2 the largest safe language (decimal mask `30423614405698866581847823882244`) contains **all four** maximal n≤4 languages previously classified at 4.2; translating their 4-block sets to 5-blocks gives 202, 206, 204, 208 old blocks, respectively; the new language strictly adds 18, 14, 16, 12. Its one-arm dimension is >.666 (exact pressure sign below), surpassing the maximum <.664 in the n≤4 class. The cap is <4.197602862707304. Its 13 reversal representatives of length-five bans are

```
11131 11312 11313 12131 13122 13123 13131
13132 13133 21312 21313 31313 31323
```

Include each reverse. Some length-five bans can be rewritten more shortly; the exhaustive classification uses actual length-five edges.

At threshold 4.25 there are two maximal languages. The first, 222 blocks, contains both maximal n≤4 languages at threshold 4.25 (strictly adds 9 and 5 actual 5-blocks), **with exactly the same sharp maximum B=4√10/3**. Its 12 reversal representatives are

```
11131 11312 11313 12131 13122 13123
13131 13132 13133 21312 21313 31313
```

The second has 221 blocks, sharp maximum 3√2, and is incomparable with the first; its 13 representatives are

```
11312 11313 12131 13122 13123 13131
13132 13133 21113 21312 21313 31113 31313
```

`containment5.json` checks all n4-to-n5 actual edge containments. Since all edges in the extracted graphs lie in one SCC, every added word has a bilateral extension; the strict inclusion is one of actual shifts, not merely written bans.

## Complete classification proof and independent replay

1. Any safe n-local component is determined by its actual length-n words. All retained edges must appear in the all-2 SCC. If every length-n subword of a finite word occurs as an edge of this SCC, the whole finite word is a path and extends bilaterally. Thus a fixed finite word centered at 3 with strict rational lower height >T forces at least one of its nonbinary length-n reversal orbits to be omitted. Binary words must remain.
2. On any current forbidden mask, form its allowed de Bruijn graph (history length n−1), and remove every edge not in the SCC containing `22...2`, by forward and reverse reachability. This *canonicalization* is monotone: a sublanguage containing the all-2 state cannot contain an edge removed by reachability, because its forward/backward paths to that state are also paths in the larger graph. It preserves every candidate safe sublanguage. Apply every necessary high-word clause by branching on removing one of the clause's missing bits (if the current mask already removes a bit, it survives unchanged). Canonicalize each branch, remove duplicate masks and any mask that strictly contains another forbidden mask. Induction: any allowed safe actual SCC remains contained in some surviving candidate after every clause. This is a classification of SCCs and does not require a global SFT to be irreducible.
3. Python discovery at 4.2 used 777 necessary clauses from centered radius-5 words, canonical branching and inclusion-minimal pruning (4 candidate SCCs after this stage). Three proved unsafe; refine by finding **all** unsafe legal central contexts in each such candidate, shortening the outward extremal arms to finite witnesses. Add these clauses globally and repeat. Fifteen refinement rounds, then 19 maximal actual SCCs, all safe. At 4.25 start with 193 radius-4 clauses and 267 raw minimal hitting masks; these project to three maximal actual SCCs (two unsafe), four refinement rounds yield two safe maxima. The discovery timings are not necessary to reproduce the theorem: the independently checked clause files suffice.
4. `scc_replay_input.py` independently verifies **every** listed finite strict lower height with a backwards rational recurrence from free tail [0,1], and reconstructs the mask of all its nonbinary length-5 reversal orbits. It streams only these verified necessary clauses. `scc_replay.cpp` implements the full canonical branching from an empty mask independently using integer-coded base-3 literal words, unsigned 128-bit exact bit masks, forward and reverse BFS, and explicit minimal subset pruning. It does not use the Python discovery graph, greedy extrema or cached candidate masks. All final masks match the claimed 19 and 2 exactly. The full replay took 5.30s and .18s CPU respectively in this environment. Since every final maximal SCC is independently safe, the finite family of necessary clauses is sufficient regardless of whether it exhausts all possible high words.
5. `cap_dp_independent.py` separately checks universal upper heights of every final SCC, without greedy extrema/witnesses. Initialize outward tail intervals [0,1] on every state, then iterate 128 times the extrema enclosure for each legal digit `1/(d+x)`, rounding outward on dyadic scale 2^128 using exact nonnegative integer floor/ceiling. Check every successive hull is nested; it remains an enclosure by induction. For each legal `reverse(l)3r` with histories length 4, map the boundary state's hull through the four-digit fractional-linear matrix and take the upper arm endpoints, which is valid since restrictions are length ≤5. All other centers have heights <4. Enumerate 53,671 legal center windows over the 19 SCCs at 4.2 and 10,277 over the two at 4.25. All upper bounds strictly below threshold; no unresolved candidate. This separate upper verification shares only the actual literal edge sets, not the earlier greedy maxima, clauses, or pressure arrays. Thus exact maximality is established within the stated class.

The sharp radical verification at 4.25 is independent of the finite interval DP. `sharp_cap.py` reconstructs an infinite maximizing continuation after every state history by the alternating greedy digit choice, detects a period in `(suffix, parity)`, solves its fractional-linear fixed point, and evaluates its prefix using rational arithmetic in Q(√10) or Q(√2). For each legal center context first bound both arms using 100+ initial digits; either its upper bound is strictly below a rational lower enclosure of the proposed radical, or the exact periodic expression is shown equal to that radical. At 222 blocks, 5234 contexts strict and two exact ties (reversed), at 221 blocks, 5040 contexts strict and one tie. At n≤4 both old maxima have the same 4√10/3 cap by this replay. These are *exact* radical equalities, not an inference from matching decimals.

## Pressure ranking at 4.2

Use finite positive-vector inequalities for continuant pressure, as in the n≤4 classification. At past ratio `r ∈ [0,1]`, a digit d transforms `r -> 1/(d+r)` and multiplies the q^{-2s} partition weight by `(d+r)^(-2s)`. On a closed mesh bin, successor bins and exponent weights are enclosed using exact rational endpoint arithmetic and integer power comparisons at scale 10^12. Every positive integer candidate vector is checked pointwise: lower transfer/vector ratio >1 proves positive pressure, upper ratio <1 proves negative pressure. The iterative normalizations merely propose vectors. The one-arm dimension bounds follow from these signs by finite graph-directed separated continued-fraction cylinders and the uniform relation between continuants and cylinder widths. There is no floating-point pressure claim.

All 18 *other* maximal SCCs at 4.2 pass the upper sign at .660 using mesh128. The 220-block SCC passes the lower sign at .666 using mesh256. Thus it is the only maximal SCC achieving the largest dimension (all other safe components not contained in it are strictly worse); no strict dimension statement for all proper sublanguages contained in it. This improves on the n≤4 maximal dimension bound .664. Exact results at .668-.670 and the 4.25 candidates are separate receipts. A larger pressure/dimension is a guide for a closed-cover experiment; dimension >1/2 is not an interval existence theorem.

## Reproduce

In a scratch copy of this directory, Python 3.10+ and C++17:

```sh
g++ -O3 -std=c++17 scc_replay.cpp -o scc_replay
for T in 4.2 4.25; do
    z=scc-5-5-4.2.json
    [ "$T" != "4.25" ] || z=constraints-5-4-4.25.json
    python3 scc_replay_input.py "$z" "refined-all-5-$T.json" > input
    ./scc_replay < input > replay-$T.log
    diff -u scc-full-replay-5-$T.log replay-$T.log
    python3 cap_dp_independent.py refined-all-5-$T.json "$T" | diff -u independent-cap-5-$T.json -
done
python3 containment5.py | diff -u containment5.json -
python3 sharp_cap.py maximal-4-5-4.25.json 10 4/3 | diff -u sharp-cap-n4-425.json -
python3 sharp_cap.py maximal-5-425-0.json 10 4/3 | diff -u sharp-cap-n5a-425.json -
python3 sharp_cap.py maximal-5-425-1.json 2 3 | diff -u sharp-cap-n5b-425.json -
python3 pressure-grid.py maximal-5-4.2-refined.json 128 64 .66 .67 .68
python3 pressure-grid.py maximal-5-safe-pilot-4.2.json 256 64 .662 .664 .666 .668
python3 pressure-grid.py maximal-5-4-4.25-refined.json 128 64 .65 .66 .67 .68
```

The C++ progress trace and final masks are deterministic; stderr timing is not compared. Pressure checks may overwrite the matching receipt file; copy the receipt before reproduction if comparing. The C++ independent verifier uses only complete necessary clauses and does not trust discovery's earlier branch order or reported candidate maximum. All generated files and exact proof scripts are hashed in `SHA256SUMS`. No external downloads or paid compute.
