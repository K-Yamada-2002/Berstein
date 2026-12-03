# December 3 evening: targeted witness selection, not a new interval

Main remains c6f7a08f8f304affacc219cda27c7fd6fd7fed61. The verified
inside reach is 4.3736767880593456…; the true component endpoint is
unresolved. No new interval or classical gap has been accepted.

## Restore and advance the established W13 graph

Both original library snapshots from the 15 JST run were recovered and
matched archive and raw-state hashes. The pinned W13 graph
1167c35b12823060c4d7a7e9612911ec5a8f25ed372f113c13226bc3d5a9c709,
mask and demands were reconstructed exactly. Independently replayed
the 60-state base graph semantics (22,050 transitions), the full
80-state W13 suffix split, the all-position guard 4.373637185009 and
1,444 allowed pads, and the concrete broad and narrow entry bindings.

The original broad scope was resumed from 580k visits. With
already-seen child atoms preferred before the exact full-mask
fallback, 660k visits left 292,709 unsettled atoms; from there a
refreshed preference bitmap at 755k left only 4,540 unsettled.
The recorded witness graph still had an empty closed core at 660k;
it has not been asserted to survive at the latest stage.

The original reflected narrow scope advanced from 460k to 530k
(51,385 unsettled, no root loss). The reflection acts on geometry and
the exact geometric ratio interval. The admissible mask was already
reflected, but the *preference* bitmap created from representative
visits was not. Closing just that heuristic mask under reflection
reduces the matched +15k continuation's unsettled atoms:

| Same input and saved 530k state; 545k cap | Unsettled atoms |
|---|---:|
| Asymmetric fixed preference | 25,804 |
| Orbit-closed fixed preference | 9,068 |
| Orbit-closed growing preference | 8,941 |

No change to the real witness inequality or proof obligations. The
new verified-first tier first tries destination atoms with a current
one-step witness, then the visited frontier, then the full mask.
Even verified-to-date status is not recursively closed. This variant
is under test beyond both caps.

## Other short/long controls

- {131} and {131,313} each produced twelve separate exact starting
  rectangles **straddling β**, selected by exact comparison with
  (3605320−13996√10)/814203. They do not imply a closed cover.
- A disjoint union of short charts allows different bans in the two
  outward arms: {131} versus {1312,1313,2131,3131}, in both orders.
  Keep only mixed pairs in the seed. Relabel equal-scale tags
  independently, and do not add a transition whose mathematical
  data was absent from its source chart. The relative graft and mask
  results do not imply a whole M or L interval.
- Independently regenerated and checked all 46,920 test comparisons
  of the 92-state W19 suffix chart, extra ban 2312121311131212132.
  Its all-position guard is 4.373676583425 with 2,025 seam pads.
  W19 is a weaker restriction than W13; its run uses a projection
  of W13's seen atoms as a preference heuristic only. Original
  forbidden language and all-position caps are verified separately.

## Smaller exact certificate interface

The search can emit just a directed overlap path for each parent
atom: extension IDs, source ratio bin, admitted child knot range,
and contiguous destination ratio-bin range. A standalone Python
Fraction checker, without the search engine, checks the two parent
attachments, every adjacent overlap both ways, exact positive scale
bounds, edge legality and child mask bits. All 190 selected real
W13 rows replayed, 158 with multiple vertices, 622 path vertices
total, 1,244 endpoint comparisons and 8,162 child mask bits tested.
It rejected deletion of a needed internal overlap and omission of a
required destination ratio bin. A complete transcript is not yet
claimed. Full closure requires one unique witness for every adopted
row and verified entry, grammar, grow/shrink, noncentral guard and
Lagrange seams. This is useful for a small Lean verifier because
choice of words and overlaps can stay outside the trusted kernel.

The multiaffine conic pilot instead takes 128 corner rays in seven
independent bounded parameters. That covers the whole physical
bilinear-coefficient chart, preserves uniform strict nonzero
determinant in these examples, and avoids nonlinear endpoint
calculations during each digit-word action. Three real positive
rows admit finite first choices; two synthetic failed chart rows
omit whole-atom choices in the short menu. Neither result is a
recursive conic cover or a formal Lean theorem.
