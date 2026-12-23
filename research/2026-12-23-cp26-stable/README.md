# Fresh CP26 closed-table trial and fixed entrance

2026-12-23 JST. Base bf34db7ee7ca3d090256984c4760219d291be32a.
Eight reflection-symmetric bans:
11131112 11131113 1312 1313 21113111 2131 31113111 3131.
The background maximum is 4.2426406871... .

[discover.py](discover.py) builds the chart of 35 states (20 ordinary,
both 12 and 23 two-choice states), W=120, D=96, memory=2. A fresh
sample search rather than transported candidate masks retained
.832068 of all height atoms after 36 passes. Three subsequent
floating box sweeps retained .826924, .819854, .811845; the table
was not fixed. The checkpointed 36-sample restart reproduced
the same mask; seed SHA256
72290e3c8813020ec251b6fa5dd740b908c36aace15484f80373e8f73189b643.
This is a search seed, not a certificate.

The marked entrance 11112/11121, zero-based row 102599 (bin -1),
height atom [51,52]/96, would furnish the physical band
[4.246038205741582...,4.246082532844699...] if the row belongs to
a closed fixed table. The common finite guard below this target
was checked in the parallel Wave/CP26 exploration. Exact cell
binding uses the original Binding evaluator. An incremental
full-mask trial and later a seeded-mask trial were made.
Neither a surviving finite sample nor a rejection in one finite
checker proves inclusion or exclusion of this band. No H or
new interval is claimed in this open research note.

See the [reverse-dependency method](../2026-12-23-dependency-repair/README.md)
and the [December 22 net](../2026-12-22-cp26-net/README.md),
which proves only proximity in this region.
