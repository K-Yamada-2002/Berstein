# Selective subdivision of ratio bins

**Computer-assisted theorem (2026-12-12).** Put $b=6\sqrt{646}/35$.
Then
$$
[b,4.37348]\ \subseteq\ L_3\cap M_3,\qquad
4.357119437876171801 < b < 4.357119437876171802 .
$$
Here the subscript restricts the digits to $\{1,2,3\}$. The inclusion
therefore also holds for the classical spectra. The upper endpoint
strictly exceeds the [previous lower reach](../2026-12-12-predecessor-ratio-holes/README.md)
$4.3734731849803530276\ldots$. The extension to the left is about
$0.01635374710418$. The registry uses the larger of the two decimals
enclosing $b$. The actual component endpoint and the full Berstein
conjecture remain open.

Run from the repository root with Python 3.10+, Node.js and a C++17
compiler supporting 128-bit integers.

```sh
python3 -B research/2026-12-12-adaptive-bins/verify.py
```

[Recorded output](verification.json) · [Exact root chain](chain.json) ·
[Search log and commands](experiments.md). This is a finite computer
verification with a mathematical descent argument. There is no claim
of a Lean formalization of the extension.

## Mark and two outward arms

Put a 3 at the mark. Write each arm starting with the digit adjacent to
the mark and reading outward. Avoid the following words on each arm.

```text
1313  3131  21312  31113121  12131113  21113121  12131112
```

The set is closed under reversal. These rules do not constrain words
crossing the mark. In particular the two possible preceding digits
2 and 3 of `1113121` are removed, while `11113121` can still occur.
This leaves more possible continuations than a blanket ban on
`1113121` and its reversal. We make no minimality claim.

## The closed family

For $w=d_1\cdots d_m$ put $F_w=f_{d_1}\circ\cdots\circ f_{d_m}$ with
$f_d(x)=1/(d+x)$ and the empty prefix acting by the identity. Write $F_w(x)=(Ax+B)/(Cx+D)$, $r=C/D$,
and let $a$ be the tail giving its lower physical endpoint. The side
state remembers the longest suffix that is a proper prefix of a ban,
the parity of $w$, and its last two digits. Alternating digit order
gives the two attainable extremal tails in each state. For $x$ in
the tail cylinder use
$$
Z_w(x)=\frac{F_w(x)-F_w(a)}{|F'_w(a)|}
=(-1)^{|w|}(x-a)\frac{1+ra}{1+rx}.
$$
For a pair of prefixes let $\lambda$ be the right absolute derivative
at its anchor divided by the left one. After translation and scaling
the coordinates of the sum are $Z_l(x)+\lambda Z_r(y)$.

The unchanged [input auditor](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks the legal state graph, the invariant shape intervals after
12 refinement steps, the exact tail identities, the derivative bounds,
and equality tags. It also checks the offered extensions, the
$1/64$ knots and the exact shapes and ratios of the 19 physical roots.
The extension menu has total length 1 through 4, extremal spine moves
through length 10 and the established additional continuant-balanced
pairs. All 31,973 pairs are subject to state legality.

A row asserts coverage of one elementary interval in the affine
coordinate between the lower and upper ends of the sum cylinder.
The chart uses $P=509/500$ and bins $[P^k,P^{k+1}]$ for
$-155\le k<155$. Only $k<0$ is stored. Exchanging the two arms
preserves the height and affine coordinate and sends $k$ to $-1-k$.
The extra positive bin 155 of the generated V1 data is unused.
The bitmap has one little-endian 64-bit word per ordered geometry and
negative bin, in that order. The geometry index is $56i+j$.

### Why local subdivision works

[verify.cpp](verify.cpp) first tries a single chain of successor
intervals across a whole ratio bin. For each uncovered atom it permits
different chains on the four closed pieces with endpoints $P^{k+i/4}$,
$i=0,\ldots,4$. The child rows still refer to the original bins.
[cuts.py](cuts.py) encloses each needed fractional power by raising
the proposed dyadics to the fourth power and comparing rationals.

For a piece $[P^{s/4},P^{t/4}]$, let the left and right derivative
multipliers be enclosed by $X,Y$. A proposed inclusive child range
$[a,d]$ is checked by
$$
 P^{a-s/4}\sup X \le \inf Y,\qquad
 \sup Y\le P^{d+1-t/4}\inf X.
$$
These inequalities enclose the entire new ratio. For certified equal
constant multipliers it suffices to include the original bin.
Every child atom of a proposed contiguous run must be present in
**every** indicated bin. Its endpoints interpolate the respective
left and right extension endpoints at the same two knots.

The only acceptance tests in `check_chain` and `check_hop` use exact
integer inequalities with outward enclosures. For a proposed endpoint
difference, the [existing transport bound](../2026-11-29-evening-palindrome/src/audit-closure.cpp)
gives lower bounds $p,q$ on the two sides, accounting for shared tails.
Check $p+\min(\lambda_{\min}q,\lambda_{\max}q)\ge0$.
The transport identity follows by cancelling common coefficients
and expressing the remaining difference as a positive sum of
$Z_w(x)-Z_w(y)$, each equal to
$(-1)^{|w|}(x-y)(1+ra)^2/((1+rx)(1+ry))$.
The two possible transports give valid bounds that can be intersected.

For any fixed admissible parameters let the claimed band be $[a,b]$.
Start with frontier $a$. Each donor starts at or below the previous
frontier and supplies its upper endpoint as the next frontier. The
last frontier is at least $b$. For any target in $[a,b]$, take the
first donor whose upper endpoint reaches the target. Its lower
endpoint is at most that target, including when it is the first
donor. This proves coverage without any assumption about the
sample ordering of the donors. The greedy search and a fallback
graph traversal only propose paths. The fixed mask never changes.

The replay checked **25,277,370 stored rows** over 3,136 geometries.
It used subdivision for 20,105 rows and retried nine individual
piece/atom checks by graph traversal. These counts concern this
replay, with no claim that every split was necessary.

### A concrete loss without subdivision

[unsplit.py](unsplit.py) independently tests geometry 0, bin $-102$,
atom 28, with both shapes at their box midpoints and
$\lambda=P^{-102}(1000001/1000000)$. With the same mask, use one
common child run across the entire derivative image of the full bin,
taking the smallest bin range implied by the stored derivative
enclosures and exact powers, with the same constant-tag exception.
The parent contains $[0.209907,0.209909]$ in the translated and
scaled coordinate, yet all 5,719 available runs miss it even under
outward rounding. Thus that uniform common-band test cannot accept
this mask. This is a test of a box inequality. It requires no real
prefix at the sample and gives no spectral gap.

## Attaching the roots and passing to infinity

The [BigInt root audit](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
is run with its type count changed from 32 to 64 in the temporary
directory. It checks all adopted bytes, marked prefixes, shapes,
ratios and inward physical bounds of the consecutive entries in
[chain.json](chain.json). They cover $[4.357119437876,4.37348]$.
The small part below $b$ is a geometric entrance only.

Take a target in $[b,4.37348]$. At every step select a child containing
it by the uniform coverage just proved. In a merged child run choose
an elementary atom containing the target. The input checks preserve
legality and shape, and the ratio stays in the compact positive chart.
At least one prefix grows at every step. If one stayed bounded, the
absolute anchor derivative on that side would stay bounded away from
zero, while on the other side it would tend to zero by continuant
growth. This contradicts the ratio bounds. Both prefixes therefore
grow, both cylinders shrink to points, and their limiting marked
height is the target.

## Sharp guard for all other positions

[sharp.py](sharp.py) uses the invariant tail enclosure $[1/4,4/5]$.
Digits 1 and 2 have height at most 3.6. At a 3 use the sum of the
two rational cylinder upper bounds plus 3, comparing its square
with $b^2=36\cdot646/35^2$. All 24 noncentral positions within
distance 12 of each of the 19 marked roots pass strictly. These
windows use the known marked digits and impose bans separately on
the two arms.

A 3 farther away has a radius-12 window inside one legal arm.
Only two ordered pairs survive that window check. They are the
12-digit initial segments of the following periodic tails, in either
order.

```text
U = 1111131213
V = 1213111113
```

After one period, the digit at each of the ten phases is the best
legal choice in the alternating order. The check uses the preceding
period and the matched part of the next period. These contain all
needed suffixes, and ten is even. A first difference while still in
the arm thus strictly decreases that fractional tail. For the inward
direction one must justify the comparison before the exceptional
mark. Each reversed fixed root arm has length at most ten and occurs
in neither doubled period. It lies wholly before the mark, forcing
a difference in time. This also handles roots with different arm
lengths. The unmarked two-sided language has no exceptional mark
and the same bound holds there.

The two fractional tails solve $140x^2+436x-325=0$ and
$140y^2+404y-373=0$ with positive roots. Both discriminants are
372096, so $3+x+y=\sqrt{372096}/140=b$. Repeating $V$ with its
last digit distinguished realizes the two tails and avoids every
ban. This proves sharpness **for this background language**.
As a separate check, the [two radius-28 finite-window implementations](../2026-12-04-finite-guard/README.md)
verify the weaker rational bound 4.357119437877 for every root.
The exact comparison above is needed for the very bottom of the claim.

The marked height is therefore the Markov maximum. To realize it as
a Lagrange value, take longer and longer central blocks of that
two-sided word. For each outward cut append the pad of its longest
proper-prefix suffix and use eight 2s between the padded arms of
consecutive blocks, reversing the next left pad. The finite guard
checks all $27^2$ ordered suffix pairs. Each intervening word is legal
because the suffix determines every new forbidden occurrence and
eight 2s separate the two ends. Along the marks the heights tend to
the target. A subsequence at bounded distance from marks has a
further subsequence converging locally to a shift of the original
word. A subsequence receding from all marks has only unmarked legal
limits. By cylinder shrinking their limiting heights cannot exceed
the target in either case. This proves the limsup assertion.
