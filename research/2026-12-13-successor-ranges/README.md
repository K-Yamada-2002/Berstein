# One entry atom below the previous endpoint

Let $L_3,M_3$ denote the ternary Lagrange and Markov spectra. Set

$$
 b=3+\frac{2\sqrt{6806}-73}{145}+\frac32-\frac{\sqrt{10}}4
 \quad\text{and}\quad T=4.3438983.
$$

**Computer-assisted inclusion, 2026-12-13.** We obtain
$[b,T]\subset L_3\cap M_3$, where

$$
 4.343892444745096282 < b < 4.343892444745096283.
$$

Since $T$ exceeds the [previous left endpoint](../2026-12-13-selective-pair/README.md),
this gives $[4.343892444745096283,4.52]\subset L\cap M$, improving
the inward decimal endpoint by $0.000004235391271929$. The combined
statement uses the classical spectra. The true lower end and
Berstein's conjecture remain open.

The [separate 4.2 result](access.md) concerns which shape intervals
can be entered. It is conditional on finding a closed positive-width
family for a different language.

## Entry and successor covers

In the previous maximizing configuration one outward arm began
with `11111113` and the other with `121`. Read the former backwards,
insert the central 3 and append the latter. Forbid `311111113121`
and its reversal on each outward arm, retaining the earlier bans.
The whole list is

```text
1313 3131 21312 31113121 12131113 21113121 12131112
11131213 31213111 31113122 22131113 311111312 213111113
111131212 212131111 2111113121 1213111112 311111113121 121311111113
```

The rules apply separately to the two outward arms. A word
meeting the marked 3 is exempt.

For an outward prefix $w$ use $F_w=f_{w_1}\circ\cdots\circ f_{w_n}$
with $f_d(x)=1/(d+x)$. A side state records the longest suffix that
is a proper prefix of a ban, parity and the last two digits. Let
$a$ be the continuation minimizing $F_w$ and $r$ the ratio of the
two bottom entries of its matrix. The normalized coordinate is

$$
 \frac{F_w(x)-F_w(a)}{|F'_w(a)|}
 =(-1)^n(x-a)\frac{1+ra}{1+rx}.
$$

A row selects one of 64 equal subintervals of the sum hull.
The ratio of right to left absolute derivatives at the two minimizing
tails belongs to $[P^k,P^{k+1}]$, $P=509/500$, $-155\le k<155$.
Swapping the arms sends $k$ to $-1-k$, so we store the negative
half. The [geometry audit](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks the 144 side states, 90,671 proposed extension pairs,
extrema, legal transitions, rational shape invariance, derivative
enclosures and constant tags.

There is a **single entry**. At the marked 3 take the two outward
prefixes `11132` and `122112`. The [integer root check](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
checks the prefixes, shapes and ratio. In geometry 5920 and bin
$k=-42$, atom 13 (numbering from zero) alone covers

$$
 [4.3438924447450,4.3438983]\supset [b,T].
$$

The extra space at the lower end ensures coverage of the irrational
endpoint. The noncentral estimate below is only used from $b$ up.

The [same Schecker closure test](../2026-12-12-adaptive-bins/verify.cpp)
first tries a single chain of successor intervals. Where necessary
it allows separate chains on **16 log pieces** of this parent bin.
Child membership still holds over every possible child bin. The
[integer cuts](../2026-12-12-adaptive-bins/cuts.py) enclose
$P^{j/16}$ outwards. Every chain checks legality, transfer of ratios,
overlap and both ends of its parent target with directed integer
bounds. Floating scores only order candidates. The fixed replay
verified 159,779,216 adopted atoms in 20,736 ordered geometries.
Of these, 295,341 used the local split. The checker retried 221
individual searches and had zero failures. The only C++ edits in
the temporary replay raise the state guard to 144 and defer
construction of error strings.

Now fix a target in $[b,T]$. Follow a covering successor containing
it at every stage. At least one prefix grows at each move. If only
one grew without bound the derivative on that arm would tend to
zero by continuant growth, contradicting the bounded ratio.
Hence both prefixes grow without bound. Their nested cylinders
shrink to points, so the height at the mark equals the target.

## Every other position

The sharp ordinary maximum comes from the arms

$$
 U=\overline{1112131111},\qquad V=12\,\overline{2313}.
$$

Writing $[0;U]=x$, the period gives $145x^2+146x-151=0$.
The positive root is $(2\sqrt{6806}-73)/145$.
The periodic part of $V$ has value $(-5+2\sqrt{10})/3$, and
prepending `12` gives $3/2-\sqrt{10}/4$. The [guard](verify.py)
checks both equations and brackets $b$ with integer square roots.

* All ternary fractional tails are in $[1/4,4/5]$. A digit below
  3 has height at most $18/5$. For each of the 28 positions
  within distance 14 of the mark, the rational cylinder test
  at a possible 3 proves a strict upper bound of
  $4.343892444745096282$. It enforces only bans lying on one arm.
* Farther out the radius-14 window is ordinary. The same test
  leaves 36 ordered pairs of words. **Their first 11 digits**
  coincide with those of $U,V$ up to interchange. This much
  agreement suffices because all bans have length at most 12.
  The three digit hulls are disjoint and their order reverses at
  each step. After $i$ matching digits the greatest continuation
  chooses the smallest legal digit for even $i$ and the largest
  for odd $i$, provided these choices can continue. We check
  them for $11\le i\le20$ in $U$ and $11\le i\le16$ in $V$.
  From indices 11 and 13 respectively the last 11 digits are
  periodic and the periods are even. The checks therefore repeat
  forever. The ordinary word formed from these arms is legal,
  as checked through the join and beyond a full period on both
  sides.
* On the side pointing back to the mark there is a first
  difference **before** the mark. Neither reversed entry prefix
  occurs in either extremal tail, and the inspected samples
  contain all substrings of the required lengths. Reversal
  preserves legality. A first difference can only lower the
  value. Every noncentral position thus has height at most $b$,
  proving the Markov assertion.

## Passing to the Lagrange spectrum

Take increasingly long blocks about the mark. At either end,
complete the recorded suffix by the verified pad. Separate
consecutive padded blocks by at least 12 twos. Exactly one
proper prefix, `21213111`, cannot occur at an outward cut on
an infinite arm because all three next digits complete bans.
The replay verifies this and checks all $76^2=5776$ ordered
joins of the remaining contexts, reversing the incoming pad and
suffix. A longer separator cannot introduce a ban. The two
families of noncentral checks at radius 20 with the looser ceiling
4.34389245 serve as additional checks. The sharper estimate at $b$
comes from the preceding section.

Every limit at bounded offsets from marks is a shift of the
original word. Every limit far from marks avoids the bans
everywhere. The respective height bounds are the target and $b$.
The heights at successive marks converge to the target, giving
the Lagrange assertion.

## Reproduction

Use a little-endian host with Python 3.10+ and assertions, Node.js
18+ and a C++17 compiler with 128-bit integers. From the root run

```sh
here=research/2026-12-13-successor-ranges
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
python3 -B "$here/access.py" | diff -u "$here/access.json" -
```

[Driver](replay.py) · [Root](chain.json) · [Replay output](verification.json) ·
[Search log and limits](experiments.md). The stored witness is
the compressed fixed mask. No search cache is trusted. These
checks have not been formalized in Lean.
