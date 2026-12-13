# A shorter cut at the extremal word reaches 4.346779364408751622…

**Computer-assisted theorem, 2026-12-13.** Put

$$
 b=\frac{3273597228725-60456932\sqrt{10}}{753064688289}.
$$

Then
$$
 [b,4.34965]\subseteq L_3\cap M_3,\qquad
 4.346779364408751622<b<4.346779364408751623 .
$$

All digit sequences use 1, 2 and 3. The upper endpoint strictly exceeds
the [previous lower reach](../2026-12-12-keep3/README.md)
$4.34964019122640920977\ldots$. Thus the extension is about
0.002860826818. The interval registry rounds the new lower endpoint
inwards. The sharp value computed here is the maximum in the auxiliary
unmarked language. The actual left endpoint of the spectral component
remains unknown.

Run from the repository root with Python 3.10+, Node.js and a C++17
compiler supporting 128-bit integers.

```sh
here=research/2026-12-13-eight-letter
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

[Full replay](verify.py) · [Result](verification.json) ·
[Search record](experiments.md). The finite checks support the
following argument. No Lean formalization is claimed.

## Bans and the exact upper bound at all other positions

Mark a 3. Read both arms outwards and forbid the following words
on each separately. No ban applies across the mark.

```text
1313  3131  21312  31113121  12131113  21113121  12131112
11131213  31213111  1111131212  2121311111  31113122  22131113
```

The old pair `1111131213` and `3121311111` is subsumed by the new
`11131213` and `31213111`. The shorter ban occurs across the central
3 of the old unmarked maximizing configuration `1111 3 12131111`.
After `1113121` the new language still permits `11131211` and
`11131212` in suitable contexts. For example, for `11131212` one
can use `3111131212` with a run of 2s on each side. The digit
before the three initial 1s matters.

At a 3 in the unmarked language the new extremal arms are
$$
 U=11111312111312\,\overline{2313},\qquad
 V=12111312\,\overline{2313}.
$$
Both are legal together. For $t=(-5+2\sqrt{10})/3$ the composition
of the reciprocal digit maps for `2313` fixes $t$. Substituting into
the two prefix maps gives the fractional parts
$$
 x=\frac{18768734-2\sqrt{10}}{30203533},\qquad
 y=\frac{18092-2\sqrt{10}}{24933},\qquad 3+x+y=b.
$$
The [algebra check](verify.py) rationalizes each reciprocal in
$\mathbb Q(\sqrt{10})$ and compares squares to bracket $b$.

Use the [generalized sharp check](../2026-12-12-period12/selective.py)
with these two stems, all thirteen bans, the four roots below, radius
15 and threshold 4.346779364408751622. The
[window enumeration](../2026-12-12-period12/sharp.py) bounds each
fractional part by the image of $[1/4,4/5]$ under the known digits.
The height for digit 1 or 2 is at most 3.6. For competing 3s within
15 positions of a mark enforce every fixed digit of its root that
falls in the window, and apply bans separately on the two arms.
All 120 noncentral positions pass strictly below the threshold.

At a more distant 3 the whole radius-15 window is legal. Exactly
`111113121113122 / 121113122313231` and its reflection survive
the upper-bound test. They are the initial segments of $U,V$.
For a stem length $m=14$ or $8$ respectively, each next digit after
a match of length $15\le i<\max(15,m+9)+4$ is the best legal one
in alternating order, preferring the smaller digit at even $i$.
Once the last nine digits are periodic, the context and parity
repeat every four steps. A first differing digit can therefore
only lower that arm's value. The reverse of every fixed root arm
is absent from both extremal words, so the inward comparison must
differ before reaching the exceptional mark. The six periods sampled
after each stem suffice for these tests, all length-ten bans and
every phase at a junction. This proves the upper bound $b$ at every
other position and its sharpness on the unmarked language.

Two [separate finite checks](../2026-12-04-finite-guard/README.md)
at radius 20 with rational and directed integer arithmetic verify
the slightly weaker upper bound 4.34677936441 for all four roots.

## Fixed table and actual entrances

Use the [eight-piece construction](../2026-12-12-keep3/README.md)
with the same geometry and comparison rules. For a prefix $w$ with
fractional map $F_w(x)=(Ax+B)/(Cx+D)$, anchor at the legal tail
$a$ giving its minimum and use $r=C/D$. Subtract the minimum and
divide by the absolute derivative at $a$ to obtain the coordinate
$$
 Z_w(x)=(-1)^{|w|}(x-a)(1+ra)/(1+rx).
$$
The sum uses the right-to-left ratio of the absolute anchor derivatives.
The [input auditor](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks the regenerated automaton, extremal tails, shape invariance,
derivative bounds, equality tags, transition legality, menu of
123,548 pairs and 64 equal target atoms. There are 110 states on
each side, with 12,100 ordered geometries.

The [fixed checker](../2026-12-12-adaptive-bins/verify.cpp) and
[power bounds](../2026-12-12-adaptive-bins/cuts.py) use ratio bins
$[P^k,P^{k+1}]$ for $P=509/500$, $-155\le k<155$.
Only the 155 negative bins are stored. Swapping arms takes $k$ to
$-1-k$. Every row must be covered on the whole bin or on each of
eight closed logarithmic pieces. The child rows remain on the original
grid. The [integer transport inequalities](../2026-12-12-adaptive-bins/README.md#why-local-subdivision-works)
ensure that each run starts at or below the preceding frontier and the
final endpoint reaches the target. The derivative tests require the
child run in every possible image bin. These arguments hold pointwise
for the entire parameter box. No floating comparison accepts a chain.

Only the temporary side-state limit is raised from 100 to 120, as
in #69. Even the expanded index space $110^2\cdot311\cdot64$ fits
in a signed 32-bit integer. The immutable table passes all **93,944,882
stored rows**, including 115,527 subdivided rows and 82 fallback
checks. The [BigInt entry audit](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
uses 64 rather than 32 atoms in a temporary copy. It checks the actual
shapes, derivatives, adopted bits, bounds and joins in [chain.json](chain.json).

| Arm pair | Geometry | Bin | Atoms inclusive | Covered heights |
|---|---:|---:|---|---|
| `111112 / 12123` | 2504 | −76 | 2–58 | [4.3488974447, 4.34965] |
| `11112 / 12132` | 2569 | −112 | 36–62 | [4.3479837599, 4.3488974447] |
| `1111111 / 12123` | 634 | −43 | 5–62 | [4.3471909505, 4.3479837599] |
| `111121 / 12132` | 2679 | −85 | 4–59 | [4.3467793644087, 4.3471909505] |

## Passage to infinite sequences

For any target in the theorem choose an entry, then at every step
a covering child run and an elementary atom containing the target.
At least one prefix grows at each step. If one remained bounded,
its absolute derivative would stay bounded away from zero, while
the derivative on the other side would tend to zero by continuant
growth. This contradicts the compact positive ratio range. Both
cylinders shrink to points, realizing the target at the marked 3.
The preceding bound makes this the Markov maximum.

To realize the limsup, concatenate growing centered blocks. At each
outward cut append the pad of its longest suffix that is a proper
prefix of a ban. Join two such padded arms using ten 2s, reversing
the incoming arm and pad. All 57 states admit pads and the finite
check verifies all $57^2=3249$ joins. No longer history affects the
legality of a join. At bounded distance from the marks the local
limits are shifts of the original word. Far from all marks they are
legal unmarked sequences. Thus every limiting height is at most the
target and the marked heights converge to it. This proves membership
in $L_3$, including at $b$.
