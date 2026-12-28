# Mixed-coefficient sliced projective cells: matched exact local comparison

28 December 2026 JST, base Berstein main `d5e72329918810d1e5167b3db1b202c044108632`. Upstream pin `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` was not changed. No spectral interval, new endpoint, unrestricted spectral gap, or globally closed table is claimed.

## Setting and method

Use the strict projective framework from [the preceding projective cover](../2026-12-28-projective/cover.md), but with the four-word reflection-symmetric background
`1312,1313,2131,3131` (sharp background maximum √165/3, as in [maxima.md](../2026-12-20-width/maxima.md)). Start from memory-one future-language quotient with the two alternative next-digit restriction menus {2,3} and {1,2}, exactly as in the existing real-width chart. This gives 7 ordinary and 8 terminal states. The restriction states have a subset of an ordinary source's next-digit edges; all permitted edges go back to ordinary states. A zero-digit move may enter a genuine terminal restriction on one or both arms; no zero-digit recharting or identity move is allowed. Thus at most two successive zero-digit moves can occur before at least one digit grows.

For local chart coordinates X, Y the equation is PX+QY+GXY=Z, normalized by P+Q=1. Each chart is a rational Möbius map selected from the shape and tail extrema using source/setup.py. The exact coefficients are in the JSON, not inferred from the floating discovery. Let R=R_j P+R_i Q, S=2^32. The usual cell has a Q bin, bound |G| <= R/S, and t band with Z=t+Gt². Replace the whole G bound by one of K bins
```
 (2b-K) R <= K S G <= (2(b+1)-K) R,    0 <= b < K.
```
This is still six homogeneous linear inequalities in four coefficients. The Q and height planes are unchanged. Each cell is a bounded convex 3-polytope with eight vertices after P+Q=1. This permits exact clipping; unlike uniform whole-G atoms, different mixed bins may retain different t bands. If exchanging the arms with sign -1, reverse the G-bin index as well as the t bands. If a whole nonempty family is eventually closed, the original infinite-path proof applies: zero moves are acyclic, the selected equations are uniformly nonsingular (P,Q>1/6, |G|<1/30 and bounded Z), both prefix lengths diverge by the chain-rule derivative ratio bound, and the compact limit satisfies the starting equation. This is a conditional soundness argument, not a claim that the present family closes.

## Exact local obstructions and improvement

Two frozen donor masks on the W16, D64 full-G chart:
- four-test.mask: 7,200 rows, 401,776 atoms. Corner sample stabilization (depth4, nonzero steps only).
- four-fast6-at22-23.mask: same chart, 388,114 atoms. Later 3x3 sample search at total length cap6, allowing genuine zero restrictions; snapshot after pass10 (zero-based). Neither is a verified closed mask.

First, of 564 sampled absent atoms in the latter mask, 167 have a **necessary geometric hole** at a stated rational parameter point: finite legal tail hulls exclude the corresponding bilinear equation. A second focused census of 1,011 atoms that survived the old corner mask but had been dropped by the later mask finds 3 such holes with the finite depths tested. See receipts/four-holes*.json. These are not claims that the remaining atoms are realizable. The outward dyadic calculation uses rational Q,G,t and exact Möbius bounds followed by monotone binary search over sorted right intervals. An independent checker reconstructs the words using literal forbidden-word matching, uses exact Fraction tail hulls with J=[1/4,4/5], and verifies the parameter membership and exclusions. It accepts all 167 (150 at depth4 and 17 at depth6; 15,976 left-cylinder checks) and all 3 in the focused sample (depth6; 1,261 checks).

Second, there is a **matched strict local gain** against precisely the same frozen donor mask (four-fast6-at22-23.mask), without assuming the mask closed. Take the first 250 atoms in the focused census; for every atom try four equal G subdivisions. On 90 of 1,000 subcells (39 distinct parent atoms), a finite list of allowed moves into the original donor mask covers the whole subcell, including padding in Q and t by 10^-5 and in G/R by 10^-4. The exact clipping checker and the independent three-plane-intersection checker accept all 90 (1,161 fragments in the latter). The source and all accepted move lists are retained in receipts/four-local-core.txt. The other 910 are unproved, not necessarily false.

For 38 of those parent atoms (87 of the 90 accepted subcells), the *original unsliced full atom* cannot be certified against that same donor mask with the same move cap: 64 explicit rational points of the unpadded original cell have no allowed legal return at total length <=6, including all zero restrictions and both axis orders. The proof exhausts every legal word pair with every available terminal restriction, substitutes exactly into the child chart, and checks each possible target cell at closed boundaries. The independent implementation enumerates words by literal syntax, derives the child bilinear coefficients via corner evaluation of the cleared expression, and checks both arm orders at width ratio 1/2. It independently checks 1,827,207 moves and all 64 witnesses. Thus these 87 slices are locally certifiable even though their unsliced parent atoms fail under identical donor conditions; this does NOT establish recurrence of the donor mask or any positive spectral interval.

Of the 87 matched passing slices, 15 use at least one zero-digit restriction, and 9 use only zero-digit restrictions (252 recorded hints total). A particularly transparent example is row 1551, atom 27: both ordinary chart states are the suffix 2, sign +1, last Q bin. Mixed quarters 2 and 3 pass using just the two possible next-digit restrictions (left to state 9 = {2,3}, or right to state 13 = {1,2}); no digit is read on either arm in those recorded offers. Yet the full atom includes an exactly checked negative-G point with no move of total length at most 6 into the identical donor mask (54,284 moves exhausted). Thus the useful effect can occur even before a digit is consumed: the restriction gives a different projective chart and selects future geometry according to the current mixed coefficient. The zero-step rule remains acyclic and is not sufficient by itself for infinite continuation.

### Adaptive refinement on the same 38 parent atoms

On exactly the 38 parents with an independently certified full-atom non-return witness, subdivide the G coordinate further while keeping the same Q and t bins, exact chart, donor mask and legal move depth. All accepted subcells below passed both exact replay implementations, and each finer grid contains every previously accepted coarser cell. No fallback transfer was needed.

| G bins K | Exact passing cells | Fraction of equal mixed bins | Independent three-plane fragments |
|---:|---:|---:|---:|
| 4 | 87 / 152 | 57.24% | included in the first 90-cell audit |
| 8 | 194 / 304 | 63.82% | 1,937 |
| 16 | 412 / 608 | 67.76% | 3,851 |
| 32 | 850 / 1,216 | 69.90% | 7,684 |
| 64 | 1,722 / 2,432 | 70.81% | 15,357 |

The fraction is a count of equal normalized-G bins with *full* Q and t coverage, not a physical height-set measure. Since the grid is nested, retain the successful coarser slices and split only their unresolved siblings. The exact same accepted region on the K64 grid can then be represented by just 179 disjoint-interior accepted leaves: 87 quarters + 20 eighths + 24 sixteenths + 26 thirty-seconds + 22 sixty-fourths, instead of 1,722 uniform cells (about 9.6 times fewer accepted cells). The exact coverage portion is 861/1216, and includes no claim about the remaining region. Every adaptive leaf is already independently verified as one of the corresponding full-grid cells. The replay checks exact leaf partition equivalence by expansion to the finest grid. This is a reason for localized adaptive mixed slicing rather than uniformly multiplying every row by 64.

A separate controlled check of the 3 focused-census hole atoms against the *older* corner donor mask finds 7/12 quarter-G local covers, each independently verified. This is not contradictory: a return into an unclosed donor mask is no realization theorem.

## Discovery trials, conditional only

The short four-ban family has many safe binary-prefix candidate roots. For a pair of binary prefixes a,b, all other 3s occur past the root. Contrast each with the genuine bilateral background obtained by replacing the central 3 and opposite arm by twos: its inward tail agrees through the fixed binary root, so the noncentral height is at most the background maximum plus q_n^-2 (the continuant denominator of the prefix). The finite graph admits a path to the all-two loop; a realizing infinite pair could therefore be pasted into isolated increasing blocks to obtain an ordinary Lagrange value as in the existing guard proof. The actual realization is missing. The candidate entry scan substitutes the physical linear height equation into projective chart cells, intersects rational half-lines, and applies the conservative binary-prefix guard. In the sliced W8 D48 K4 candidate, e.g. root 11211/12111 yields [4.3028233801085545,4.3064675679351625] in a surviving sample cell (exact rational endpoints in receipts/four-sliced-root.log). These are approximate displays of a conditional band, not verified spectral intervals.

Floating corner or 3x3 sample masks are heuristic. The W8 D48 K4 sliced sample stabilizes at 586,948 atoms (initial 662,400) after 16 passes, using depth5 and zero restrictions. Full polyhedral clipping with padding at depth5 removes atoms in successive passes (stopped after 5 completed rounds, 480,117 remained); no closure. Removing the parent padding and raising the cap to six still pruned 586,948 -> 578,597 -> 564,362 after two completed rounds; stopped without closure. The stopped mask is retained separately. Other bounded controls include an unsliced 3x3 depth6 search, two quantized chart variants for broad past-shape intervals, short ordinary-state return core with depth8, and six-ban background. The logs distinguish stopped search from verified impossibility.

## Exact replay

From the root of the pinned Berstein checkout:
```sh
bash research/2026-12-28-mixed-projective-slicing/replay.sh
```
All proof checks use Python standard library and exact integer/rational arithmetic; no numerical mask-generation stage is required. The implementation reuses existing cover.py or planes.py separately where stated. The independent no-return and finite-hole checkers do not call the primary incidence checker. The discovery remains optional floating computation and does not enter any exact conclusion.

## Archived reproduction files

The source files, small receipts and frozen input subsets of this
exploration are supplied as the public experiment.tar.zst file in this
directory. Verify archive.sha256, then extract the archive in this
directory (zstd -dc experiment.tar.zst | tar -xf -).
The original source README and internal SHA256SUMS are included.
Use the exact pinned checkout and replay instructions therein.
