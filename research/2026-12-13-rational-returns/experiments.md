# Discovery and verification, 2026-12-13

Base Berstein `fa10e3d960346d0e9d873f8728591b9a36f85b2d`
([#70](https://github.com/K-Yamada-2002/Berstein/pull/70)).
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` was left unchanged.
The [five bans](../2026-11-27-tight-4p1/README.md) and the
[two-return calculation](../2026-12-12-period12/near/returns.md)
suggested searching for paired substitutions beyond the earlier
individual centers. All computations were local and bounded.

## Optional search

```sh
here=research/2026-12-13-rational-returns
work=$(mktemp -d)
c++ -std=c++17 -O3 "$here/find.cpp" -o "$work/find"
(ulimit -t 30; "$work/find" > "$work/regular")
python3 -B "$here/starts.py" "$work/regular" > "$work/starts"
(ulimit -t 15; "$work/find" --extra < "$work/starts" > "$work/extra")
cat "$work/regular" "$work/extra" > "$work/pairs.txt"
diff -u "$here/pairs.txt" "$work/pairs.txt"
```

The [finder](find.cpp) maintains a matrix of the remaining reflection
$T=F_v^{-1}D F_u$ up to sign and the two suffix states for the
chosen bans. Write $q=a/n$ in lowest terms and start with the matrix
$(-n,a-3n,0,n)$. Appending a digit on the left multiplies $T$
on the right by its digit matrix. Appending on the right multiplies
$T$ on the left by the inverse digit matrix. The discovery heuristic
extends the left arm if $|T_{21}+2T_{22}|<2n$ and the right otherwise.
Keep the three possible digits subject to the bans and a sign test
of the bilinear equation on the four corners of $J^2$. This is a
proposal graph. No conclusion relies on completeness of that graph.

A branching vertex in a strongly connected component supplies two
closed walks. Take short paths back to that vertex, swapping arms
if needed so that the two left words start with different digits.
Try up to 384 branching vertices per start. Rank by the product
of the two denominator sums. The final checks of the words use
exact arithmetic independently of the ranking.

* Initially we worked in $[4.1,4.35]$. The first C++ pass used limits of 1,200 and 14,000 states per start.
  It found 757 of the 762 centers. Adding 48,000 as a final limit
  provided all rows, initially with a denominator product below
  $2^{111}$ in every case.
* Choosing shorter cycles among the first 24 branching vertices lowered
  the largest product to 397,000,693,978,939,584. A simple increase
  to 384 left that maximum unchanged. Retrying with a different
  starting pair or a larger limit when the product reached $2^{50}$
  reduced the maximum to 915,065,588,702,649 at $329/76$.
  That command visited 5,804,236 states across the separate
  runs. It returned 739 F rows and 23 S rows. All 762 passed both
  [verification commands](README.md#reproduce).
* On the full $[4.1,4.52]$ the first stage of the command above
  visited 9,404,870 states and found 1,232 rows. Its 46 `pending`
  lines identify the inputs to [starts.py](starts.py). The script
  tries all centered ternary words outward to radius nine, pruning by
  the marked cylinder and by lower heights of competing 3s. Propose
  stems ending in 1 or 2 when the upper heights of competitors are
  strictly below $q-10^{-4}$. Keep at most 40 per depth. Start the
  `131` rule at the last digit of each stem and search for returns
  with the same limits as before. This stage visited 316,777 states
  and recovered all 46. Both independent checks then certified the
  stronger margin $1/1000$ for these final words.
* The full 1,278 rows have maximum denominator product
  997,275,511,881,597 at $231/52$. Both checks passed. As controls
  the two checkers also reject removal of a row and changing the last
  digit of the second right return for $21/5$ from 1 to 2.
* A preliminary exact-cylinder search on either side of 4.3 in F
  used a priority queue ordered by nearest possible distance to 4.3,
  splitting the wider arm down to widths below $10^{-21}$.
  It suggested the periodic tails now in [model-gap.py](model-gap.py).
  That separate proof finished at depth seven. The restriction is
  solely on the five-ban language.

**Open questions.** Can the paired substitutions be constructed for
unbounded denominators with quantitative control of the matrix sizes?
Can a stable interval in any compatible tail sum be combined with
the two matched insertions, as in the [one-band criterion](../2026-12-12-period12/near/returns.md#one-band-would-suffice)?
The 1,278 certificates do not show that their difference sets contain
an interval.
