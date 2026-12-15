# One entry, its sharp relative gaps and a local change of language

2026-12-15. Based on [#88](../2026-12-15-wide-step/README.md) at
`11059ae4bdcf97a397c9c4dfb558e353557ab26d`. Let $S=L_3\cap M_3$.
Both windows below have **uniform distance bounds**, including their
endpoints. The gap column concerns any open subinterval missing $S$,
by applying the distance bound at its midpoint.

| Window | Distance to $S$ at most | Gap width at most |
|---|---:|---:|
| [4.343094, 4.344697] | $10^{-16}$ | $2\cdot10^{-16}$ |
| [4.34309737, 4.34309785] | $2\cdot10^{-19}$ | $4\cdot10^{-19}$ |

The first bound covers the entire proposed step from 4.343461952988399153
through the old endpoint. It improves the local ceiling of #88 by a
factor of 40. On [4.343098, 4.344697] a single five-ban entry suffices.
The larger window in the table combines six five-ban projections with
one local change for the smaller window. Zero-error closure remains open. The known
interval endpoint, registry and figure are unchanged.

There is also an infinite result. In the five-ban entry, the sharp
limsup of gap width divided by distance from the lower corner is
**0.61410029595168…**. Allowing one controlled violation, still legal
in the 17-word language, reduces the limsup to **at most 0.585**.
Along a sequence attaining the original limsup each hole contains
a Cantor set of common spectral points. See [the proof](corner.md).
The gaps here belong to a specific set of sums.

## The two entries

Mark a 3 and read both arms outwards. Write $[w]$ for the fractional
continued fraction and let $K$ be the compact set of marked heights
$3+[u]+[v]$ with prefixes `12211 / 11132`, avoiding
$F=$ **1313, 3131, 21312, 111312, 213111** separately on the arms.
Every ban of [the 17-word set](../2026-12-15-wide-step/ridge.json)
contains a member of $F$. In particular the first computation works
within that same 17-word entry. Its stronger restriction lets us reuse
34 side states in place of 125.

The second computation starts with **1221113123 / 11132**. At position
−7 (the first 3 on the left) restart the five-ban rule. Thus the
outward substring beginning at −8 starts with `123` and must avoid $F$.
No 17-word ban can begin in the first seven digits, as checked against
the prefix, and all remaining digits satisfy the stronger rule.
The entire prefix has bottom row $(348,1169)$ and even parity.
The suffix `123` after the restart determines the automaton context
and final two digits. Using just the suffix matrix or its parity
would misplace the arm. The right prefix is unchanged.

### Why a second entry is needed

For each arm, work from its minimizing continuation and take the
children in increasing order at depth 4 on the left and 2 on the right
after the respective prefixes. Keep following the minimum up to that
depth. The first two children there are

| Arm | First | Second |
|---|---|---|
| Left | 1221113111 | 1221113112 |
| Right | 11132131 | 11132132 |

Measure from the arm minimum. Let $A_i$ be the maximum in the first
child and $B_i$ the minimum in the second. All earlier departures
are farther away by first difference. With $m=\min K$, the interval
$(m+A_1+A_2,m+\min(B_1,B_2))$ is therefore a maximal gap of $K$
when nonempty. Each endpoint is attained. [Exact bounds](corner.json)
put the two ends respectively in the open decimal cells of length
$10^{-17}$ starting at **4.34309759436798344** and **4.34309772314354153**.
The second projection covers this entire gap at the stated error.
The corresponding computation from the maximum at depths 5 and 4
gives another gap of $K$, with left and right endpoints in the cells
starting at 4.34470239839383728 and 4.34470242383870620. This latter
gap lies wholly inside the previously certified common interval.

### Verification of every target

[Driver](density.py) · [receipt](density.json).
The driver regenerates the graph and finite levels and runs the
[unfolded input audit and fixed checker used in #88](../2026-12-15-wide-step/verify.py).
See [the finite induction](../2026-12-13-moving-bands/README.md#1-what-a-state-asserts).
The table covers 1,156 ordered geometries, with 10,453,856 maximal
level checks and no failure. It only certifies errors up to level 56.
For anchor derivatives $D_i$, parity weights $w_i=2+p_i$ and level $h$,
each accepted moving band has distance at most
$\sqrt{2^{-h}w_1 w_2 D_1 D_2}$ from the actual sum set.

The [projector](../2026-12-13-shared-shapes/cover.cpp) checks the
two concrete shapes and all ratio bins meeting the enclosed derivative
ratio, and rounds the projected endpoints inward. The requested
endpoints are rounded outward. With $U=2^{48}$, precision denominator
$B$ and positive lower integer anchor denominator bounds $d_i^-$,
every advance satisfies
$$
 B\lceil U\sqrt{2^{-h}w_1w_2}\rceil \le U d_1^- d_2^-.
$$
This certifies distance $1/B$ over a whole interval of targets.
The grid limits which advances can be proved. It does not round
the approximating spectral point to a grid point. In particular
$1/B$ may be smaller than $1/U$. The only C++ changes are input
limits. Even at $B=5\cdot10^{18}<2^{63}$ the left product is below
$2^{113}$ in signed 128-bit arithmetic. The other integer bounds
are [unchanged](../2026-12-15-wide-step/README.md#proof-of-the-finite-distance-bounds).
The five-ban projections cover [4.343094, 4.34309738] and
[4.34309783, 4.344697] in 1,116,231 advances, including 1,112,510
above 4.343098. The second entry takes 164,789 advances on the
smaller window and overlaps both pieces. Thus every point of the
larger window inherits the weaker of the two bounds.

### All competitors and the Lagrange realization

The two independent [finite guards](../2026-12-04-finite-guard/README.md)
use exact fractions and directed integers respectively. For $K$,
the first projection checks radius 19 at ceiling 4.3260193.
The following argument also works with the separate radius-8 checks
at 4.34. A digit below 3 gives height at most 3.6.

For the second entry a radius-8 window missing both positions 0 and
−7 is ordinary. A window containing only 0 uses the guard for
`12211 / 11132`. One containing only −7 uses `111221 / 123` in the
direction toward 0 and away from 0, respectively. Windows containing
both have centers from −8 to 1. The only 3s there are the two marked
digits. The height at −7 is at most
$3+\sup[111221]+\sup[123]<4.34$ with arbitrary ternary tails in
$[1/4,4/5]$. All approximating marked heights exceed 4.34. The marked
value is thus a Markov value.

For each realization concatenate increasing centered blocks, cut well
outside both marks, padding their live end contexts and inserting
growing runs of twos. Both arms are eventually five-ban legal.
All 256 ordered joins were checked. Reversal preserves $F$ and longer
separators cannot introduce a new ban. Limits far from marks are
ordinary, and at bounded distance from a mark the limits are shifts of
the original word by cylinder contraction. The heights at the centers
tend to the claimed value. Hence the limsup equals that value, giving
membership in $L_3$ as well. The same argument applies to a fixed
more distant exception in [the infinite construction](corner.md).

## Replay

From the repository root on a little-endian machine with Python 3.10+,
Node.js and a C++17 compiler supporting 128-bit integers, run

```sh
d=research/2026-12-15-bridge
python3 -B "$d/corner.py" | diff -u "$d/corner.json" -
python3 -B "$d/density.py" > /tmp/berstein-bridge-replay.json
```

The mathematical replay checks the graph, geometry and full generated
finite table, then verifies all projected windows and guards. Discovery
can yield a different table on another compiler. The original receipt
is [density.json](density.json); with Debian GCC 14.2 the complete replay
matches [density-gcc14.json](density-gcc14.json), with different table
bytes and ten fewer split rows, but identical projections and guards.
Use a byte-for-byte comparison only against a receipt for the same
generated table. See [independent review](independent-review.md).


Both use assertions. Discovery order can affect table hashes on another
host. The checker verifies the actual table used in projection.
[Search log and unresolved closure](experiments.md). No Lean claim.

## Repeated exceptions

There is an infinite version of the guard, independent of the positive
error tables. Use the original entry, optionally with the early
exception at −7 just described. On either outward arm allow arbitrarily
many further exceptional 3s subject to the following rules.

1. Each further exception is the center of
   `131113111` **3** `123222222`, in outward reading order.
2. These centers are at least 19 positions apart, also at distance at
   least 19 from 0 and from the optional early exception.
3. Every substring between successive exceptional digits on an arm,
   or before the first or after the last, avoids the five bans. The
   exceptional digits themselves are omitted in this test.

**Every marked height at least 4.34 so constructed belongs to both
ternary spectra.** To prove this, a 17-word ban meeting a new exceptional
digit would lie within the displayed 19-digit word, which passes the
direct check. A ban missing all exceptions is excluded by the five-ban
rule, with the early case already checked. Thus the arms remain inside
the 17-word language. The height at a new 3 is below 4.34 by free-tail
bounds. Every radius-8 window meeting it misses all other exceptional
digits and the mark. In the inward and outward directions use the
`11131113 / 123222222` guard. All other positions are covered by the
preceding argument. This gives the Markov assertion.

For the Lagrange assertion, on an arm with infinitely many exceptions
cut nine digits past successively more distant exceptions. This retains
both flanks of each included exception. An arm with finitely many can
be cut arbitrarily far out. At each cut the last nine or more digits
are in a five-ban legal segment, more than the required memory of five.
Use the same checked pads and long runs of twos. In local limits far
from the principal marks the secondary exceptions can persist. Every
such limit still satisfies the ordinary or single-exception radius-8
bound at the origin, including across a padded join. Hence all these
limits have height at most 4.34. Limits an integer offset from the
principal marks are shifts of the original realization. The argument
works also if the two cuts are at different distances tending to infinity.

For a concrete example inside the lower gap of $K$, start with
`1221113123 / 1113213223`, append ten 2s and one 1 to each arm,
then the displayed 19-digit word, and repeat it with independent
spacers `11` or `31`. The checked legal intervening segments have
center spacing 21. The first 20 digits on each arm already force
the height into $(4.34309765932405,4.34309765932407)$.
Fixing one arm and varying the other gives a Cantor set by injectivity
and continuity. This proves membership for infinite restarts without
assuming any interval coverage by these words.
