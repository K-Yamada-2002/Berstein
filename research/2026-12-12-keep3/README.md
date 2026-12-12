# Keeping 3 after 3111312 extends the interval across 4.35

**Computer-assisted theorem, 2026-12-12.** With
$b=(618245-2348\sqrt{10})/140430$ we obtain

$$
 [b,4.35071]\ \subseteq\ L_3\cap M_3,\qquad
 4.349640191226409209 < b < 4.349640191226409210 .
$$

All witnesses use digits 1, 2 and 3, hence this holds for both
classical spectra. The upper endpoint overlaps the
[previous interval](../2026-12-12-period12/selective.md) starting at
$(38626-1885\sqrt{10})/7508$. This extends the left reach by
$0.0010666029374966\ldots$. The registry rounds the lower endpoint
inwards. The rightmost stretch of the chain to 4.52 uses the
[upstream-reported interval](../../docs/research-guide.md). Its
verification is separate. Sharpness below concerns the auxiliary
language alone. The actual component endpoint remains unknown.

Run from the repository root with Python 3.10+, Node.js and a C++17
compiler supporting 128-bit integers.

```sh
python3 -B research/2026-12-12-keep3/verify.py
```

[Replay](verify.py) · [Exact output](verification.json) ·
[Entry](chain.json) · [Search record](experiments.md).
The floating search and the result for the previous interval are
unnecessary for verification of this inclusion. There is no Lean claim.

## Change of language and exact background maximum

Read each arm outwards from a marked 3. Avoid the following words
separately on each arm, with no ban across the mark.

```text
1313  3131  21312  31113121  12131113  21113121  12131112
1111131213  3121311111  1111131212  2121311111
31113122  22131113
```

The first eleven are those of the [selective table](../2026-12-12-adaptive-selective10/README.md).
Its maximizing background has the finite center `213111 3 122313`.
The last two bans remove this occurrence and its reflection.
After `3111312`, the old list already excluded 1. We now exclude
2 and retain 3. In particular `31113123` followed by all 2s is legal.
This distinction leaves additional continuations available for coverage.

For the unmarked two-sided language use these two tails at a 3.

$$
 U=1111\,\overline{2313},\qquad V=12131111\,\overline{2313}.
$$

Writing $t$ for the fractional tail with pure period `2313` gives
$9t^2+30t-15=0$ and $t=(-5+2\sqrt{10})/3$. Prepending the two stems
by $x\mapsto 1/(d+x)$ in reverse digit order gives the values

$$
 x=\frac23-\frac{\sqrt{10}}{60},\qquad
 y=\frac{6889}{9362}-\frac{\sqrt{10}}{18724},\qquad 3+x+y=b .
$$

They are legal together. Six copies of the period after each stem
suffice for all windows of length at most ten, including every phase
and the central joins.

For the upper bound [the exact guard](../2026-12-12-period12/selective.py)
and [window check](../2026-12-12-period12/sharp.py) are called with
these thirteen bans, both stems, the new physical root and radius 13.
Every tail lies in $[1/4,4/5]$. Digits 1 and 2 give height at most 3.6.
At a 3, bound both fractional parts from above by applying their known
digits to the interval. Discard a window if its upper height is strictly
below $4.349640191226409209$. Within distance 1 through 13 of the mark
all 26 positions are discarded, using the fixed arm digits and applying
bans separately to the portions on each side.

Every 3 farther away has a legal radius-13 window. Only the pair
`1111231323132 / 1213111123132` and its reflection survive in the
unmarked check. These are the initial segments of $U,V$. After a match
of length $i\ge13$, the next digit is optimal among legal choices
in alternating order, preferring smaller digits at even $i$. For a
stem of length $m$ check all indices up to but excluding
$\max(13,m+9)+4$. Once the last nine digits are periodic, four steps
preserve parity and every relevant suffix. Disjoint one-digit cylinders
therefore make any first difference within a legal arm decrease its
value. An inward comparison has to differ **before** reaching the
exceptional mark. The fixed reversed prefixes `21121` and `32111`
immediately before it occur in neither extremal word. These checks
prove the noncentral bound $b$ and the exact maximum on the unmarked
language. The two additional radius-18 rational and directed integer
checks give the weaker bound 4.34964019123 independently.

## A fixed cover with eight choices of the ratio interval

Use the [adaptive construction and transport proof](../2026-12-12-adaptive-bins/README.md).
For a prefix $w$ write $F_w(x)=(Ax+B)/(Cx+D)$ and $r=C/D$.
Anchor at the admissible tail $a$ minimizing $F_w$, with

$$
 Z_w(x)=\frac{F_w(x)-F_w(a)}{|F'_w(a)|}
       =(-1)^{|w|}(x-a)\frac{1+ra}{1+rx}.
$$

In these coordinates the sum above its minimum is scaled to
$Z_l(x)+\lambda Z_r(y)$, where $\lambda$ is the right absolute
anchor derivative divided by the left one. The
[input audit](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks the 106 side states (legal suffix, parity and last two digits),
their invariant shape ranges after twelve refinements, legal transitions,
tail identities, derivative bounds, equality tags and the 92,561 menu
pairs. Each move extends at least one arm.

There are 64 equal target atoms in each sum hull. For $P=509/500$
the ratio bins are $[P^k,P^{k+1}]$ with $-155\le k<155$. Store
one 64-bit word per ordered geometry $106i+j$ and negative bin, in
little-endian order. Swapping arms sends $\lambda$ to $1/\lambda$
and the bin to $-1-k$, preserving the affine target coordinate.

The [fixed checker](../2026-12-12-adaptive-bins/verify.cpp) first tries
to cover the atom on the entire parent bin. For remaining atoms it
checks **eight** closed subintervals with endpoints $P^{k+i/8}$.
[Exact cuts](../2026-12-12-adaptive-bins/cuts.py) use eighth powers
to bracket the values on a dyadic grid. The proposed chain may differ
between pieces. Every child still uses the original table.

For a piece $[P^{s/8},P^{t/8}]$, left and right derivative multipliers
$X,Y$ and a proposed inclusive child bin range $[j,k']$, require

$$
 P^{j-s/8}\sup X\le\inf Y,\qquad
 \sup Y\le P^{k'+1-t/8}\inf X .
$$

Certified equal constant multipliers preserve the bin. Each proposed
run of child atoms must be adopted in every required bin. Differences
of consecutive endpoints are bounded by the same integer transport
inequalities as in the adaptive proof. Given lower bounds $p,q$ on
the two sides, require $p+\min(\lambda_{\min}q,\lambda_{\max}q)\ge0$.
The initial frontier is the lower target endpoint, each run starts
at or below the frontier, its end becomes the next frontier, and the
last frontier reaches the upper target endpoint. For any point select
the first run reaching it. This justifies coverage regardless of the
order in which the search proposed runs.

The replay accepts **86,287,631 stored rows** on 11,236 geometries.
It subdivides 109,570 rows and retries 86 piece checks. Only the
side-count limit in a temporary copy is raised from 100 to 120,
and the wrapper checks the actual count 106. Even the full flattened
index space $106^2\cdot311\cdot64$ fits in a signed 32-bit integer.
The bitmap is immutable during verification.

### Why quarters can lose a row

[An exact comparison](quarter.py) takes geometry 14 (states 0 and 14),
bin $-87$, **last quarter**, zero-based atom 2. Set the left shape to
its lower endpoint, the right shape to its upper endpoint and
$\lambda=0.214662$. This lies strictly in the specified quarter.
Require a common child run across the entire derivative image of that
quarter. Use the narrowest bin range implied by the stored derivative
bounds, comparing fourth powers exactly and keeping the constant-tag
exception. Intersect all corresponding bitmaps for each legal move.

Even with outward rounding all **5,777** available runs miss the closed
interval $[0.020582,0.020589]$ within that parent atom in the scaled
coordinate. Thus quarters fail the common-run rule for this fixed table.
The two eighths covering the same quarter pass. This comparison concerns
a uniform box test. It assumes no realization of the sampled parameters
by actual prefixes, and implies neither a spectral gap nor failure of
other tables.

## Physical entry and limits

The single root `12112 / 11123` uses geometry 1666, bin $-39$ and
atoms 5 through 62 inclusive. The
[BigInt check](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
with the target count 32 changed to 64 in a temporary copy verifies the
physical bounds, shape, ratio and adopted bytes. The covered range
$[4.3496401912264,4.35071]$ starts strictly below $b$.

Fix a target in $[b,4.35071]$. Select a covering run and then a child
atom containing the target. Repeat with the actual prefixes and
parameters. At least one prefix grows at every step. If one length
remained bounded its anchor derivative would be bounded away from zero,
while the other would tend to zero by growth of continuants. The ratio
stays in a compact positive interval, so both lengths diverge. The
nested cylinders shrink to a pair of legal tails attaining the target
at the mark. The exact noncentral bound gives the Markov assertion.

For the Lagrange assertion, concatenate increasingly long centered
blocks. At each outward cut append a pad determined by the longest
suffix that is a proper prefix of a ban. Place ten 2s between the
padded arms and reverse the next left arm including its pad. The
[finite check](../2026-12-04-finite-guard/finite-guard.py) verifies
all $55^2$ pairs of states. No ban crosses the separator, and the
suffixes determine all possible newly created bans. The marked heights
tend to the target. At bounded distance from the marks any limiting
word along a fixed offset is a shift of the original construction.
At distances tending to infinity it belongs to the unmarked language.
Continuity of height gives the same target as limsup, including at $b$.
