# Cutting the background period itself

**Computer-assisted inclusion.**
`[4.3537268101, 4.35712] ⊂ L₃ ∩ M₃`.
The bounds are exact rationals. The upper bound strictly overlaps the
[seven-ban adaptive interval](../2026-12-12-adaptive-bins/README.md).
The left reach from 4.52 is improved by about 0.003393 from that proof
(and by about 0.003313 from the [length-12 variant](../2026-12-12-adaptive-period12/README.md)).
This does not determine the true left endpoint.

## Construction

Keep the seven bans and add `1111131213` and `3121311111`, a period
from the old sharp background guard and its reversal. In contrast to
the length-12 variant, forbid this entire 10-letter word regardless
of its continuation. The rule applies separately to each arm, not
across the central 3. The 64 target atoms, ratio pitch 509/500,
half-width 155, shape depth 12, balanced and spine moves, four-way
local ratio refinement, and verifier are unchanged.

```sh
python3 -B research/2026-12-12-adaptive-period10/verify.py
```

The independent input audit validates the 82 states on each side,
including the tail and derivative enclosures and exact physical
root shapes. The unchanged [adaptive checker](../2026-12-12-adaptive-bins/verify.cpp)
checks 53,370,846 stored rows over 6,724 geometries, with 45,805 split
rows and 32 fallback pieces. The frozen bitmap and the independent
input and output receipts are bound by SHA-256. The bounded floating
search is not part of the proof.

The [entry chain](chain.json) uses the marked outward roots
`11121/121111` and `1112/12112`, meeting at the exact interior
join 4.355351657215. The BigInt entrance audit checks the physical
images of all required atoms and both closed intervals. By the
same descent as in the seven-ban proof, predecessors choose a
nested chain of legal cylinders at the specified value; because
the derivative ratio stays in a positive bounded chart and at
least one arm grows at every step, both arms tend to infinity.

For both roots, the independent Fraction and directed integer
radius-18 checks bound every off-center position by 4.3537268101,
including the windows crossing the exceptional center. They prove
the same bound on the unmarked language. The 42 legal suffixes can
be padded into ten 2s, and all 1,764 seams are checked. Concatenating
longer marked blocks with this padding gives the Lagrange value:
limiting windows close to some mark belong to the original word,
and limiting windows receding from all marks are unmarked and
satisfy the same guard. The rational guard is not claimed sharp.
No Lean proof is asserted.

## Discovery

The original adaptive search reaches a fixed point after 50 sweeps
with 53,433,260 rows. Directed repair stabilizes after 8 sweeps
at 53,370,846 rows. The commands are the same as for the
length-12 variant with the new ban pair. Only the final frozen
certificate is used by the replay. The shorter length-9 variant
`111113121/121311111` passes a lower bulk guard but its truncated
search and repair did not produce a verified table.
