# Uniform exact-fiber obstruction at 25 low-denominator heights

2026-12-25 JST, base main 688bf3a709898625e204203ef38fb0f0be33118f.
For a rational $q\in[4.29,4.31189]$ define $D_q$ to be all left fractional
values of two-sided classical sequences with marked Perron height $q$
and global height at most $q$. This definition includes all allowed
alphabets and entrance words, not a chosen forbidden-language chart.

**Theorem.** For every reduced rational in this window of denominator
at most 60 (there are exactly 25),
$$\overline{\dim}_B D_q<0.46.$$
Individual strict upper bounds are 0.33 to 0.46. In particular
recombination of the two arms of exact $q$ witnesses has upper box
dimension below 0.92 at every one of these levels, even *without*
checking noncentral heights of the mixed word. The approximate-fiber
mixing argument gives total length $O(r^{1.02})$ in $[q-r,q+r]$ when
both arms stay within $r^7$ of respective exact-witness arms.
This concerns one exact-level construction, not a gap in either
spectrum or a restriction on other ways of generating intervals.
The tighter separate 4.3 study proves much sharper dimension bounds
at that point.

## Method

The exact graph and pressure proof is the same as the upper bound in the
independent 4.3 audit. Every height in this window is below 4.4, so
a 4 is impossible (both exterior tails at least 1/5 even with alphabet
1,2,3,4), and digit 1/2 centers cannot be marked at these heights.
The exact rational relation is $x+y=q-3$. After finite prefixes,
store its integral fractional-linear equation up to sign, with
determinant magnitude equal to the squared reduced denominator of $q$,
and the actual two suffix automaton contexts. All reachable states
and edges are generated until exhaustion; the allowed-next-digit test
requires the bilinear equation to straddle zero on $J^2$ and the
newly read digit not to complete any of the supplied necessary bans.
The supplied 25 ban lists use at most seven digits on either side
of their original marked center. **Every** listed ban has an explicit
independently reconstructed violating digit 3 with rigorous free
ternary-tail lower bound greater than $q$; no completeness assumption
about the ban list is needed. Applying the bans separately within
each arm gives a superset of the actual exact fiber.

The deterministic graph (original fractional form, or independent
bilinear form with a different arm-read criterion) preserves every
exact pair and ranges over a finite verified matrix set. For any
infinite path, simultaneous growth of both arm prefixes follows
from the finite gradient-ratio bound at a zero of the remaining
equation, as proved in the 4.3 note. A prefix rectangle's two physical
diameters are comparable to the reciprocal product of the two arm
denominator products, uniformly over paths. The product updates by
$k+r$, retaining four recent ratio digits (and, independently, the
full longer suffix context if available) and using exact interval
bounds of the ratio. For a candidate rational power $s$ use an outward
upper rounding to $10^{-9}$ of the largest possible weight
$(k+r)^{-s}$ on each edge, adding parallel weights. The accepted
arithmetic witness is a strictly positive integer vector $v$
with the rounded operator satisfying $A_s v<v$.

At the first passage of the denominator product above $1/h$, all
stopped rectangles are comparable in both dimensions to $h$.
Uniform upper pressure bounds the total of weights times final
vector entries by the initial entry. Each stopped path contributes
at least a constant times $h^s$, so the entire exact fiber has a
cover by $O(h^{-s})$ intervals. Strictness persists for some slightly
smaller exponent of the unrounded weights by continuity of the finite
operator, giving strict upper box dimension $<s$. The same argument
within any scale-$r$ stopped rectangle gives uniform
$O((r/h)^s)$ covers at smaller scales. Since all rectangles are
disjoint and meet the line $x+y=q-3$, only boundedly many scale-$r$
rectangles project within an interval of length $O(r)$ of any given
one. Thus approximate arm recombination with tolerance $h\le r$
near the marked height gives total possible length
$O(r^s h^{1-2s})$. Taking $s=0.46,h=r^7$ gives $O(r^{1.02})$.

## Frozen exact results
| q | strict upper exponent | base reached | live | history vertices |
|---:|---:|---:|---:|---:|
| 133/31 | 0.46 | 51,188 | 41,969 | 43,883 |
| 236/55 | 0.40 | 152,263 | 123,987 | 129,501 |
| 103/24 | 0.38 | 40,940 | 33,080 | 34,620 |
| 176/41 | 0.37 | 2,619 | 2,142 | 2,152 |
| 249/58 | 0.39 | 202,552 | 160,487 | 166,220 |
| 73/17 | 0.43 | 2,792 | 2,573 | 2,585 |
| 189/44 | 0.40 | 137,519 | 110,834 | 113,370 |
| 116/27 | 0.41 | 57,243 | 45,506 | 46,081 |
| 159/37 | 0.45 | 71,118 | 58,426 | 61,178 |
| 202/47 | 0.43 | 105,822 | 86,892 | 90,222 |
| 245/57 | 0.39 | 189,370 | 152,883 | 155,246 |
| 43/10 | 0.33 | 4,492 | 3,341 | 3,575 |
| 228/53 | 0.41 | 84,067 | 68,065 | 83,936 |
| 185/43 | 0.44 | 58,197 | 48,327 | 58,724 |
| 142/33 | 0.40 | 48,521 | 38,221 | 44,359 |
| 241/56 | 0.39 | 157,935 | 120,796 | 141,432 |
| 99/23 | 0.39 | 2,830 | 2,419 | 2,530 |
| 254/59 | 0.43 | 134,038 | 106,114 | 115,836 |
| 155/36 | 0.39 | 108,169 | 82,864 | 85,778 |
| 211/49 | 0.45 | 149,429 | 116,004 | 119,297 |
| 56/13 | 0.40 | 1,727 | 1,651 | 1,688 |
| 237/55 | 0.41 | 157,075 | 126,991 | 132,813 |
| 181/42 | 0.38 | 185,961 | 147,782 | 151,494 |
| 125/29 | 0.42 | 54,891 | 45,721 | 46,343 |
| 194/45 | 0.39 | 151,364 | 119,883 | 123,740 |

Total original reached states: 2,312,122.

## Replay

From this directory, using standard Python only:

~~~
python -B check.py survey.json original | diff -u original.json -
python -B check.py survey.json alternate | diff -u alternate.json -
~~~

The survey's discovery step used sparse floating power iteration only to
choose conservative rational exponents. It is not part of the proof:
survey.json fixes the necessary ban lists and the rational exponents;
check.py reconstructs exact guards, all graph edges, and the
positive-vector inequalities for every row, and separately verifies
the exhaustive list of reduced rationals. The independent audit
uses a different equation form and arm-read policy. Neither
implementation imports the older 4.2 proof or its receipts.
Both complete exact replays are stored. No numerical interval,
Lean or fixed upstream files are modified.
