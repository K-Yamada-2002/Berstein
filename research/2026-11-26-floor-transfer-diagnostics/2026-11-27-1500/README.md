# 2026-11-27 15 JST: guarded transfer diagnostics

This is an exploratory continuation of #25, not a certified table.
The actual results are separately merged: #33 for the richer
golden-ratio guard, #34 for the all-scale relative gap bound
at 4.1, #35 for the interval reaching 4.468395306, and #36
for the same closed mask with a shorter physical graft.

## Reproduce discovery, not proof

With the pinned source initialized, run the included
`rebuild.sh` with an empty scratch path. It regenerates the
four DATs, exact ratio grids and accelerated discovery binary.
Compare hashes and round counts in `checkpoints.json`. Resume
a matching archived snapshot after using the parent `pack.py`
with the hash specified there. For example, use:

    V1_WORKERS=3 ./cached-anchors five.dat result --resume decoded.bin --round-limit 120

`anchor-cache.py` precomputes signed dyadic differences from all
endpoint knots to the anchor knots. Cheap absolute bounds prove
many comparisons; the older relative transport is the fallback.
Iterating contiguous runs of child bits avoids per-move temporary
vectors. On a single set of 34 geometries from a frozen nine
snapshot the original and optimized path returned the same full
mask bytes on both repetitions; elapsed under shared load went
from 61.8/35.9 s to 30.5/13.4 s. This is a discovery speed
comparison, not the analytic proof of #35. The separate direct
exact verifier still checked every accepted row.

For physical candidates, put the parent directory on PYTHONPATH
and use `bind-runs.py`, and then `chain-from-pieces.py`. Modes
include `five` (also valid for the eight-digit grammar at the
same marked-height window), `seven`, and `seven-narrow`.
The census only checks a finite root attachment; a nonclosed
mask is not an interval. `guard-five-chain.mjs` verifies
actual all-position guards, not the donor table.

## Diagnostic distinctions

- The [nine-digit proof](https://github.com/K-Yamada-2002/Berstein/blob/2c8a64d238ab3386949539290e8cdde436cb5562/research/2026-11-27-nine-floor/README.md)
  omits an early g240/bin 51/type 0 donor obstruction. Run
  `physical-point-reachable.py nine decoded-nine-early.bin 240 51 0 actual-shape-samples.json`
  against the matching graph. The first listed concrete prefix pair
  gives a rigorously positive normalized hole of about 2.756e-7
  in the then-offered outer child family; exact transport includes
  all possible child bins. This is not an unrestricted gap or a
  contradiction of the later closed table.
- The five-digit cut {313,31213} and the pair of eight-digit cuts
  {313,12131213,31213121} have the same sharp background height
  sqrt(299/15) at period 312121. Check `bulk-five.mjs`,
  `bulk-eight.mjs`, and `background-collars.mjs`. The eight-digit
  language is between five and nine, retaining 99.13% of the latter's
  length-40 words. The root 1332/1221 is independently guarded in
  both at 4.46467619. The same background cap need not mean the
  same proof geometry. Standalone candidate search and final rooted
  constraints must be verified afresh before adoption.
- The seven-digit model had a broad hole in the *shallow physical
  attachments*, not in the grammar's full hull. The four all-2
  controls are already values in this grammar, with every competitor
  <4.4. In the largest focus window grouped physical attachments
  gathered with five extension steps (rather than three) cover
  [4.45827,4.45832] in just three guarded pieces, but the underlying
  five/seven/eight states have not been certified as closed.
- The experimental old-anchor transfer to five, when intersected
  with a cold interim candidate, removes only 2,558 extra rows
  with two bins and two types of numerical slack. Do not prefer
  this unverified midpoint heuristic simply because it is different.

No public visibility, interval registry or upstream mutation in this draft.

## Resolution and next scope (end of the 15 JST run)

- [#37](https://github.com/K-Yamada-2002/Berstein/pull/37) certifies the five-digit interval [4.46467619,4.468395306]. Do not confuse the r22 diagnostic mask here with its independently verified closed mask. Do not rerun eight solely to reach the same lower height.
- [#38](https://github.com/K-Yamada-2002/Berstein/pull/38) certifies [4.44537,4.46467619]. The final elementary-plus-balanced seven mask closed independently; the shallow holes were a root-graft issue. In `localize-grafts.py`, deepen the physical prefixes only inside remaining exact gaps, then recompute the guards. On the final adopted table that produced 44 grouped root runs and 37 exact raw guards. Here the archived seven mask is earlier and unclosed, not the adopted mask. Identical prefixes give a proven derivative ratio 1, not a rounded numerical ratio.
- From the seven-band sharp background, two new reversal-closed candidates add either `31223,32213` (34 states, 14,288 moves) or `312131223,322131213` (50 states, 27,995 moves). They have the same exact maximizing tails and background bracket [4.443922776810744159,4.443922776810744160]; see `next-after-seven.mjs`. Both permit the independently guarded root `1211 / 1211` at 4.44392278. Its type run covers the next proposed attachment [4.44392278,4.44537] on an **all-ones unverified mask only**. The all-position guard and geometric availability are not successor closure. Shorter option first for cost, more permissive longer variant if needed.
