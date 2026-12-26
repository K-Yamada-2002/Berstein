# 2026-12-26 evening low-window discovery restart

Exploratory masks/checkpoints only. No new spectral interval or global gap. The independent structural/candidate proofs are in the separate verified package. Main pinned at 248cac3abf3c38da8c025a7d2d8cf5f4bccd92ae; upstream unchanged. All charts are W160, D128, T64, S16, total depth8 unless stated. All search times are actual wall times; runs overlap and CPU contention varied.

## Matched findings before fixed-W continuation

| candidate and search | physical root row | pops | checks | deletions | locally proved | missing | selected core | wall seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4.30 radius4 raw | 22552 | 4096 | 20749 | 3882 | 147979 | 115212 | 0 | 221.342 |
| same rooted S16 support | 22552 | 4096 | 20749 | 3882 | 147979 | 115212 | 0 | 412.741 |
| same midpoint necessary prune only | 22552 | 4096 | 16759 | 2533 | 84941 | 73671 | 0 | 122.923 |
| same midpoint prune + multiplicity preference | 22552 | 4096 | 5034 | 164 | 71518 | 274320 | 0 | 67.045 |
| previous + 16384 pops continuation | 22552 | 16384 | 23114 | 1002 | 358254 | 865079 | 0 | 276.107 |
| lower richer physical root, rooted support | 171359 | 4096 | 21737 | 4071 | 170130 | 118153 | 0 | 408.721 |
| source-specific restriction clones | 25752 | 4096 | 18680 | 3735 | 173301 | 130833 | 0 | 262.819 |
| 12-only restriction alternative | 19352 | 4096 | 18377 | 2906 | 148296 | 104810 | 0 | 99.444 |
| higher 4.3075 radius4 supported | 365118 | 9466 | 40790 | 7141 | 331950 | 136416 | 0 | 603.981 |
| old 4.30 midpoint prune, matched pair | 170558 | 4096 | 16603 | 2209 | 109984 | 88919 | 0 | 263.519 |
| new 19-ban union midpoint prune, same matched pair | 919358 | 4096 | 16817 | 2275 | 111693 | 83479 | 0 | 264.318 |

The old/raw and rooted shape-support checkpoints/deletions are byte-identical. Only one copy of that checkpoint is retained. Necessary midpoint pruning uses exact finite *outer* cylinder-pair counts at three ratio cuts and shape midpoints; zero count at an atom midpoint precludes that uniform atom. Multiplicity preference (minimum count at least 2 and at least 1/4 row maximum) is only an ordering heuristic; it reduces deletions but greatly increases new demands and is not recommended for continuing the current roots. No running-time claim from unequal concurrent loads. The exact independent audit of all 3,882 raw deleted atoms is in the proof package; it is distinct from the exploratory full-mask filter.

The 19-ban union has N=87 vs old 59, strict inclusion of actual source languages and modest (6.1%) lower missing count at the identical physical prefix pair 1121122 / 12112111, same atom64, physical band [4.3016747683912783095089411550231,4.3016757592789809281588683432142]. New chart canonical state33 shape31/74 (odd), state1 shape43/68 (even), ratio about .98058719, sign1. Old canonical state9 and state1. The union raw baseline terminated with exit137 (no checkpoint); it is not comparable.

The 25-ban high union (directory union431126) has 89 states and 48 independently guarded candidate physical roots under B*. The recommended near-frontier root row436634 atoms63–64 is 1122121 / 1211122, canonical wider state15 shape29/69 (odd), smaller state29 shape46/63 (odd), sign0, ratio about .91644291347. Conditional band [4.3117589606148260918...,4.3117611636886480632...], noncentral cap <4.311515503. No actual closure search was run on this chart. Another richer local candidate row432637 lies near4.311649.

## Recompile and resume

From extracted archive root, with standard C++17 compiler and GMP headers/libraries:

    g++ -O3 -std=c++17 solver/sparse-focus.cpp -o focus
    g++ -O3 -std=c++17 solver/frontier.cpp -o core
    g++ -O3 -std=c++17 solver/budget/sparse-focus.cpp -o focus-budget
    g++ -O3 -std=c++17 solver/pool/neutral.cpp -o neutral
    g++ -O3 -std=c++17 solver/pool/check-imported.cpp -o check-local
    g++ -O3 -std=c++17 solver/pool/verify_product.cpp -o verify
    g++ -O3 -std=c++17 source/preference_filter.cpp -lgmpxx -lgmp -o preference-filter

The budget variant counts visit/proof recursion steps and defers a timed-out terminal atom without deletion. It was introduced because a raw W-only restart stalled inside a single restricted proof before a checkpoint; a zero-budget control proves that the root remains pending, not removed. This changes discovery effort only, never accepts an incomplete proof.

For union matched seed (use the exact fixed mask/deletions, not the broad rows):

    cd union4300
    export HAZEL_GEOMETRY_MASK="$PWD/geometry"
    HAZEL_RESTART="$PWD/filtered27.bin" HAZEL_CHECKPOINT="$PWD/cont.bin" \
      HAZEL_TIERED=1 HAZEL_DEMAND_TIER=1 HAZEL_PRIORITY=1 HAZEL_TRIM=1 \
      HAZEL_REPAIR_INVALIDATION=30 HAZEL_POP_LIMIT=16384 \
      ../focus chart midpoint.rows 16 8 600 cont.rows filtered27.rows.deletions <<<'919358 64 65'

Every output is exploratory until an independently checked closed core and a guarded physical root binding are obtained. Candidate donor masks are not proof tables. Prefer a fixed-demand saturation/graft or a structurally different width-ratio/shape method to blindly appending more demands. Use the latest retained checkpoint only if its deletion file corresponds exactly; original plus continuation deletions must be concatenated.

For the zero-new-demand neutral capture and independent local replay:

    cd union4300
    export HAZEL_GEOMETRY_MASK="$PWD/geometry" POOL_VISIT_CAP=150000 POOL_TIERED=1
    ../neutral chart midpoint.rows filtered27.rows.deletions filtered27.bin neutral.pool 100000 400
    python3 ../solver/pool/audit-pool.py neutral.pool neutral.audited chart geometry - ../check-local 2
    python3 ../solver/pool/combine.py filtered27.bin neutral.audited neutral.grafted.bin
    ../core neutral.grafted.bin neutral.core.rows

The fixed-W pool captures only missing atoms, permits no new demand, independently replays recorded donor submasks, and merges accepted disjoint target subsets. A selected core does not certify anything unless every retained row is independently replayed. A zero core does not imply a true gap.

## Targeted necessary-hole and fixed-W tests on the matched union root

The frozen matched checkpoint's 83,479 missing atoms include 3,805 necessary finite sampled row holes at depth 3 plus 1,775 further at depth 4, all with independent Fraction replay. These are uniform-chart holes, not excluded spectral points. The exact witnesses are in the verified package. A targeted continuation starts from the audited graft, excludes those 5,580 known impossible atoms from the prior broad midpoint-pruned mask (along with the original 2,275 deleted atoms), and reconstructs the reachable captured graph: 2,684 of 4,892 live proof blocks retained before new search, 32,666 active atoms and 1,619 pending rows after garbage collection. This change removes unnecessary downstream obligations, but does not itself prove any interval.

The fixed-W neutral capture processed 36 high-consumer pending rows in 400.027s; 4,339 local queries, 220 visit-budget timeouts (deferred, not deleted), 203 captured local blocks, independently accepted all 203. The graft gains 2,058 missing atoms with **zero** new demand (83,479→81,421), selected core zero.

An independent budgeted root repair restricted to the original wanted mask took 482.846s, 456 pops, 18,047 checks, 4,196 sufficient-check removals, 299 query timeouts and 67 terminal deferrals (not removed). It ends with 89,699 active atoms, 86,161 missing, and selected core zero. Restricting the donor mask in this way did not close the root; some difficult proof obligations remain. The nonbudgeted predecessor attempt stalled before a checkpoint and was interrupted after >12 minutes; its partial output is not a comparable result.

## Sharper guard candidates for the next pass

The two live graph-only union charts are unchanged. The shorter 4.30 union candidate 11211/12111, row31512 atom63, passes an exact local inner-cover query under the current midpoint-pruned donor mask with 6 requested donor atoms in 2 rows. The higher union candidate 12121/112111, row826534 atom63, passes its exact local query under the broad donor mask with 6 requested atoms in 2 rows. Neither donor set has recursive closure; there was no actual rooted search on these sharper candidate roots. The independently verified graph guard, physical bands, and exact physical-root local-hole screen are in the verified package.

The targeted exact-hole continuation completed 8,192 pops in 209.660s: 24,240 checks, 3,206 sufficient-check removals, zero local budget timeouts, 220,341 active atoms, 190,539 missing, selected core zero. Initial exact pruning substantially discarded captured dependencies but the subsequent traversal grew the pending frontier; this is not a demonstrated closure improvement. No new interval. The first synthesis source was created at 22:07:13.080 JST, the last actual recursive run ended 22:52:18.005 JST (45m05 from source creation, ~47 minutes including initial review). Archival and combined proof replay follow separately.
