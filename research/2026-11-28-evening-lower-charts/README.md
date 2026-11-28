# November 28 evening: shorter grammars at the next left seam

The verified main result at the start of this run (post-#43, `ecf294e`)
is `[4√1302/33, α] ⊂ L∩M`; no registry or figure should be changed on
the strength of an open bitmap here. The fixed proof input from #43 is
`c8d405e7451c8605b46434428c399c6e85020cd7`. Its DAT has SHA-256
`08e5d17013fcb9b6ddf398952111551b08db2ea2cf2af212ab43471c7efd8f82`
and its accepted bitmap
`c186ca5a33c9b58b852fb73a748dd5c94a4e7efc35d4b76f7705951c24ae71e4`.

## Change in hypothesis, not just candidate depth

Two grammars were tested on the **identical** physical target
`[4.37021402, 4.37373]`. Both have the same attained background guard
`(194+150√23)/209 = 4.370214011946928…`. There are 42 and 35 distinct
guarded roots, respectively, in the initial exact candidate joins. The left
endpoint in the target is rational and slightly higher than the guard;
the upper endpoint already lies in the accepted interval. All joins and
endpoint inequalities were replayed independently using exact arithmetic
on the named *provisional* masks; none of that implies successor closure.

| Name | Additional restrictions beyond 1313, 3131, 21312 | Sides | Geometries | Pair moves | Legal geometry transitions | Paddings |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| short8 | 31113121 and its reversal 12131113 | 46 | 2116 | 29633 | 14870 | 484 |
| short5 | 31113, a palindrome | 30 | 900 | 17159 | 7188 | 169 |
| next31213 | short8 + 31213 | 50 | 2500 | 34025 | 17234 | 576 |

The short5 palindrome removes the troublesome suffix class outright; it
is not another depth of the same grammar. Its smaller graph may help,
but it loses rows containing that word, so it is not monotone evidence
for the short8 test. With only the even shorter ban `313`, the global
background cap is attained by periodic `3121` at `√20`. That cap is too
large for arbitrary-tail products at this seam. Inserting a long string
of 2s before the periodic tail is compatible with any legal finite arm,
so fixing longer arms cannot fix this *uniform* guard issue. It does not
rule out using 313 with more controlled tails.

The conditional next31213 chart has attained cap
`(1805+485√23)/946 = 4.366784660472166…`. Independently checked physical
joins on its transported (not closed) seed cover
`[4.36678467, 4.37022]` in 64 guarded pieces. This meets either primary
chart *if* those are later certified. It is not a new spectral interval.

## Controls and failure analysis

- In short8 the first pass deletes 271,973 rows; two particularly lossy
  signed-continuant bins lie near the ratio extremes. With the matching
  old child bitmap held fixed, the independent checker rejects all 69
  sampled deletions in the three mirrored / high-loss geometries.
  Adding 3,940 moderately tall moves (ratio between 3/2 and 4) rescues
  none of those 69. This is a finite control, not an impossibility
  statement for a language or a claim of a spectral gap.
- Two first failing short8 parent rows at (1012,19,3) and (1566,−62,29)
  persist under point and narrow shape controls. Both independently pass
  with universal children. Exact extracted paths locate their deficit in
  (1027,−115..−114) and (1569,−131..−130), respectively. Restoring
  **only** missing bits not present in the original seed independently
  rescues both parent rows. This isolates shape-independent omissions
  in the initial transport in these examples. A full chart recentering
  adds 3,010,773 candidate rows touching 581,949 bins; it does not turn
  them into proved rows. Keep it isolated from the pristine run.
- Do not throw away a physical band altogether when a bit is removed.
  Rebinding each maximal surviving contiguous subrun on exactly the same
  physical root preserves rigorous endpoint enclosures. On the short8
  13,774,405-row mask, old all-or-nothing reuse stalls at 4.37097901128…,
  while the subrun trim recovers full physical coverage. The same trim
  on the short5 6,004,346-row mask still leaves one seam
  `(4.37126,4.371287)`; a more focused search is required there.
- Uniform comparisons split additively into two one-sided dyadic lower
  differences. Memoizing these integer differences (full tagged key
  `side,e1,knot1,e2,knot2`; collisions affect speed only) preserves
  identical sampled outputs. This is a search optimization; replay the
  eventual family with the unchanged independent checker.
- Picking single-vertex witnesses by previously observed child losses
  (a strictly earlier mask pair) improved reuse on later held-out
  deletions. Surviving paths in geometries 1984/319 went 27→70 and
  28→70; the matched search outputs were byte-identical.
- Two exact individual L∩M points were constructed within provisional
  gaps: `(374506676−20214√2)/85667849 ≈4.371279230870501` and
  `(79788477−1633√2)/18263623 ≈4.368583801212533`. The words consist
  of each listed marked root and infinite all-2 tails. An independent
  radius-16 rational guard verifies every other position. For L, repeat
  longer copies of the two-sided marked segment, with increasing all-2
  separators. Any subsequential limit about positions tending to
  infinity is a translate of the marked word or all-2, and the marked
  center is a limit along the designated positions. Thus the limsup is
  the marked value. This only rules out each entire test window being
  a true gap; it does not fill either window.

## Reproducibility

Generate each language using the same table scripts and pinned architecture
as #43, with the bans in the table above. Use the same 281 ratio bins
and the 32 equal dyadic atoms. The input DAT hashes are in each
`pins.log`; an experiment on a different hash is not a replay.
Generate relative grid with `ratio-grid.py`, and compile the cached
search with `g++ -O3 -std=c++17 -pthread`. With a packed checkpoint,
restore and verify it with `pack.py unpack PACKED RAW EXPECTED_SHA256`.
Resume it with `search-cached candidate.dat newrun --resume RAW --round-limit N`.
This search writes an atomically renamed provisional checkpoint per pass.
On closure only, run all geometry slices of the unchanged independent
audit, check fresh physically bound roots, the exact join, finite
language semantics and concrete pad witnesses. No provisional output
is a proof or an invitation to update main.

## New short chart screen (same transported reference, no closure claim)

Fewer bans were not just a speed improvement. The 34-side chart
`1313,3131,21312,31113,31213` has the same exact cap as the 50-side
next31213 chart. Fresh physical binding of roots transferred from the
longer chart gives a guarded nine-piece candidate spanning
`[4.36678467,4.37022]`; transferring *different* upper roots gives a
separate 16-piece guarded candidate `[4.37021402,4.37373]` on the same
seed. These have exact BigInt replays and guards, but the seed is open.
This is a direct possible bridge to main without requiring a 50-side
closure and a 46-side closure separately.

Screening extra reversal-closed bans that actually occur in the
maximizing periodic background led to the even simpler **single ban
131** (18 sides, 324 geometries). The exact attained background cap is
`4√10/3`, realized by the locally maximizing position of the periodic
word displayed in `scan-only131/background.json`. On the projected
seed, the same depth-two protocol gives one provisional guarded chain
of 35 pieces on `[4.221229,4.37188]`. An independent exact graft audit
passed. This is *only* a physical cover carried by an unverified mask.
In the matched 28-side trial with 31113 and 31213 also excluded,
the central long cover was only `[4.221229,4.36664]`; two separate
subchains on `[4.21637022,4.22122]` and `[4.366708,4.37188]` passed
the independent graft audit. Thus the shorter grammar helps for this
starting physical comparison; closure might reverse the ranking.

An additional three-letter reversal pair `132,231` lowers the maximum
to `√2805/13 = 4.074019285189341…` even without the longer bans. This is
a genuinely short language at 4.1. The old padding routine (digits 1
and 2 only) fails at context `13`; that context must first append 3.
Ternary BFS handles this case. Its padding joins are checked exhaustively
on exact suffix contexts, and all new competing 3s must be included
in the full position cap, not silently ignored.

## Initial restart snapshot

Concatenate the fixed-width names `restart/short8-??` or
`restart/short5-??` in lexical order; the separate `.pins` files give
the raw length, live population, SHA-256 and compressed length. These
snapshots predate later rounds. They can be resumed without trusting any
search claim. The in-memory witness cache does not persist in these files.
The actual late-run elapsed measurements and head masks are recorded
separately from these snapshots.
