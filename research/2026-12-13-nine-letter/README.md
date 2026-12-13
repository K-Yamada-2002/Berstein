# Shortening the reversed pair to nine digits

**Computer-assisted inclusion, 2026-12-13.** Put

$$
 b=\frac{3065480-11617\sqrt{10}}{696860}.
$$

Then

$$
 [b,4.34654]\subset L_3\cap M_3,\qquad
 4.346273025316166715<b<4.346273025316166716.
$$

The right end lies inside the [previous interval](../2026-12-13-ten-letter/README.md).
This extends the certified interval ending at 4.52 to the left by
about 0.00025563361818. The registry uses the inward decimal.
The actual left endpoint of the component remains unknown.

Run from the repository root with Python 3.10+ (assertions enabled),
Node.js 18+ and a C++17 compiler supporting 128-bit integers.

```sh
here=research/2026-12-13-nine-letter
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

[Replay](verify.py) · [Result](verification.json) · [Entry](chain.json) ·
[Discovery and limits](experiments.md). The infinite steps are below.
No Lean formalization is claimed.

## A sharp bound at all other positions

Keep the first thirteen forbidden words and remove one outer 1
from each of the last two. The complete list is

```text
1313 3131 21312 31113121 12131113 21113121 12131112
11131213 31213111 1111131212 2121311111 31113122 22131113
311111312 213111113
```

Use the list on each arm, read away from the distinguished 3.
There is no ban across that mark. In the old ordinary maximizer
the left arm began `111113` and the right began `12`.
Reading the first back towards the center, then the 3 and `12`,
gives the new ban `311111312`. Its reversal eliminates the other
orientation.

The new ordinary maximizer has arms

$$
 U=1111\,\overline{2313},\qquad
 V=1212131111\,\overline{2313}.
$$

The fractional tail of the repeating part is the positive fixed point
$(-5+2\sqrt{10})/3$ of the digit map for `2313`. Prepending the stems
gives $x=2/3-\sqrt{10}/60$ and
$y=76549/104529-2\sqrt{10}/522645$. The driver checks $3+x+y=b$
and both strict decimal comparisons in rational arithmetic.

* Every ternary tail lies in $[1/4,4/5]$. A digit at most 2
  gives height at most $18/5$. For the marked entry `1222 / 11132`,
  [window enumeration](../2026-12-12-period12/sharp.py) bounds the
  heights at all 38 positions at distances 1 through 19 strictly
  below 4.346273025316166715. It enforces only bans contained in
  an arm.
* Further out the whole radius-19 window is ordinary. The only
  ordered pairs surviving that threshold are
  `1111231323132313231 / 1212131111231323132` and its swap.
  These are the length-19 starts of $U,V$. The digit intervals
  are disjoint. Reciprocation reverses their order. After matching
  $i$ digits, the maximizing continuation uses the least legal
  digit for even $i$ and the greatest for odd $i$. The driver
  checks $19\le i\le22$ on both sides. The last nine digits
  determine legality and are then in the periodic part, repeating
  with parity every four positions. Seven sampled periods also
  check legality across the ordinary central 3.
* The inward comparison differs before reaching the mark, because
  neither reversed entry occurs in either extremal arm. The samples
  contain every substring of those lengths. A first difference
  can only decrease a tail. Thus all other heights are at most $b$.
  The legal unmarked example $U,V$ shows sharpness for this
  auxiliary background.

Two further [checks](../2026-12-04-finite-guard/README.md) at radius
20 verify the weaker rational ceiling 4.346273025317.

## Exact return and physical entry

The [geometry audit](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks tail extrema, derivative bounds, shape invariance, tags and
transition legality. A side remembers the longest suffix that is a
proper prefix of a ban, parity and the last two digits. There are
126 side states, 15,876 ordered pairs and 116,510 offered extensions.
For a prefix map $F_w$ with bottom row $(C,D)$, put $u=C/D$.
Relative to a minimizing tail $a$, in units of $|F'_w(a)|$,
the coordinate is $(-1)^{|w|}(x-a)(1+ua)/(1+ux)$.

We use 64 equal atoms and the ratio of right and left absolute
derivatives at the two anchors. Its bins are
$[(509/500)^k,(509/500)^{k+1}]$ for $-155\le k<155$.
Swapping arms sends $k$ to $-1-k$. The
[integer checker](../2026-12-12-adaptive-bins/verify.cpp) verifies
the whole bin, using [eight pieces](../2026-12-12-adaptive-bins/README.md#why-local-subdivision-works)
where needed. Each child run is present for the full range of its
new ratio. The chain comparisons check coverage and consecutive
overlaps. Only the side-state limit is raised to 126 in a temporary
copy. All **123,014,835** stored atoms passed, with 185,254 split
atoms and 124 retries.

The [BigInt entry audit](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
with grid 64 verifies the physical shapes, derivative ratio, adopted
run and the following covered range.

| Arms | Geometry | Bin | Atoms inclusive | Checked projection |
|---|---:|---:|---:|---|
| `1222 / 11132` | 9867 | −65 | 1–59 | [4.3462730253161, 4.34654] |

## Infinite realization

Given a target in $[b,4.34654]$, choose a covering run and an atom
containing the target at every step. Each move grows at least one
arm. If only one grew unboundedly, continuant growth would force
its derivative to zero with the other bounded away from zero.
The bounded positive bin range rules this out. Both nested cylinders
shrink to points. The central height equals the target and all
others are at most $b$. This gives a Markov realization including
the left endpoint.

Take increasingly long blocks about the mark. Append the checked
pad at each end and separate consecutive padded blocks by at least
ten 2s. The replay checks all $65^2=4225$ joins, including reversal
of the incoming pad and arm. A longer separator creates no ban.
Limits near marks are shifts of the original word. Limits far
from marks are legal ordinary words. The limsup is therefore at
most the target, and the marked values tend to the target. This
proves the Lagrange assertion.
