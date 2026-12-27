# 2026-12-27 all-SCC gap probes and strike selection ablations

Baseline main 9c5b89cf327f0d89558193e5d9283b7f70c1d7c8. Two fresh targets were selected for their proximity to existing model-specific obstructions, not randomly and not as assumed global gaps. No interval inclusion or global gap is asserted.

* 4.270052859 is strictly inside the second S6 local fixed-entrance exclusion [4.270052832380398,4.270052886931252] in the Dec24 record, not the first hole targeted yesterday. Starting from no bans, the all-recurrent-SCC search saved 52,392 strict words at its 5M transient product-state cap (last evaluated round 71). The separate literal successor/iterative Tarjan/dyadic verifier accepts every strike and reconstructs 914,060 raw/850,942 recurrent states and 1,947,301 recurrent edges. Radius 36 cap is strictly above target by 3.854722341e-10 to 3.854722376e-10. Actual 76-character periodic word has maximum 4.2700528593854722270312536262709144197388..., strictly inside the local exclusion.
* 4.311667731 is just above the strict high-union R11 noncentral cap (<4.311667731), below the currently established numerical left endpoint. The independent all-SCC run saved 62,629 necessary strikes at product resource cap (last evaluated round 65). Literal check accepts all strikes, 1,025,599 raw/952,983 recurrent states and 2,190,290 edges; radius 36 cap is strictly above the threshold by 1.137826322e-9 to 1.137826325e-9. An actual 74-character periodic word has maximum 4.3116677321378263225270817758830388655867..., below the separate low-frontier guarded candidate root. No implication of membership of either rational threshold itself.

Both periodic words are standalone common-spectrum certificates. The radius-50 independent Fraction reciprocal-recurrence check and periodic Möbius quadratic bracket check both enclose every cyclic position; their maximum brackets prove strict proximity and the range inequalities in compare-new.py. A periodic bilateral maximum belongs to M by definition and L because the one-sided periodic word's truncated backward tails converge along each phase. The local-model hole cannot be interpreted as a global gap; smaller genuine gaps are not excluded.

## Strike selection comparison

Fixed target 4.270052859, empty-start, exact arithmetic, rebuild L mode, max depth24, matched 50-round prefix. Standard chooses one minimal strike by balancing CF denominators and trimming. Variant shortest selects the minimum total length among all minimal pairs (tie highest exact lower bound). Variant Pareto returns every coordinatewise inclusion-minimal prefix strike along each selected finite extremizer; neither variant changes the criterion that a strict lower bound exceeds t. As the tail cylinder is nested, each lower bound increases monotonically with prefix length. A two-pointer traversal of feasible length pairs therefore produces the whole Pareto frontier; each pair gives a separately valid word. The source patches are relative to the pinned compressed-opt.cpp. Exhaustive pair enumeration checked all shortest/tie or Pareto outputs for 814 of 5,000 seeded random prefix/threshold trials having a strict above-threshold pair. Each output separately passed seed_bound.

| Variant | strikes after 50 rounds | recurrent literal states | exact radius30 upper cap above t |
|---|---:|---:|---:|
| standard | 6630 | 79902 | 1.724376414e-8 |
| shortest | 3720 | 36989 | 1.042080035e-7 |
| Pareto | 9942 | 116436 | 1.335237088e-8 |

The shortest variant has fewer states but significantly weaker cap at the same round limit. Pareto improves the cap modestly at a cost in states and time. Neither is a better proof of a gap. No duplicate or substring-redundant strike was found in either final set (Aho-Corasick string reduction independent of graph checks).

## Replay

Compile the pinned discovery and independent cap check from theory/verified/2026-12-26-recurrent-gap-sieve. The existing exact periodic checker files are in research/2026-12-26-periodic-points. From the data directory:

    ./check 4.270052859 local427.bans L 36
    ./check 4.311667731 union431.bans L 36
    python3 -BS <periodic-checker-dir>/periodic-audit.py local427-period.json 4.270052859 50
    python3 -BS <periodic-checker-dir>/periodic-matrix-audit.py local427-period.json 4.270052859
    python3 -BS <periodic-checker-dir>/periodic-audit.py union431-period.json 4.311667731 50
    python3 -BS <periodic-checker-dir>/periodic-matrix-audit.py union431-period.json 4.311667731
    python3 -BS compare-new.py

The large .bans files are restart data; no full table or external paper is needed to verify the periodic witness proofs. All arithmetic/candidate logs are retained separately.

### Depth scheduling (separate ablation)

Skip an even-depth pass if it has at most 16 newly struck words and the maximum upper grid value remains above the target; continue to the next depth, keeping the same exact per-strike test. The heuristic may discard valid candidate strikes and only changes discovery efficiency. At round50 from an empty seed (rebuild, depth24) the adaptive variant had 26,966 strikes/236,005 quotient states (literal replay 405,630 raw, 373,536 recurrent and 850,553 edges). This is about the baseline round64 level, not an equal-runtime comparison. All 26,966 words passed the independent radius30 cap audit. The cap remains strictly above the threshold by 1.813198651e-9 to 1.813198696e-9. The deeper physical witness and lack of gap are not changed by this heuristic; use it only as a future search scheduler. The shared-machine wall times of different runs are not comparable.

Shortest variant continuation from the fixed 50-round seed to overall round80 (30 extra rounds, max depth24) independently certified all 74,814 strikes. Literal states 1,268,334, recurrent 1,176,558, edges 2,685,800. Radius36 cap is strictly above target by 2.474664693e-10 to 2.474664728e-10. The extracted periodic word in short80-period.json is independently verified by both periodic checkers, also inside the same local S6 exclusion. The larger search yields a closer global spectrum witness but no gap. It is not an equal-cost comparison to a baseline run stopped at the product resource cap.
