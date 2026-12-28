# Proof that a possible departure has a padded approximation

Use $D_+,P_+$ for the two [departure costs](README.md) and fix
$t\in[4.1,4.312]$. Suppose $D_+\le t$. At a first mismatch after
a periodic past, two different continuations are legal. One is
the old period and the other begins with the mismatch. All digits
are ternary because the bound precludes 5 or higher, then
precludes 4 by $4+2/5$.

A **separator** is an infinite continuation whose fraction is
weakly between the two, approximated by finite words followed
by $2^\infty$ with every new site at height at most $t$.
At each unchanged position the right arm for the separator is
between the old arms, possibly in reverse order. This follows
by applying the same strictly monotone continued-fraction map.
The heights at these old positions are thus at most $t$ for
the limiting separator. The padded approximations raise their
supremum by at most an error tending to zero, since every such
map has derivative magnitude at most 1 on $[0,1]$. The new sites
already meet the bound. This proves $P_+\le t$. The padded
paths really depart unless the original period is all 2s, a
case solved directly by inserting a single 1. All binary cases
are immediate as well.

A split 1/3 has separator $2^\infty$. Outside
$J=[4.127328,4.216371]$ use the
[short past separators](../2026-12-28-crossings/separators.md).
At the upper end the exceptional period involving `1313` is
above the entire range considered here. Inside $J$ use the
following computation. In the single-parity case with periodic
height in $[4.1,4.312]$ the [direct descent](descent.md) suffices
already. For a departure from the other direction use the
reversed period, covered by the same enumeration.

## Finite reduction on a prescribed period

[check.cpp](check.cpp) generates strictly least primitive rotations.
The recursion fixes the first digit, and each later letter is either
the one a current candidate period back or any larger digit. A
larger digit resets the candidate length to the length written
so far. The implementation checks every output against **every**
other rotation. Distinct paths in the recursion differ at a
written letter, since the outgoing choices are distinct. For
each length $n$ it verifies $\sum_{d\mid n}dN_d=3^n$, where
$N_d$ is the number of outputs of length $d$. Since each output
of length $d$ contributes $d$ distinct rotations to the length
$n$ words of least period $d$, this checks completeness without
requiring a generation theorem.

For a periodic past at a cut use the last full even period $v$,
doubling the primitive one if its length is odd. For a direct
test it suffices to bound the heights in $v$ and on the new
side, provided the old unmodified height is below or equal to
the cap. Earlier positions are controlled by the same
[increasing contraction](descent.md#one-side). We can thus try
a direct departure at **any** phase. If it works at a threshold
$a$, it covers the entire range of larger thresholds for which
the original orbit is admissible. The threshold variable only
needs to run upwards from the greater of the left endpoint of
$J$ and a lower enclosure of the periodic maximum. When only
3 sites are used in that enclosure, all other sites are below 4.
The periodic arm bounds use at least 52 digits.

If the direct search fails at this lower test, find a higher
threshold with a direct departure or take the right end of
$J$. Subdivide the remaining closed band adaptively. For every
leaf $[a,b]$ either the direct test works at $a$, or we handle
every phase and every adjacent alternative by an impossibility
test or a separator. This is a test on a continuum of real
numbers, with thresholds stored as grid integers, including
the endpoints. The upper bound for necessary conditions is $b$
plus one grid unit. Thus using the lower test at $a$ does not
rely on any strict lower bound on the unknown departure cost.

## Necessary and sufficient tests

Use $K=[.263,.792]$ and the [two interval updates](../2026-12-28-split-bounds/README.md#necessary-and-sufficient-intervals).
For clarity, if $R$ encloses the past fraction and $Z$ is
the unread tail constraint, on reading $d$ use
$$
 R'=F_d(R),\qquad Z'=K\cap[1/\sup Z-d,1/\inf Z-d]\cap(-\infty,T-d-r].
$$
Round $R'$ outwards. Use $r=\inf R$ and round $Z'$ outwards
for necessary tests at the upper threshold. Use $r=\sup R$
and round $Z'$ inwards at the lower threshold for sufficient
tests. Start with $Z=K$ before the prescribed $v$ and the
corresponding periodic enclosure for $R$. In a direct test
read $v$ and an extension, accepting only when $Z$ contains
the entire enclosure of $\sqrt2-1$ for the final 2s. Failing
to find this within the budgets is inconclusive. In a necessary
test an empty $Z$ or empty tree through a specified depth
excludes that branch.

At each adjacent split we may analyze **either** first digit.
For the smaller digit find a lower bound for its fractional value,
for the larger an upper bound. A suitable bound with the given
first digit lies between the two continuations by digit separation.
The same applies when bounding the periodic side. Try a finite
prefix in alternating fractional order, always taking the first
one not excluded through the prescribed depth. Failure to find
any prefix rules the branch out. If found, discard a short final
part, since late choices might have no long continuation, and
try an eventually periodic bound $ap^\infty$ agreeing with the
remaining $h$ digits, where $p$ has even length. Here $a$ denotes
a word.

No first improvement in the first $h$ digits is possible, since
it would have been visited earlier. Require
$h-|a|\ge r_0+|p|$. A later improvement lies within a period with
at least $r_0$ periodic digits already preceding that period.
Starting with those digits from free enclosures, test each preferred
digit at the first difference within one period. Exclude through
a fixed additional length. This handles all later periods, since
the parity repeats. If a rule gives up, that attempt cannot
supply a bound.

## Inserting the bound

Take $B$ to be the shortest whole power of $p$ with length at
least $r_0$. Check approximations
$$
                   aB\,p^m\,B e\,2^\infty\qquad(m\ge0)
$$
for a finite word $e$. At the initial $aB$ start with the periodic
past at the cut and use right exterior $B$ with arbitrary remainder
in $K$. At each middle period use $B$ on both sides. At the last
$B$ and ending $e$ use the preceding $B$ and the all-2 tail.
The checks cover **every** $m$, and the expansions tend to the
bound. Only the new sites are tested here. The C++ code uses
upper heights from both arms and allows a searched ending using
the sufficient test as well. The finer Python code uses the
sufficient interval test with the entire required right exterior
for each of the three parts. For either implementation the
resulting new heights are at most the lower threshold.

## Precision and termination

|Parameter|[C++](check.cpp)|[Python](fine.py)|
|---|---:|---:|
|Integer grid denominator|$10^{18}$|$10^{60}$|
|Initial periodic digits, at least|52|180|
|Prefix length $h$, fallback|144, 1440|348, 1536|
|Discarded final digits|24|76|
|Context $r_0$|40|104|
|Additional digits for cyclic exclusion|24|76|
|Initial mismatch lookahead|12|30|
|Maximum subdivision depth|62|210|

Use reciprocals $\lfloor Q^2/x\rfloor$ and
$1+\lfloor(Q^2-1)/x\rfloor$ and check the all-2 enclosure by
squaring. In C++ the values in grid units are below $5Q$
in magnitude, and products involving $Q^2$ are below $4Q^2$
in magnitude in signed 128-bit arithmetic. The denominator
products for the separate [parity check](parity.cpp) also
fit, since each continuant is at most $4^{16}$ and the
discriminant comparison after clearing denominators is below
$10^8(4^{16})^2$. Its grid has $Q=2^{60}$, also within
the stated arithmetic ranges.

The C++ pass defers the **whole word** whenever any subdivision
remains unresolved. The Python pass starts afresh for every
such word, covering its whole relevant range. Its 35 words
required 365 visits and 341 successful bound tests, reaching
period length 208. The [record](fine.txt) is a success only
in combination with the full [word and deferral list](cases.txt).
The implication from $P_+\le t$ to $D_+\le t$ follows by inclusion
and the minimum property. This proves (1).
