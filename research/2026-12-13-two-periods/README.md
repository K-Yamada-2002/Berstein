# Two entries and two different maximizing periods

**Computer-assisted inclusion, 2026-12-13.** Put

$$
 c=3+\frac{8\sqrt{62}-45}{29}+\frac{18092-2\sqrt{10}}{24933}.
$$

Then

$$
 [c,4.34628]\subset L_3\cap M_3,\qquad
 4.345786977344251016<c<4.345786977344251017.
$$

This overlaps the [first extension](../2026-12-13-nine-letter/README.md).
Together the two inclusions extend the interval ending at 4.52 by
about 0.00074168159. The registry rounds inward. We do not know the
true left endpoint.

```sh
here=research/2026-12-13-two-periods
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

Use Python 3.10+ with assertions, Node.js 18+ and a C++17 compiler
with 128-bit integers. [Endpoint checks](verify.py) ·
[Shared verifier](../2026-12-13-nine-letter/fixed.py) ·
[Result](verification.json) · [Entry chain](chain.json) ·
[Discovery](../2026-12-13-nine-letter/experiments.md).

## Cutting the preceding maximizer

The preceding ordinary extremal arms began `1111` and `12121`.
The centered subword `111131212` and its reversal remove both
orientations. They imply the previous bans `1111131212` and
`2121311111`. This gives exactly the following bans on each arm.

```text
1313 3131 21312 31113121 12131113 21113121 12131112
11131213 31213111 31113122 22131113 311111312 213111113
111131212 212131111
```

The marked 3 has no restriction across it. For the ordinary
maximum the two arms are now

$$
 U=\overline{11111213},\qquad V=12111312\,\overline{2313}.
$$

The first fractional tail solves $29x^2+90x-67=0$, with
discriminant $16^2\cdot62$. Prepending `12111312` to the
`2313` tail $(-5+2\sqrt{10})/3$ gives the second tail.
The positive roots give the formula for $c$. The checker
uses integer square roots to enclose each radical between
consecutive multiples of $10^{-24}$.

* Digits below 3 have height at most $18/5$. Around each physical
  entry the [radius-8 check](../2026-12-12-period12/sharp.py)
  excludes all heights at least 4.345786977344251016 at the
  16 positions at distances 1 through 8.
* Farther out, the only ordinary windows surviving this threshold
  have arms `11111213 / 12111312` or the swap. The first
  difference argument in the [preceding proof](../2026-12-13-nine-letter/README.md)
  applies with memory 8. On the left we check the greedy order
  after $i=8,\ldots,15$ digits. On the right we check it after
  $i=8,\ldots,19$, including the transient until $i=16$. From
  then on the suffix and parity repeat with the relevant period.
  This explains why radius 8 suffices even with unequal periods.
* The seven-period samples include the initial windows, the
  transition into periodicity and all possible subwords of each
  reversed entry length. Neither reversed arm of either entry
  occurs in $U$ or $V$. An inward comparison must therefore
  differ before reaching the mark. No such height exceeds $c$.
  The ordinary two-sided example is legal and attains $c$.

Two independent radius-20 checks at the weaker ceiling
4.3457869774 also passed for each entry.

## Two entries in one fixed table

Use the same geometry, ratio bins of pitch $509/500$, eight
pieces on demand and 64 atoms as in the first extension. The
[geometry audit](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks 116 side states and 85,424 offered extensions. The
[integer checker](../2026-12-12-adaptive-bins/verify.cpp) accepts
104,405,541 atoms over 13,456 ordered geometries, with 158,689
split atoms, 65 retries and zero failures. The temporary side-state
limit is 116. The [entry audit](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
checks the concrete shapes and ratio, the masks and the physical
coverage including the common endpoint 4.346.

| Arms | Geometry | Bin | Atoms inclusive | Assigned range |
|---|---:|---:|---:|---|
| `111321 / 12223` | 4026 | −57 | 2–59 | [4.3457869773442, 4.346] |
| `1222 / 11132` | 7921 | −65 | 2–59 | [4.346, 4.34628] |

For any target in $[c,4.34628]$, start at the appropriate entry
and follow covering atoms. At least one arm grows at each step,
and the bounded positive derivative ratio forces both to grow
by continuant growth. The nested cylinders shrink to the required
sum. The bounds above prove that the marked position is maximal,
also when its value is $c$.

## Which joins are needed

There are 63 distinct proper prefixes of forbidden words. The
suffix `21213111` has no successor. Appending 1 completes
`212131111`, appending 2 completes `12131112` and appending 3
completes `12131113`. No cut of an infinite legal arm can end
in this suffix. The checker verifies the three endings explicitly.
The graph audit independently computes which suffixes extend
indefinitely.

We retain every prefix for suffix lookup. Only the padding loop in
a temporary copy of the [rational guard](../2026-12-04-finite-guard/finite-guard.py)
is restricted to the 62 live suffixes. Neither window enumeration
changes. The common driver checks all $62^2=3844$ concatenations
of a suffix and pad, nine 2s, then the reverse of the next suffix
and pad. A longer separator is safe because no ban consists only of
2s. This covers every possible cut since the longest proper-prefix
suffix remembers every unfinished ban. Increasing centered blocks
joined this way have the marked word as a limit at the marks and
only ordinary legal limits far from them. The limsup equals the
chosen height. This proves the Lagrange assertion. The argument
uses finite computer verification and an infinite realization
proof, with no Lean formalization.
