# Removing the period 11111213 with a selective pair

**Computer-assisted inclusion, 2026-12-13.** Put

$$
 b=\frac{1248918375860-23064117\sqrt{10}}{287494278220}.
$$

Then
$$
 [b,4.3458]\subset L_3\cap M_3,\qquad
 4.343896680136368211<b<4.343896680136368212.
$$

This overlaps the [two-period interval](../2026-12-13-two-periods/README.md).
The inward decimal extends the connected coverage up to 4.52
by 0.001890297207882805 on the left. The combined assertion uses
the classical spectra $L\cap M$. The true endpoint remains open.

Run from the repository root with Python 3.10+ and assertions,
Node.js 18+ and a C++17 compiler with 128-bit integers.

```sh
here=research/2026-12-13-selective-pair
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

[Endpoint](verify.py) · [Replay](fixed.py) · [Result](verification.json) ·
[Root chain](chain.json) · [Discovery and incomplete tests](experiments.md).

## All noncentral heights

Keep the preceding fifteen bans. In the old ordinary maximizer,
the two arms start with `111112` and `121`. Reading the first
backwards, inserting the 3, and appending the second gives
`2111113121`. Add this word and its reversal. The full list is

```text
1313 3131 21312 31113121 12131113 21113121 12131112
11131213 31213111 31113122 22131113 311111312 213111113
111131212 212131111 2111113121 1213111112
```

Require avoidance on each arm read outwards. A word across the
marked 3 is exempt. The sharp ordinary upper bound now comes from

$$
 U=1111111312111312\,\overline{2313},\qquad
 V=12111312\,\overline{2313}.
$$

The fractional value of the periodic part is the positive fixed
point $(-5+2\sqrt{10})/3$. Prepending the finite words by the maps
$z\mapsto1/(i+z)$ gives $x=3209408/5188803-\sqrt{10}/103776060$
and $y=(18092-2\sqrt{10})/24933$. The driver checks $3+x+y=b$
and the two decimal comparisons using rational arithmetic.

* Every ternary tail lies in $[1/4,4/5]$. At a digit below 3 the
  height is at most $18/5$. For the four entries below, at all
  $4\cdot24=96$ noncentral positions within distance 12 of the
  mark, the [window check](../2026-12-12-period12/sharp.py)
  gives a strict bound of 4.343896680136368211. Only bans wholly
  on one arm are enforced.
* Farther out the entire radius-12 window is ordinary. At that
  threshold only `111111131211 / 121113122313` and its swap
  survive. The digit hulls are disjoint and their order reverses
  at each step. After $i$ matched digits the largest tail uses
  the least legal digit for even $i$, the greatest for odd $i$,
  provided that choice continues forever. This choice is checked
  on $U$ for $12\le i\le28$ and on $V$ for $12\le i\le20$.
  At $i=25,17$ respectively the last nine digits are already
  periodic. Those digits and parity determine the choice and
  repeat every four places. The sampled words include seven
  periods and check legality across the ordinary central 3.
* Inwards there is a first difference before the mark, since
  no reversed entry arm occurs in either extremal tail. All
  substrings of the relevant lengths occur in the samples.
  The bans are reversal invariant. Any first difference in
  either direction can only lower the tail value. Thus every
  unmarked height is at most $b$. The ordinary example realizes
  equality in the background language.

The [two radius-20 checks](../2026-12-04-finite-guard/README.md)
also verify the weaker ceiling 4.34389668014 for every entry.

## Exact closure and root coverage

The [geometry audit](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks transition legality, extrema, parity, derivative bounds,
shape invariance and bindings. A side stores the longest suffix
that is a proper prefix of a ban, parity and the last two digits.
There are 130 states, 16,900 ordered pairs and 96,152 offered
extensions. For a prefix map with bottom row $(C,D)$ put $u=C/D$.
Relative to a minimizing tail $a$, in units of the absolute
derivative there, its coordinate is
$(-1)^{|w|}(x-a)(1+ua)/(1+ux)$.

Use 64 equal atoms and ratio bins
$[(509/500)^k,(509/500)^{k+1}]$ for $-155\le k<155$ for
the right and left absolute derivatives at the anchors.
Swapping arms sends $k$ to $-1-k$. The
[integer replay](../2026-12-12-adaptive-bins/verify.cpp)
uses [eight pieces](../2026-12-12-adaptive-bins/README.md#why-local-subdivision-works)
where necessary. Each covering chain is checked for overlap and
coverage of the parent atom. Its child runs are present for the
entire range of child ratios. All **130,553,098** atoms pass,
including 217,280 split atoms and 127 retries. The only edit to
the C++ checker raises the state limit to 130 in a temporary copy.

The [BigInt root audit](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
with grid 64 checks each physical pair, both shapes, the derivative
ratio and full membership of the indicated run. The rational
range starts slightly below $b$ to cover the exact endpoint.

| Outward arms | Geometry | Bin | Atoms inclusive | Checked range |
|---|---:|---:|---:|---|
| `11132 / 122112` | 4826 | −42 | 4–52 | [4.3438966801363, 4.3442] |
| `111112 / 121112` | 2096 | −37 | 1–57 | [4.3442, 4.3451] |
| `111122 / 121212` | 10720 | −30 | 1–57 | [4.3451, 4.3455] |
| `11133 / 12222` | 12693 | −23 | 3–57 | [4.3455, 4.3458] |

## Infinite realization

For each target in $[b,4.3458]$ start in a covering run and take
a child containing it at every step. Each move grows at least
one prefix. If only one grew unboundedly its derivative would
tend to zero by continuant growth, while the other stayed bounded
away from zero. The bounded ratio bins exclude this. Both nested
cylinders shrink to points. The height at the mark therefore
equals the target and dominates all other heights.

As in the [previous proof](../2026-12-13-two-periods/README.md),
`21213111` has no legal next digit. The replay checks all three
choices and excludes only this suffix from the padding test.
Cut increasingly long blocks about the mark. Apply the recorded
pads and separate successive blocks by at least ten twos. All
$69^2=4761$ joins are checked, including reversal of the incoming
arm and pad. Longer separators introduce no ban. Limits near
marks are shifts of the original word and all limits far from
marks are ordinary legal words. Thus the limsup is at most the
target, and the heights at successive marks converge to it.
This proves the Lagrange assertion.
