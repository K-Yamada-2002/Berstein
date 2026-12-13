# One palindrome extends the interval to 4.346766155661440370…

**Computer-assisted theorem, 2026-12-13.** Let

$$
 b=\frac{237171010-12687\sqrt{10}}{54553404}.
$$

Then
$$
 [b,4.34678]\subseteq L_3\cap M_3,\qquad
 4.346766155661440370<b<4.346766155661440371 .
$$

The upper end strictly exceeds the [previous lower reach](../2026-12-13-eight-letter/README.md)
$4.346779364408751622\ldots$. The gain to the left is about
0.00001320874731. The registry rounds the new lower endpoint inward.
The maximum of the auxiliary language is sharp. We leave open the
true endpoint of the spectral component.

## Reproduce

Use Python 3.10+ with assertions, Node.js 18+ and a C++17 compiler
supporting 128-bit integers, from the repository root.

```sh
here=research/2026-12-13-palindrome13
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

[Driver](verify.py) · [Output](verification.json) · [Entry](chain.json) ·
[Parameters and other trials](experiments.md).
The proof uses the checks below and the infinite-sequence argument.
No Lean formalization is claimed.

## The new background and the guard at a marked 3

The two arms are read outwards. They avoid these 14 words separately.

```text
1313 3131 21312 31113121 12131113 21113121 12131112
11131213 31213111 1111131212 2121311111 31113122 22131113
1213111113121
```

The last line is the sole addition to #70. Its middle five 1s
occur between `1213` and `3121`. The preceding extremal configuration
has `121311111` immediately to the left of its central 3 and begins
`121` on the right, so the word excludes that maximum in the
unmarked language. The palindrome leaves shorter occurrences of
`111113121` available in other contexts. There is no ban across
the **exceptional** mark. There we prescribe the arms `1222 / 11132`.

The new extremal pair for an ordinary 3 is
$$
 U=11111312\,\overline{2313},\qquad V=12111312\,\overline{2313}.
$$
The value $t=(-5+2\sqrt{10})/3$ is positive and fixed by the
continued-fraction map for `2313`. Prepending the two initial words
gives the fractional values
$$
 x=\frac{2041}{3282}-\frac{\sqrt{10}}{6564},\qquad
 y=\frac{18092-2\sqrt{10}}{24933},\qquad 3+x+y=b .
$$
The driver works in $\mathbb Q(\sqrt{10})$ and checks the bracket
by squaring positive quantities.

* Every ternary fractional tail lies in $[1/4,4/5]$. A digit 1 or 2
  has height at most $18/5$. The [radius-15 enumeration](../2026-12-12-period12/sharp.py)
  uses exact rational images of this interval. It fixes any part
  of the entry lying in each window. All 30 noncentral positions
  within distance 15 of the exceptional mark have upper height
  below 4.346766155661440370. Windows meeting the mark enforce
  bans only in each arm.
* Elsewhere the entire window is legal. The only two initial pairs
  whose upper bounds reach the test threshold are
  `111113122313231 / 121113122313231` and its reflection.
  These agree with $U,V$. The digit images are disjoint and ordered,
  and each reciprocal reverses order. For every matched length
  $15\le i<24$ the prescribed next digit is the best legal one,
  preferring the smallest digit at even $i$. After the eight initial
  digits and twelve more, the suffix and parity repeat every four
  steps. Twelve is the maximum length of a proper prefix of a ban.
  The six sampled periods after each initial word cover every
  needed context and demonstrate joint legality of the extremal arms.
* A comparison toward the mark must first differ within its own
  arm, since neither reversed entry word occurs in either extremal
  tail. Hence the comparison never needs a ban across the mark.
  Each first difference lowers the value of that arm. This gives
  the bound $b$ at every noncentral position and proves sharpness
  in the unmarked language.

Two [independent finite-window calculations](../2026-12-04-finite-guard/README.md)
at radius 20 verify the weaker bound 4.346766155662, using rational
and directed integer arithmetic.

## The fixed family and the physical entry

Use the [same normalized coordinates and eight-piece rule](../2026-12-13-eight-letter/README.md#fixed-table-and-actual-entrances)
as #70. For a word $w$ with fractional map
$F_w(x)=(Ax+B)/(Cx+D)$ put $r=C/D$. Subtract the lower endpoint
$F_w(a)$ and divide by $|F_w'(a)|$. The coordinate becomes
$$
 Z_w(x)=(-1)^{|w|}(x-a)\frac{1+ra}{1+rx}.
$$
The relative weight of the right coordinate is the right-to-left
ratio of the absolute derivatives at the two anchors.

The [input audit](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks the state graph and transition legality, invariant shape bounds,
extremal tails, equality tags, derivative enclosures, 117,203 offered
extension pairs and the 64 equal target atoms. A state uses the
longest suffix that is a proper prefix of a ban, parity and the last
two digits. There are 120 side states and 14,400 ordered pairs.

For $P=509/500$ use bins $[P^k,P^{k+1}]$, $-155\le k<155$.
Swap arms to reduce to $k<0$ via $k\mapsto-1-k$.
The [fixed checker](../2026-12-12-adaptive-bins/verify.cpp) checks
every adopted interval on the entire ratio bin or separately on
each of eight closed logarithmic subintervals, using
[certified dyadic cuts](../2026-12-12-adaptive-bins/cuts.py).
Every successor run must occur throughout a consecutive set of bins
covering its certified ratio range, with the same original child grid.
The [transport inequalities](../2026-12-12-adaptive-bins/README.md#why-local-subdivision-works)
compare the start of each run to the preceding frontier and the
last end to the target. Only integer comparisons with outward
bounds can accept a chain.

As in #70 the only temporary change to the fixed C++ checker is
the allocation limit of 120 states. All **111,928,561** stored rows
passed, including 138,706 subdivided rows and 93 fallback checks.
The [BigInt entry audit](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
is used with 64 atoms in place of 32. The actual shapes, ratio,
adopted run and physical endpoints are verified for the single entry.

| Outward arms | Geometry | Bin | Atoms, inclusive | Checked projection |
|---|---:|---:|---:|---|
| `1222 / 11132` | 9649 | −65 | 1–59 | [4.3467661556614, 4.34678] |

## Infinite descent and recurrence

For a target in $[b,4.34678]$, start in that entry and choose
successive covering runs and atoms containing it. Each step grows
at least one arm. If only one arm grew without bound, its derivative
would tend to zero by continuant growth while the other stayed
bounded away from zero. This contradicts the bounded positive ratio
range. Both cylinders shrink to points, attaining the prescribed
central value. The preceding noncentral bound proves membership in
$M_3$, also when the target equals $b$.

Use increasingly long centered blocks. At each cut take the pad
of the longest suffix state and separate the outward pad from the
reversed incoming pad and arm by thirteen 2s. The check verifies
all $62^2=3844$ joins and exhausts the suffix states. The separators
can grow since no ban is made entirely of 2s. Any local limit at
bounded distance from the marks is a shift of the original word.
Far from them all local limits are unmarked and legal. No limiting
height exceeds the target, and the heights at the marks converge
to it. This gives the claimed $L_3$ membership.
