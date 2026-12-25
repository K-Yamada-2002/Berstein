# Saturating the demanded frontier without enlarging it

2026-12-25 JST. Discovery-method improvement, separately checked local
proofs. **No new closed table or interval is claimed.** The chart
is Hazel with the single extra word 3211, tested at root row 60729,
atom 81, with exact height guard and geometry in
[short Hazel guards](../2026-12-25-short-hazel-guards/README.md).

The reverse-dependency search stores locally accepted cover blocks
and all target/donor obligations reached from a literal root. Let
P be the union of the locally proved target atoms and W the union
of all currently wanted atoms. Previously a `proved_only` saturation
asked whether W minus P could be covered by donors in P. This is
safe but misses mutually compatible groups of pending atoms.
Instead freeze the **whole demanded mask W** as the candidate donor
table. For each missing target, try the existing exact geometry
checker, splitting failures into smaller target ranges; capture only
the legal accepted proof's actual donor atoms. Every capture is in W,
so successful local implications enlarge P without creating a new
obligation. Targets are disjoint and the fixed donor mask is
unchanged, hence different pending rows can be handled in parallel.
A failure here does not delete a candidate and is not an impossibility
result. The resulting union is still conditional until every demand
is proved or an independently checked closed subset is extracted.

The [capture.cpp](capture.cpp) program uses the original product
checker and exact row data; no approximate scoring affects
acceptance. Its priority order is only a choice of which rows to
test. The original live-block checkpoint data format is unchanged.
Accepted blocks can be grafted by the earlier neutral-import
procedure; the separate product verifier must replay each capture
using **only its recorded donor mask**.

On the frozen 3211 checkpoint, a paired first-128-pending-row
comparison (same chart, deletions, query order and splits) yielded:

| fixed donor mask | locally covered pending atoms |
|---|---:|
| previously proved P | 8,908 |
| whole demanded W | 22,178 |

Both local outcomes were independently replayed with exact geometry.
This is a comparison of acceptance under different donor masks,
not a wall-time speedup estimate and not proof of closure. The
portable capture source also reproduces the first 128-row wanted-mask
output of the original discovery run byte-for-byte.

## Independently runnable compact sample

The sample supplies 470 projected rows of the frozen baseline mask
and 64 complete captured local blocks. It verifies that target
atoms are pending and disjoint in the supplied mask, the donors
are already wanted, and that the original independent product verifier
accepts every block with those donors alone. All 2,243 target atoms
and 53,531 donor-atom uses pass, zero new obligations.
The projected mask is fixed input; its origin in a larger exploration
is documented separately, not inferred by the sample.

    python3 -BS research/2026-12-25-demanded-saturation/sample-check.py | diff -u research/2026-12-25-demanded-saturation/sample-check.json -

Python 3.10+ and C++17 compiler, standard library, no network or
external table input. For replaying the actual larger discovery,
compile capture.cpp at the documented path and supply the frozen
chart, candidate rows, deletion log, live-block checkpoint, output
path, row cap, and time cap; set HAZEL_GEOMETRY_MASK to the actual
chart geometry. Resume only from chart/geometry/data-matched captures.
The full exploratory transfer and checkpoint trail is retained in
[draft #111](https://github.com/K-Yamada-2002/Berstein/pull/111).

## Full captured-pool independent result

The baseline broad 3211 trial had 989,926 locally proved atoms and
2,434,088 demanded atoms (including the explicitly requested root).
The independent bitset audit checked the new captures' disjointness,
pending-target membership, and **all** donor membership in the
baseline demand. The complete local geometry replay passed
38,850 out of 38,850 captured blocks, 471,338 target atoms in 5,232
rows and 55,455,858 donor-atom uses; the verifier received only each
individual captured donor mask. The exact graft then retained
every baseline block and imported every verified capture, with no
new demanded atom:

| | baseline | after graft |
|---|---:|---:|
| locally proved atoms | 989,926 | 1,461,264 |
| demanded atoms | 2,434,088 | 2,434,088 |
| missing atoms | 1,444,162 | 972,824 |

This is a **32.6% reduction in distinct outstanding atoms** on the
same frozen demand union. Every capture is a conditional local
implication and the greatest closed block core remains empty.
The combined pool SHA256 is
f58368b10a48fe24efd987805cce6d81e19f6c40db58a886256cd1855f45583b;
the actual complete independent audit log SHA256 is
70733da239005a2afaf13493a5b196cc9b563f0381d0f0651318f8510facb7c3;
the graft checkpoint SHA256 is
ee7d106d5b505e436c81a0a455fa2abc1a2b038abb3fa6e7f9d9105d1dd370b1.
The local replay summary and exact graft/bitset audit are included.
The large data and raw audit log are retained as a restart artifact,
and the compact 64-block projection above is independently runnable
from this repository.
