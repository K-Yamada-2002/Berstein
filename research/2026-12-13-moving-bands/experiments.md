# Record of local tests, 2026-12-13

Base Berstein `94b205dcc97fe2999387ab215c4e6b070992fac9`
([draft #72](https://github.com/K-Yamada-2002/Berstein/pull/72)).
The pinned `verify-freiman-constant` submodule remains at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The [driver](verify.py) is the complete build and replay command.
All computations are local, single-process passes. No scheduled runs.

## Accepted computation

Run `python3 -B research/2026-12-13-moving-bands/verify.py` from
the root. The driver regenerates and checks the same graph as the
[original 4.2 sieve](../2026-12-12-period12/near/sieve.py), including
its SHA-256. The input has memory two, depth four, spine ten, 12 shape
steps and balanced extensions at $3/2$. Shape rounding is checked
against the rational construction in a temporary copy of the geometry
audit. The code reads 64 original subdivisions for input compatibility.
[common.h](common.h) defines the new knots and analytical starting levels.

The principal commands within the temporary directory are

```sh
./find graph.dat cuts2 54 levels
./check graph.dat cuts2 levels
./project graph.dat levels 1000000000 boxes 0
./project graph.dat levels 100000000 boxes 1
./project graph.dat levels 100000000 boxes 2
./flex graph.dat cuts8 55 1
```

The driver writes a new `boxes` file before each projection.
There are seven individual parameter enclosures and one invariant
interval, all at scale $2^{48}$. For the last interval take the
floor and ceiling of $2^{48}p_7$ and add two units outward.
Both signs are checked. [verification.json](verification.json) contains
the parameter endpoints, guard thresholds, graph audit, all level counts,
the hash of the regenerated table and the zero-error sieve.

- [find.cpp](find.cpp) derives from the [adaptive search](../2026-12-12-adaptive-bins/search.cpp).
  It keeps up to 175 moves per geometry ordered by product of sample
  widths. There are two log halves for the fallback cover. The log
  triples record level, stored bits and cells changed. After 52 levels
  two bits remained. The discovery run returned none at 53.
  These counts concern a particular greedy construction.
- [check.cpp](check.cpp) derives from the [adaptive fixed checker](../2026-12-12-adaptive-bins/verify.cpp).
  It reads the completed masks without using the discovery cache.
  Reconstruction considers up to 180 moves per geometry, with an
  exhaustive path retry on the selected menu. It verified 6,105,675
  highest-level bits above the analytical start, including 379,767
  split cases, with 1,222 retries and no failures. The remaining
  600,245 maxima are already covered by the starting estimate.
  The two programs share the analytical start, knot formula, V1 reader
  and dyadic difference bounds. There is no Lean formalization.
- [project.cpp](project.cpp) chooses actual prefixes on demand.
  A tree node holds the exact continued-fraction matrix and outward
  enclosures of both ends and the derivative denominator. The walk
  splits the wider arm first and prunes for speed. Caps are 12,000
  visits per frontier, 58 extensions, prefix denominator four million
  before splitting, 1.3 million stored nodes and 1.5 million bands
  per sign per box. Pruning can prevent finding a cover. Acceptance
  requires advancing to the far end by checked bands. A run records
  sign, band count, peak visit counter, minimum and maximum level
  chosen, nodes and total visit counter.
- [flex.patch](flex.patch) modifies only a temporary copy of the old
  necessary test. It uses the entire menu. The [exclusion](obstruction.md)
  follows from the empty stock at sweep 38.

| Center | Bands checked across both signs | Levels used | Maximum stored nodes per run |
|---|---:|---:|---:|
| $21/5$ | 7,346,241 | 16–51 | 384,255 |
| $17/4$ | 1,565,295 | 21–49 | 98,951 |
| $30/7$ | 1,493,429 | 22–48 | 90,412 |

Arithmetic uses $2^{48}$ for the dyadic grid. The two-end couplings
have total mass 1,024 and the checked signed differences are at most
two units of real size, so their weighted sum fits signed 64 bits.
Root endpoint sums have absolute value at most $4\cdot1024\cdot2^{48}$.
A newly created denominator is at most $4\cdot 4{,}000{,}000<2^{24}$.
The effective denominator divided by that integer is less than 3,
so even its rounded-up multiple of 1,024 is below $2^{36}$.
Squaring it and multiplying by a ratio cut below $16\cdot2^{48}$
fits signed 128 bits. Products in the fractional endpoint evaluation
are bounded by $2^{25}\cdot2^{96}$. The root uses only levels through
52, so the square-root radicand at scale $2^{96}$ shifts exactly.
The 128-bit comparisons and other arithmetic are for the fixed,
hash-checked graph and parameters above.

## Tests while developing the method

1. With equal fractions on the two sides, only the full hull at level
   zero and no gap estimate, a first search with the full menu stopped
   after level 28 at a 70 CPU-second cap with 3,920,284 bits. A
   floating screen using 195 moves reached 22 bits at level 43 and
   none at 44. Neither establishes a distance bound here.
2. The opposite parity shifts, six gap estimates and 175 moves gave
   five bits at level 52 with floating comparisons. The checker
   rejected individual claims, including bit 9 at geometry 0, bin
   $-155$, level 21. That candidate was discarded. The final finder
   checks a particular coupling by integers. The final fixed checker
   tests both extreme couplings. The initial audit using the unoptimized
   V1 difference function reached a 65 CPU-second cap on the replacement
   table. Only the completed replay is used.
3. Early projection tests used $B=10^8$ at $21/5$, then $10^9$ with
   a 550-visit heuristic. A 30 CPU-second cap interrupted the latter.
   The final integer endpoint computation uses the 1,024 denominator
   directly. Its early return after a successful advance uses 250
   visits or progress exceeding $1/40000$ of the current distance.
   Grouping $p_6$ and later values in a box of 201 dyadic units
   reached the tree or band cap. Starting the invariant box at $p_7$
   resolved this. The final replay also requires strict entry inside
   the outward printed shape bounds.
4. The $4.19761$ guard tried at `11/12` did not pass the directed
   radius-12 test at offset 4. The verified threshold $4.2164$
   suffices for $30/7$. All three centers use the three-ban language.
5. A first sieve at margin $1/1024$ intersected child masks before
   projection, retaining 272 bits at 37 and none at 38. The final
   test also credits uncertain knot overlaps between different
   supporting atoms. It retained 1,234 bits at 37 and none at 38.
6. As a negative control, on a copy of the frozen table set bit 0 of
   the first 64-bit word in **every** layer, keeping nesting.
   In Python, apply `buf[h*26*26*155*8] |= 1` to the bytearray for
   $0\le h\le53$. Running the same checker on this file rejected
   the new level-53 claim at geometry 0, bin $-155$, on both halves.
   The unmodified table was used for every accepted projection.

**Next question.** Can one retain a joint condition on the two
prefix shapes and the ratio after each move, so that the child test
only has to cover ratios possible in that condition? A positive
uniform interval as in the [one-band criterion](../2026-12-12-period12/near/returns.md#one-band-would-suffice)
would be stronger than all the finite error bounds above.
