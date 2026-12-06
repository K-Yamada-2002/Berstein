# December 2, 22 JST: continuation diagnostics

No new spectral interval or classical gap is proved here. Main was
`c6f7a08f8f304affacc219cda27c7fd6fd7fed61`; the earlier #46 lower reach
remains in force. This directory continues the December 2 15 JST draft
at `5d91dfc1cd16d78744af8c5b12d66cf3d31f05b8`.

## Restore immutable inputs

Use the preceding `2026-12-02-conditioned-guard/restore.sh` for
`sharp11-two-more` and `middle3-terminal`. PRE and BOOK44 follow that
guide. The raw #44 book has 32,371,200 bytes and SHA-256
`fa8261bc0b8f3a305010db584f4acea02e12716bbc811fd9fb264985a837a63f`.
The Sharp11 starting graph and candidate bitmap are
`a6830d14e4d6cdba26e3c95eae7ecbf6964aede3be58d7e25129451fa909e2ee` and
`23893d01278a2cec15ee5bbc9ee388369178d9d7c491d5df818eabeb93c5d709`.
Use its original 136 root demand bits for matched controls. The midpoint
chart has 26 states, bans 131/31323/32313, and its provisional mask has
5,992,528 bits set. Keep all such bitmaps separate from certified tables.

## Source replay

Build the base C++17 scope from the earlier `restartable-deps.cpp` as in
RESTART.md. For the numerical verification variants, use the base as input
to `make-ratio-partition.py`, then feed its result into
`make-shared-shape.py` and that result into `make-shape-partition.py`.
Pass the appropriate generated C++ source to `make-compact.py`; add any
third argument to compact dependency IDs and enable periodic checkpoints.
The resulting C++ sources are rebuilt with `g++ -O3 -std=c++17`.
No additional source dependencies are needed. Set `SCOPE_RATIO_DEPTH`
(default 0) and `SCOPE_WORDS` only for variants that support these options.
The latter points to extension words in the pinned metadata order, with
an underscore for the empty word. Passing `SCOPE_CHECKPOINT_EVERY=6000`
writes intermediate states as well as the final requested cap. A checkpoint
is not an independent certificate; its witnesses still require final replay.

- Ratio fallback proves a failed atom on every dyadic subinterval of
  its original ratio bin, preserving the original destination bins.
  All required child bits are united across successful subranges.
- Shape fallback computes two continuant-shape subboxes per side and
  proves the demand on all four products. It intersects the old
  derivative enclosure with a new one computed from each actual
  extension matrix and its destination anchor; identical exact tags
  still imply equal factors. No shape/range relaxation is used.
- Shared shape bounds use
  H(r)=(x-a)(1+ra)/(1+rx) and the exact secant coefficient
  -(x-a)^2/[(1+rx)(1+r0x)]. Taking the signed combination before
  multiplying by the shared (r-r0) may tighten comparisons.
- Compact replay recomputes the same fixed dyadic differences from
  one-dimensional cached factors, restoring full intervals as needed.
- Queue and path ordering are heuristics; no acceptance is based on
  those cost values. Never use an incomplete scope as coverage proof.

The 4.2 M3 lift regenerates the same grammar with memory 3 and 14 shape
steps, then uses `lift-by-suffix.py` to lift the earlier mask. It checks
dyadic shape containment, identical normalized endpoints, and membership
grids. Candidate minimum demands are computed by `bind-minimum.py`
from the earlier independent DAT reader `lookup.py` (included here).
For the depth-5 controls retain identical shape and grid settings,
change total short extension depth from 4 to 5, and re-add the balanced
pairs. In Sharp11 restrict the resulting base by `12131113121` using
the pinned earlier restrict-product script. `compare-pairs.py` checks
that no previous word pair was lost.

New extra bans are suggested by `risk-blocker-search.py`, ranked
by the number of disabled transitions, never by assumed coverage.
The all-position and pad controls are independent of a candidate
bitmap. Only root and candidate-graph feasibility are asserted.
