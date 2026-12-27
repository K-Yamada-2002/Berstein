# R26 shorter-envelope width-cover comparison, 27 December

Inputs: parent-certified R26 chart (67 states, 160 ratio slots, 128 height atoms), `W160/{chart,geometry,rows}`. This experiment writes no repository state and does not claim closed table or new intervals. All captures checked independently with `shape-product-bound-audit` using blank newline base rows (one newline for each of 1,436,480 base rows), then independent `core_hsp.py`. The numerical candidate local proofs are conditional on donor atoms and exact physical root/guard statements; all cores are empty.

Matched cold G1/S16/depth6/nine corner midpoint samples, 16,384 pops, 600-s cap. Bridge root row25374 atom24 physical pair 112212/12111211, same actual root as R11 row29854 atom24 across current B*. Lower row215194 atom64 physical pair 1122121/1211122, same actual R11 row259994 atom64.

R26 has 51 ordinary+16 two-digit menu states, 127 ordinary/159 total transitions; R11 had 60+21, 153/195 respectively. Possible chart rows drop from 2,099,520 to 1,436,480 (−31.6%). Maximum q hull width is unchanged (0.08208482962618) and average widths nearly equal 0.00635819 and 0.00637445. This is a language/finite chart simplification, not a narrowing of q hulls.

| chart and root | local blocks (all accepted) | proved atoms | wanted | missing | core |
|---|---:|---:|---:|---:|---:|
| R11 bridge, prior matched run | 6853 | 109223 | 289507 | 180284 | 0 |
| R26 bridge, order0 | 5689 | 86518 | 224437 | 137919 | 0 |
| R26 lower, order0 | 9460 | 143553 | 382999 | 239446 | 0 |
| R26 bridge, support-only | 5690 | 86534 | 224437 | 137903 | 0 |

R26 bridge deficit is −23.5% compared to R11 at this iteration count, but live local positives also drop. Relative proved fraction is 38.55% vs 37.73%, a modest increase; not a proof of dominance or a new interval. Both R26 roots remained undeleted. The deficit is distributed: top ten state-pair/sign categories are only 11.59% and 11.35% for bridge and lower respectively. Menu states52 and54 occur on most demanded pair types: in bridge they account for 38,304 and 39,301 missing-atom incidences; lower 58,816 and 64,210. They are both two-choice menus with relatively wide shape hulls (q widths .08208 and .03859). State counts double-count when both sides match; no impossibility inferred.

## Exact shape support

Seed physical past denominators computed by iterating q←1/(d+q), starting q=0 over the outward word: bridge states1 and12 with 17/46 and40/69, lower states10 and2 with29/69 and46/63. All seeds lie in their chart hulls. `shape_reach` BFS fine128 support is identical for both roots, 4,686 fine cells, 758/1,072 projected coarse16, and 1,361/2,144 projected coarse32. Independent Fraction verifier checks 360 maximal closed runs and 1,097 digit/zero-digit images and exact projection. The outer invariant support contains the actual denominator shape on every legal descendant path; it is not claimed to describe every possible q inside the projected coarse cells. The matched S16 support-only run produces just 16 extra local atoms, no additional wanted atoms, zero core. Its trace is identical to the unconditioned run through nearly all pops; this coarse support has negligible observed benefit. Both reach masks are hash-identical.

## Reproducibility

Use original prepared chart and source with `bind_hsp.py`, `shape-product-sample9`, `shape-product-bound-audit`, `core_hsp.py`, and `shape_reach`/`audit_shape.py` at the pinned baseline. Bindings list exact chart, geometry, base, executable, support and capture hashes. Paths can be relocated after hash checking, never substituted with other input. Local `alt-source/` copy of the prior search implementation changes only move_order to 2 and relocates the include of the same `run-mask.hpp` file. `census.py` reconstructs missing rows directly from capture target/dependency bits. The initial first-root replay failed only because the blank mask was NUL-filled rather than newline-filled, then spaces; corrected exact newline file independently passes all blocks. This is recorded in timing and does not affect search/capture hashes.

## Early-frontier and localized return diagnostics

The order-2-only bridge yielded 8,700 accepted blocks, 120,910 proved of 428,306 wanted; combining order 0 and order 2 via OR of whole conditional blocks yielded 200,568 proved, 610,511 wanted and an empty core after six erosion rounds. An alternative proof admits its own conjunction of donors, never a mixture of donor fragments.

A W80 regrouping retains every second existing ratio cut (no changed language or q hull), with root row12687 atom24; exact parent ratio bin [405196196437,411371370943]/2^40 lies inside [405196196437,417640654872]/2^40. Cold GC metrics are in early-frontiers.csv and figures. At 2,048 pops, W160 has 27,629 missing atoms; W80 has only 901 (67 blocks, 744/1,645 proved/wanted). This is a transient GC trough, not monotonic convergence. The original W80 capture and subsequent captures have independent exact geometric replay. Neutral saturation on the frozen donor set W, four move orders with atomic splitting, gives 46 additional proved atoms, 88 blocks, 790/1,645 proved/wanted and 855 missing, all independently replayed; depth8 yields zero additional atoms. No core.

Among 855 pending atoms in 19 rows, 743 lie in the single menu pair (55,54,parity1), 110 in (11,19,1) and two in (56,55,0). The depth4 all-donor outer screen excludes one physical chart sample (row609139 atom42) with independent Fraction verification; not a spectral gap. Excluding pair (55,54,1) from the base donor domain worsened the cold search (41,605 missing after 2,048 pops, 77,982 after 4,096; zero core).

## Targeted shape refinement and conservative donor rebinding

Only the 80 ratio rows of (55,54,1) are partitioned into GxG q-subcells, G=2 or 4; all incident donor bands copied into every selected subcell, every parent band into each selected subcell. An independent exact Cartesian audit checks the expansion, and geometric replay checks each local block. Rebinding then re-proves each block against its own conservative donor set and records only the actually used subset; failure would keep the original block. A separate verifier checks target equivalence, donor subsets, and rooted GC. No step can declare a missing donor proved.

| grid | conservative blocks | raw donor incidences before/after rebind | rebound + GC blocks | virtual proved/wanted/missing | projected proved/wanted |
|---|---:|---:|---:|---:|---:|
| G2 | 100 | 13538→6066 | 96 | 798/2676/1878 | 790/1645 |
| G4 | 148 | 121994→14774 | 108 | 810/4444/3634 | 790/1645 |

All blocks accepted in independent geometric replay both before and after rebind/GC (G2 100/96, G4 148/108). G2 neutral saturation at depth8 in each move order yields zero new atoms. G2 reduced dependencies in 61 blocks, G4 in 109. Although conservative expansion duplicates many incident donor obligations, exact rebind sharply reduces the blowup without adding physical coverage. Both remaining cores empty.

## Fixed-donor necessary direct-return screen

The strongest obstruction is to a direct return into *this frozen W*, not to the full subshift or spectrum. At a particular exact sample of parent qL,qR and ratio, enumerate all legal prefix pairs with total digit length at most d, optional final menu restrictions, both width orderings, all overlapping ratio bins and EVERY frozen W donor band (including unresolved ones); only the zero-progress identity/identity without menu is omitted. Compute an outward union of projected donor bands. If a target atom contains a point outside this union at even one permitted parameter sample, no uniform direct-return proof for that atom using this depth and frozen W exists. This necessary condition is stronger than a search failure but does not exclude a multistep expanding donor family, larger depth, a different chart or a different witness language. No uniform hole claimed for all actual parameter values.

Depth8: C++ screen excludes all 855 pending atoms (19 rows, 29 records), and independent Fraction re-enumeration of every exclusion passes (witness hash 09f0d53e0fece0cfc5ac9d8311567cba9c50e9b6eb85e6a54d440725bd39090d; exact rational witnesses internal to target atoms). Depth10: all 743 dominant menu-pair atoms in 10 rows excluded by C++ screen; independent Fraction re-enumeration of 32 selected midpoint atoms in two rows passes (witness hash 6e96d8cbd7fecc49244e0374d17d8b40ecae8f5256b4d36048cc8e8fc129dccc). Depth12 with the old subtraction-based fixed dyadic width fails "axis too small"; a conservative all-bin width relaxation finds no exclusions at row598379 (77 unresolved), so this failure alone has no negative significance.

### Stable direct width formula

For prefix Möbius map F_w(t)=(a t+b)/(c t+d) with determinant ±1, parent hull [m,M], past ratio q, and child hull [u,v], the width after normalization into the parent is exactly

    (v-u)(1+qm)(1+qM) /
    ((M-m)((c+qa)u+d+qb)((c+qa)v+d+qb)).

This follows by subtracting the two Möbius values symbolically before evaluation and using |ad-bc|=1; orientation is immaterial. All factors are positive. Use monotonic product/division bounds for uncertain hull endpoints, rather than subtracting two rounded normalized endpoints. In the necessary outer screen, use GMP rational products with outward rounding to 2^-60 units when subtraction relative uncertainty exceeds 5%; if the lower width remains zero, fall back to all admissible orderings and ratio bins. The depth12 tree has a relaxed endpoint check only for this outer diagnostic; it is NOT a sufficient-proof checker. Independent exact Fraction controls verify the formula on 2,000 randomized cases and a deterministic width ~6.99e-18 smaller than 2^-40. Row598379 at depth12 now has 1,319,988 direct-product evaluations, zero unresolved width lower bounds, 77/77 excluded. The independent 32-atom depth12 re-enumeration subsequently passed 32/32 (witness hash 132e96a237f156ddb138cf97fec57484244c90cc5d4ad94f0f609be77b9cffb2). See the sample32 audit JSON and log; the earlier status receipt is retained as the archive-freeze record, not the final status. The remaining 45 C++ exclusions were not independently re-enumerated. This formula may later be useful in a sufficient verifier as well, but that requires a separate exact proof and replay.

## Restart and exact replay

The complete restart archive includes W160 chart/root audit inputs, W80 chart/geometry/partitions, captures (all donor bits intact), exact receipts, original baseline executables and relocated source dependencies, and new source. Compact text package contains the small critical captures encoded as base64 and the chart/partition inputs. To generate blank base masks, write exactly 2*N*N*W newline bytes (never NUL or spaces); W80 = 718240, W160 = 1436480. See REPLAY.md for commands. Observed local work only: **no closed rooted core, no interval extension, no new spectrum gap**, and no endpoint or numerical ledger change.
