# An eleven-digit ban and a smaller Schecker search at 4.2

Let $L_3,M_3$ be the ternary Lagrange and Markov spectra. Put
$$
 b=\frac{2509408-122185\sqrt{10}}{488738},\qquad T=4.3438983.
$$

**Computer-assisted inclusion, 2026-12-13.** We obtain
$[b,T]\subset L_3\cap M_3$, with
$$
 4.343892032320643312<b<4.343892032320643313.
$$
The [previous interval](../2026-12-13-successor-ranges/README.md)
overlaps this one. Thus $[4.343892032320643313,4.52]\subset L\cap M$,
an improvement of $0.000000412424452970$ in the inward decimal
endpoint. The true endpoint and Berstein's conjecture remain open.

Two separate results concern **4.2**.

* [Fixing one coefficient](atlas.md) reduces the number of parameter
  slots before target subdivision from 5,134,220 to 1,117,399. It
  also gives an exact successor test. For the three bans used there,
  a nonempty finite closed cover by positive-width boxes would
  suffice for interior at $21/5,17/4,30/7$. Even successors landing
  on box faces are allowed. No such closed cover is claimed.
* [Size of the exact fiber](fiber.md) gives $0.441<\dim_H D\le
  \overline{\dim}_B D<0.442$ for the left arms at a marked maximum
  of 4.2. It bounds the total length available from arms close to
  these witnesses. This gives no spectral gap.

## The interval proof

In the [previous proof](../2026-12-13-successor-ranges/README.md)
the ordinary maximum had a periodic arm beginning with `1112131111`
and the other began with `12`. The last pair of bans had length 12.
Drop the initial 3 of `311111113121` and the final 3 of its reversal.
This rules out the old maximum, since a shift of the old configuration
has the new forbidden block. The full list on each outward arm is

```text
1313 3131 21312 31113121 12131113 21113121 12131112
11131213 31213111 31113122 22131113 311111312 213111113
111131212 212131111 2111113121 1213111112 11111113121 12131111111
```

A word containing the marked 3 is exempt. For a word $w$ let
$F_w$ be the composition of $x\mapsto1/(i+x)$ in reading order.
At the minimizing continuation $a$ with shape $r=C/D$ from the
bottom row of $F_w$, the coordinate is
$$
 \frac{F_w(x)-F_w(a)}{|F'_w(a)|}
   =(-1)^{|w|}(x-a)\frac{1+ra}{1+rx}.
$$
The side label consists of the longest suffix that is a proper
prefix of a ban, the parity and the last two digits. The
[geometry audit](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks 142 sides, 92,021 proposed extension pairs, extrema, legal
transitions, shape invariance, derivative enclosures and tags.

### A single initial row

At the mark take `11132 / 122112`, in that order. Set $P=509/500$.
The ratio of the right and left absolute derivatives at the anchors
lies in $[P^{-42},P^{-41}]$. The
[integer check](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
verifies the two shapes, the ratio and inclusion of
$$
 [4.3438920323206,4.3438983]\supset [b,T]
$$
in atom 13 (counting from zero) of the 64 equal subintervals of the
sum hull, geometry 6984. The excess below $b$ is used only for the
entry inequality.

### The same Schecker successor check

Store bins $[P^k,P^{k+1}]$ for $-155\le k<0$ and use arm exchange
for the other 155 bins. The [fixed verifier](../2026-12-12-adaptive-bins/verify.cpp)
checks a chain of child intervals covering the parent target atom.
It may use different chains on 16 logarithmic subintervals, with
[directed cuts](../2026-12-12-adaptive-bins/cuts.py). Legality,
child membership over the full possible ratio range, overlaps
and endpoint inequalities are checked with integer bounds.
Floating scores only select candidates. The replay uses the
[previous driver](../2026-12-13-successor-ranges/replay.py)
unchanged, including adjustments in a temporary copy for the
state-count limit and error string allocation.

In 20,164 ordered geometries, 152,376,452 adopted atoms passed.
320,824 used the split. The checker retried 232 searches and
reported zero failures. For each target in $[b,T]$ choose a
covering child at each step. The total prefix length increases.
If one prefix were bounded while the other kept growing, the
derivative on the growing side would tend uniformly to zero,
contradicting the bounded ratio. Thus both prefixes grow without
bound. The nested cylinders shrink and give exactly the prescribed
height at the mark.

### Why all other positions are safe

The extremal ordinary arms in this language are
$$
 U=111213111111\,\overline{2313},\qquad V=12\,\overline{2313}.
$$
The periodic part has value $(-5+2\sqrt{10})/3$. Prepending the
two stems gives $310087/488738-\sqrt{10}/977476$ and
$3/2-\sqrt{10}/4$ respectively, so their sum plus three is $b$.
The [rational check](verify.py) verifies the fixed point, both
values in $\mathbb Q(\sqrt{10})$ and the decimal bracket by squaring.

* All fractional tails are in $[1/4,4/5]$. A digit below 3 gives
  height at most $18/5$. At each of the 26 positions within
  distance 13 of the mark the test at a possible 3 uses the
  fixed digits and enforces only bans entirely on one arm.
  The radius-13 cylinders give strict upper bounds below
  $4.343892032320643312$ there.
* Farther away, the ordinary window test leaves 18 ordered pairs.
  Their first ten digits agree with $U,V$ up to exchange. This
  suffices to check the largest possible continuation, since
  no ban exceeds 11 digits. The digit hulls are disjoint. After
  $i$ matching digits the greatest continuation chooses the
  smallest legal digit for even $i$ and the largest for odd $i$
  if these choices can continue. The checker verifies this for
  $10\le i\le25$ in $U$ and $10\le i\le15$ in $V$. From indices
  22 and 12 respectively the last ten digits are periodic with
  even period four, so the checks repeat forever. The sampled
  word across the ordinary join is legal through both stems and
  more than a period beyond the required memory.
* In the direction looking back toward the mark, the first
  difference from the corresponding extremal arm comes before the
  mark. Neither reversed entry prefix occurs in either extremal
  arm. The samples include all substrings of the relevant lengths.
  Reversal preserves legality, so the first difference can only
  lower the value. The outward direction obeys the same bound
  whether or not it ever differs. This proves the Markov assertion
  including the endpoint.

### Passing to the Lagrange spectrum

Take increasingly long blocks around the mark. At either end
complete the suffix by its checked pad and separate consecutive
padded blocks by at least eleven twos. The sole excluded prefix
`21213111` cannot occur at a cut on an infinite arm because all
three next digits complete bans. The checker verifies this, and
all $76^2=5776$ joins of live contexts with reversed incoming pads
and suffixes. Lengthening the separator cannot introduce a ban.
Two additional radius-20 checks, one with rational intervals and
one with directed integers, give the weaker ceiling 4.34389204.

Limits at bounded offsets from a mark are shifts of the original
word. Limits far from marks avoid the bans everywhere. Their
respective height bounds are the target and $b$. The successive
marked heights converge to the target, proving the Lagrange assertion.

## Reproduction

Use a little-endian host with Python 3.10+ and assertions, Node.js
18+ and a C++17 compiler with 128-bit integers. From the root run

```sh
here=research/2026-12-13-reachable-covers
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
for name in atlas blocks fiber; do
  python3 -B "$here/$name.py" | diff -u "$here/$name.json" -
done
```

[Root](chain.json) · [Replay output](verification.json) ·
[Discovery parameters and bounded experiments](experiments.md).
The inclusion only uses the first replay and the infinite argument
above. These results are not formalized in Lean.
