# A reversed pair of length ten extends the interval

**Computer-assisted inclusion, 2026-12-13.** Put

$$
 b=\frac{4279318-16700\sqrt{10}}{972387}.
$$

The result is

$$
 [b,4.34672]\subseteq L_3\cap M_3,\qquad
 4.346528658934342052<b<4.346528658934342053.
$$

The right end overlaps the [eleven-digit proof](../2026-12-13-palindrome11/README.md).
This gains about 0.00017984926909 on the left. The decimal used
for registration rounds inward. The left end of the spectral
component remains unknown.

Use Python 3.10+ with assertions, Node.js 18+ and a C++17 compiler
with 128-bit integers. Run from the repository root.

```sh
here=research/2026-12-13-ten-letter
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

[Replay](verify.py) · [Output](verification.json) · [Entry](chain.json) ·
[Discovery and scope](experiments.md). The proof uses exact checks
and the infinite argument below. There is no Lean formalization.

## Why the background maximum decreases

Keep the first thirteen bans of the previous experiment. Replace
`21311111312` by its two length-ten subwords. The complete list,
applied separately to the two arms read outwards, is

```text
1313 3131 21312 31113121 12131113 21113121 12131112
11131213 31213111 1111131212 2121311111 31113122 22131113
1311111312 2131111131
```

At the previous ordinary maximizer the left arm started with
`1111131` and the right arm with `12`. Reading the first seven
digits inward, the 3 and the first two digits outward gives
`1311111312`. Its reversal excludes the other orientation. At the
distinguished 3 use `1222 / 11132` with no rule across the mark.

The new extremal ordinary arms are

$$
 U=111113\,\overline{2313},\qquad V=12111312\,\overline{2313}.
$$

The positive tail $t=(-5+2\sqrt{10})/3$ is fixed by `2313`.
Prepending the respective stems gives
$x=(79-2\sqrt{10})/117$ and $y=(18092-2\sqrt{10})/24933$.
The driver checks $3+x+y=b$ and the displayed strict bounds by
squaring positive numbers.

* Every ternary tail lies in $[1/4,4/5]$. Digits at most 2 give
  height at most $18/5$. The [radius-17 enumeration](../2026-12-12-period12/sharp.py)
  bounds every 3 within 17 places of the mark, excluding the mark,
  using the entry and the bans within each arm. All 34 positions
  have height below 4.346528658934342052.
* Beyond these positions the full window is ordinary. Only the
  radius-17 pair `11111323132313231 / 12111312231323132` or its
  swap survives that threshold. The digit cylinders are disjoint
  and reciprocation reverses order. After $i$ matched digits the
  extremal continuation takes the smallest legal digit for even $i$,
  the largest for odd $i$. The driver checks this from $i=17$
  through $20$ on each side. Both stems have ended at least nine
  digits earlier. The last nine digits determine legality and
  repeat with parity every four steps. Seven sampled periods also
  verify legality across the ordinary central 3.
* An inward comparison must differ before reaching the mark, since
  neither reversed entry occurs in either extremal arm. The samples
  include every substring of the two entry lengths. Each first
  difference can only decrease the height. The unmarked sequence
  with arms $U,V$ attains $b$, proving sharpness for the background.

Two additional [finite guard checks](../2026-12-04-finite-guard/README.md)
use radius 20 and the weaker rational ceiling 4.346528658935.

## Fixed table and entry

For a fractional map $F_w$ with bottom row $(C,D)$ and minimizing
tail $a$, the coordinate in units of $|F'_w(a)|$ is
$(-1)^{|w|}(x-a)(1+ra)/(1+rx)$ with $r=C/D$. The relative
weight is the right-to-left ratio of the absolute derivatives at
these anchors. The [geometry audit](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks extrema, derivative enclosures, constant tags, invariant
shape boxes and transition legality. The longest proper-prefix
suffix, parity and last two digits give 132 side states, hence
17,424 ordered pairs. There are 126,374 offered extension pairs.

Use 64 equal target atoms, $P=509/500$ and the ratio bins
$[P^k,P^{k+1}]$ for $-155\le k<155$. Swapping arms takes $k$
to $-1-k$. The [fixed checker](../2026-12-12-adaptive-bins/verify.cpp)
checks every adopted atom across its entire bin, using the
[eight-piece alternative](../2026-12-12-adaptive-bins/README.md#why-local-subdivision-works)
where needed. Each child run is present across all bins needed for
its derivative range. Integer inequalities verify the consecutive
overlaps and final coverage. Only the allocation limit is raised
to 132 in a temporary copy of the checker.

All **135,578,343** stored atoms passed, including 191,830 split
atoms and 78 fallback checks. The [BigInt root audit](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
uses 64 atoms. It checks the actual shapes, ratio, adopted run and
physical endpoints for the following entry.

| Arms | Geometry | Bin | Atoms inclusive | Checked projection |
|---|---:|---:|---:|---|
| `1222 / 11132` | 12195 | −65 | 1–59 | [4.3465286589343, 4.34672] |

## Infinite descent and recurrence

Starting with any target in $[b,4.34672]$, repeatedly choose a
covering run and an atom containing it. Each step grows at least one
arm. If just one grew indefinitely, continuant growth would force
its derivative to zero while the other stayed bounded away from
zero. This contradicts the bounded positive range of ratios. Both
nested cylinders shrink to points, attaining the target. Every
other height is at most $b$. This proves membership in $M_3$ even
at equality.

Cut increasingly long centered blocks. At each end append the pad
for its suffix state, then at least ten 2s before the reversed pad
and incoming arm. All $68^2=4624$ joins are checked. Longer separators
are allowed since no ban consists entirely of 2s. Limits near marks
are shifts of the original word. Limits far from all marks are
unmarked and legal. Hence no limiting height exceeds the target,
while the marked heights tend to it. This gives membership in $L_3$.
