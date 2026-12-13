# The eleven-digit palindrome reaches 4.346708508203433408…

**Computer-assisted theorem, 2026-12-13.** Put

$$
 b=\frac{211500098518-3905605\sqrt{10}}{48654688372}.
$$

Then

$$
 [b,4.34677]\subseteq L_3\cap M_3,\qquad
 4.346708508203433408<b<4.346708508203433409 .
$$

The right end overlaps the [previous interval](../2026-12-13-palindrome13/README.md).
The gain to the left is approximately 0.00005764745801. The decimal
in the registry rounds inward. The maximum of the unmarked language
is sharp. The endpoint of the spectral component is unknown.

## Reproduce

Use Python 3.10+ with assertions, Node.js 18+ and a C++17 compiler
supporting 128-bit integers, from the repository root.

```sh
here=research/2026-12-13-palindrome11
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

[Driver](verify.py) · [Output](verification.json) · [Entry](chain.json) ·
[Discovery log](experiments.md). The proof combines exact checks with
the infinite-sequence arguments below. There is no Lean formalization.

## The new maximum

Apply these bans separately on the two outward arms.

```text
1313 3131 21312 31113121 12131113 21113121 12131112
11131213 31213111 1111131212 2121311111 31113122 22131113
21311111312
```

Removing the outer 1s from `1213111113121` also excludes the previous
unmarked maximizer. Its left arm begins with `11111312`. Read inwards
this gives `21311111`, then the central 3 and the initial `12` of
the other arm give the new ban. At the exceptional mark prescribe
`1222 / 11132` and impose no rule across the mark.

The maximizing arms for an ordinary 3 are

$$
 U=1111131113123313\,\overline{2313},
 \qquad V=12111312\,\overline{2313}.
$$

The positive fractional value $t=(-5+2\sqrt{10})/3$ is fixed by
the map of `2313`. Prepending the respective stems gives

$$
 x=\frac{5456201}{8781378}-\frac{\sqrt{10}}{17562756},\quad
 y=\frac{18092-2\sqrt{10}}{24933},\qquad 3+x+y=b .
$$

The driver computes in $\mathbb Q(\sqrt{10})$ and checks the
bracket by squaring positive numbers.

* Ternary fractional tails lie in the invariant interval $[1/4,4/5]$.
  Digits at most 2 give height at most $18/5$. The
  [radius-17 enumeration](../2026-12-12-period12/sharp.py) uses
  rational images of this interval. Within 17 of the mark it fixes
  every visible part of the entry and enforces the bans inside
  each arm. All 34 heights away from the mark are below
  4.346708508203433408.
* Further away the full window is ordinary. Only the ordered pair
  `11111311131233132 / 12111312231323132` and its reversal of sides
  can reach that threshold. The digit cylinders are disjoint and
  each reciprocal reverses order. For a match of length $i\ge17$
  the next legal digit of the sample is extremal, smallest for even
  $i$ and largest for odd $i$. This is checked through $i=29$ for
  $U$ and $i=21$ for $V$. Once the stem and ten more digits have
  passed, the suffix of length ten and parity repeat every four
  steps. Ten digits suffice for legality. Seven sampled periods on
  each side also check joint legality of the full extremizer.
* Inward comparison must differ before crossing the mark, since
  neither reversed entry occurs in either extremal arm. All
  substrings of the required lengths occur in the finite samples.
  Thus each first difference can only decrease the height. This
  proves the bound even at the exact left endpoint.

The [additional radius-20 checks](../2026-12-04-finite-guard/README.md)
use fractions and directed integers to confirm the weaker bound
4.346708508204.

## The fixed family and the physical entry

Use the [same normalized coordinates and eight-piece rule](../2026-12-13-palindrome13/README.md#the-fixed-family-and-the-physical-entry)
as #71. For a word $w$ with fractional map
$F_w(x)=(Ax+B)/(Cx+D)$ put $r=C/D$. Subtract the lower endpoint
$F_w(a)$ and divide by $|F_w'(a)|$. The coordinate becomes
$$
 Z_w(x)=(-1)^{|w|}(x-a)\frac{1+ra}{1+rx}.
$$
The relative weight of the right coordinate is the right-to-left
ratio of the absolute derivatives at the two anchors.

The [input audit](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks the state graph and transition legality, invariant shape bounds,
extremal tails, equality tags, derivative enclosures, 125,114 offered
extension pairs and the 64 equal target atoms. A state uses the
longest suffix that is a proper prefix of a ban, parity and the last
two digits. There are 122 side states and 14,884 ordered pairs.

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

As in #71 the only temporary change to the fixed C++ checker is
the allocation limit of 122 states. All **116,050,309** stored rows
passed, including 147,796 subdivided rows and 86 fallback checks.
The [BigInt entry audit](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
is used with 64 atoms in place of 32. The actual shapes, ratio,
adopted run and physical endpoints are verified for the single entry.

| Outward arms | Geometry | Bin | Atoms, inclusive | Checked projection |
|---|---:|---:|---:|---|
| `1222 / 11132` | 10043 | −65 | 1–59 | [4.3467085082034, 4.34677] |

## Infinite descent and recurrence

For a target in $[b,4.34677]$, start in that entry and choose
successive covering runs and atoms containing it. Each step grows
at least one arm. If only one arm grew without bound, its derivative
would tend to zero by continuant growth while the other stayed
bounded away from zero. This contradicts the bounded positive ratio
range. Both cylinders shrink to points, attaining the prescribed
central value. The preceding noncentral bound proves membership in
$M_3$, also when the target equals $b$.

Use increasingly long centered blocks. At each cut take the pad
of the longest suffix state and separate the outward pad from the
reversed incoming pad and arm by eleven 2s. The check verifies
all $63^2=3969$ joins and exhausts the suffix states. The separators
can grow since no ban is made entirely of 2s. Any local limit at
bounded distance from the marks is a shift of the original word.
Far from them all local limits are unmarked and legal. No limiting
height exceeds the target, and the heights at the marks converge
to it. This gives the claimed $L_3$ membership.
