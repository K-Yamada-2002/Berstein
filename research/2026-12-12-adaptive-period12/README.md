# A period-targeted extension below the adaptive-bin interval

**Computer-assisted inclusion.**
`[4.3570398722, 4.35712] ⊂ L₃ ∩ M₃`.
Here both bounds are exact rationals. The upper bound exceeds the
[previous reach](../2026-12-12-adaptive-bins/README.md) `6√646/35 =
4.357119437876171801…` strictly, extending the component containing
4.52 to the left by about 0.00007956567617. The actual left endpoint
is unknown.

## What changed

The seven-ban proof identifies the extremal outward tails `1111131213`
and `1213111113`. Forbid the single occurrence `121311111312` from the
periodic orbit and its reversal `213111113121`, in addition to the
seven previous words. This removes the extremal pattern while still
allowing the shorter period word. Bans act separately on the two
outward arms, not across the marked 3. Retain the same 64 target atoms,
ratio pitch 509/500, shape depth 12, balanced/spine move menu, and
optional quartering of parent ratio bins. No change to the checker.

## Replay and proof dependencies

From the repository root (Python 3.10+, Node.js, C++17):

```sh
python3 -B research/2026-12-12-adaptive-period12/verify.py
```

* Regenerate and independently audit the exact side graph and derivative
  intervals. The graph has 78 side states, hence 6,084 geometries.
* Replay the fixed, symmetric bitmap with the unchanged
  [adaptive checker](../2026-12-12-adaptive-bins/verify.cpp).
  All 49,204,377 stored rows pass; 38,749 use local subdivision and
  10 individual pieces use the fallback traversal. No floating-point
  proof premise is taken from the search. Quartile cut enclosures and
  transport checks are the same as in the seven-ban proof.
* [The single physical entry](chain.json) places the marked 3 between
  outward arms `112311` and `13322`. At geometry 5176, bin −86, atoms
  1 through 58 (zero-based, inclusive), the BigInt audit proves that
  the band contains the entire stated rational interval. The finite
  cover gives infinite descent; the ratio remains bounded away from
  zero and infinity, so both arms grow without bound, and both
  continued fractions converge to the chosen central height.
* At every noncentral position the height is at most 4.3570398722.
  The radius-18 Fraction and directed-integer checks both verify
  this. Far enough from the mark every window lies in one legal
  arm; within distance 18 the marked window is checked explicitly.
  Thus the value is a Markov maximum. The audit also gives legal
  padding into a separator of twelve 2s from all 38 suffixes and
  checks all 1,444 seam pairs. Concatenating longer and longer padded
  central blocks gives the Lagrange value: windows near a mark
  converge along subsequences to shifts of the original marked
  word, and windows escaping every mark have legal unmarked limits
  bounded by the same guard.

The [receipt](verification.json) binds the graph, bitmap, entrance,
guards and closure. The rational floor is a verified upper bound on
background values, not asserted to be sharp. No Lean formalization.

## Search

The initial search with `search.cpp` in the adaptive-bins directory
stabilized after 46 sweeps at 49,246,460 rows. Repair using the
directed cut enclosures stabilized after seven sweeps at 49,204,377
rows. Parameters after the graph/output paths were
`1.018 155 4 0 55 0.58`, then `1.018 155 4 0 25 0.55 cuts first.bin`.
The independent replay uses only the final bitmap.
