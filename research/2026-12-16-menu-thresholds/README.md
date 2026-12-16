# How often must a two-digit entry change?

2026-12-16. For the window
$W=[L,U]=[4.343461952988399153,4.343891464532065090]$
we determine the optimal uniform errors for **one through five consecutive pieces**.
At $10^{-16}$ the minimum is **six pieces, using just four distinct pairs**.
The order of the last five pieces is forced if both counts are minimal.
The same lower bounds apply at zero error. Existence at zero error remains open.

## Statement

Read the two arms outwards from a marked 3. A label `ij/kl` fixes the prefixes
`12211ij / 11132kl`. Its compact set consists of all sums
$3+[0;u]+[0;v]$ of infinite arms with these prefixes avoiding the
[17 words G](../2026-12-15-wide-step/ridge.json) separately on each arm.
For each piece of a partition of $W$ into closed intervals with shared
endpoints, choose a single label. Its error is the maximum distance of a
target on that piece to the corresponding compact set. A witness may lie
outside $W$. Let $e_k$ be the minimum possible worst error with at most
$k$ pieces. Requiring the witnessing heights also to belong to
$S=L_3\cap M_3$ gives the same results below.

Write $A=$ `11/11`, $B=$ `11/22`, $C=$ `11/21`, $D=$ `12/31`,
$E=$ `23/12`. Take **any** $X$ in `11/12, 11/13, 13/22, 13/23`.
Let $a=\min A$, $b=\max A$, $c=\min C$, identifying labels with their sets.
The two gaps $(p,q)$ and $(r,s)$ are specified below.

| Pieces | Optimal error or upper bound | Approximate size | Assignment from left to right |
|---:|---|---:|---|
| 1 | $U-b$ | 1.83024204 × 10⁻⁴ | A |
| 2 | $(c-b)/2$ | 1.45501561 × 10⁻⁵ | A C |
| 3 | $a-L$ | 8.85310934 × 10⁻⁶ | A B C |
| 4 | $(q-p)/2$ | 1.39233910 × 10⁻⁸ | X A B C |
| 5 | $(s-r)/2$ | 8.17675139 × 10⁻¹³ | X A D E C |
| 6 | $\le 10^{-16}$ | upper bound only | X A B C B C |

[Exact coefficients](exact.json) give $e_k=x+y\sqrt{10}$ in order for
$1\le k\le5$. [Directed bounds](thresholds.json) enclose each number to
within $3\cdot10^{-30}$. For one to three labels the same optima hold
even if the label can change arbitrarily often.

For error **strictly below** $e_4$, any menu of at most four labels must
be one of the four sets $\{X,A,B,C\}$. Each requires at least six pieces.
In particular attaining $e_5$ in five pieces requires five distinct labels.
For $10^{-16}\le\varepsilon<e_5$ six pieces are optimal even with
unlimited labels, and all four minimal menus work. These restrictions
concern this one root and choice of prefix lengths. They imply neither
gaps of $S$ nor a new interval inclusion.

## Endpoints and exclusions

[thresholds.py](thresholds.py) works in units of $10^{-30}$. The maps
$x\mapsto1/(d+x)$ for ternary digits preserve $J=[1/4,4/5]$ and their
three images are pairwise disjoint. Every legal prefix has a legal
successor by checking all proper-prefix contexts of G. Thus the first
different digit determines order and the greedy minimum and maximum
are attained. Starting from an odd-length prefix the minimum chooses
the least available digit, then the greatest, and so on. Reverse these
choices for the maximum. After 48 further digits we map both ends of
$J$ through the full continued fraction matrix and round outwards.

For each of the two decimal probes below, split the wider arm of each
remaining rectangle, keeping every legal child, until its entire hull
lies strictly to one side. In each group compare **attained extrema**
using disjoint rational enclosures. The maximizing left rectangle and
minimizing right rectangle give the exact gap endpoints by greedy
continuation on both arms.

| Label and probe | Rectangles left / right | Maximum on left | Minimum on right |
|---|---:|---|---|
| C at 4.34382903543 | 13 / 4 | `122111111213 / 11132213112` | `122111111213 / 11132213111` |
| D at 4.34371126470951 | 19 / 26 | `1221112131131213 / 111323111123133` | `1221112131131213 / 111323111123132` |

These define $(p,q)$ in C and $(r,s)$ in D. [exact.py](exact.py)
checks that each relevant greedy continuation reaches a repeated state
(last nine digits and parity) after one period `2313`. The period map
is $(4x+15)/(9x+34)$, with positive fixed point $(-5+2\sqrt{10})/3$.
Prepending the finite part and comparing by signed rational squares
checks the exact formulas against the directed bounds.

## Lower bounds

Let $m=(b+c)/2$, $m_4=(p+q)/2$, $m_5=(r+s)/2$. For an attempted error
strictly smaller than $e_k$, enclose each target with radius $e_k$,
rounding both target and radius outwards. For each of the 81 labels,
prune only disjoint hulls. Keep any unresolved leaf at 24 total digits
per arm. The only additional deletions use exact endpoint equalities
or the two certified gaps.

| k | Ordered controls | Delete before counting |
|---|---|---|
| 1 | L, U | A at U |
| 2 | L, m, U | A and C at m |
| 3 | L, 4.3436, m, U | A at L |
| 4 | nine controls below | C at $m_4$ |
| 5 | same nine | C at $m_4$ and D at $m_5$ |

For the first three rows the remaining support sets are pairwise
disjoint within each row. The final two rows use the following
supersets of possible labels, identical except at $m_5$.

| Target | Remaining labels |
|---|---|
| 4.343462880642209 | X (all four choices) |
| 4.34367 | A, 12/21, 13/31 |
| 4.343690085488828 | A, 11/23 |
| $m_5$ | B, 11/23, 12/32, and D only for k = 4 |
| 4.343711866969697 | B, D, 12/32 |
| 4.34378 | C, 11/23, D, 22/13 |
| 4.343818 | B, C, 22/13, E |
| $m_4$ | B, 11/23, 22/12, E |
| 4.34389 | C, 11/31, 11/32, 11/33, 21/13, 23/11 |

Reading a piece assignment at the targets and collapsing consecutive
duplicates cannot increase its number of pieces. At a boundary either
adjacent label works. For each possible last label, minimize the previous
run count plus one if the label changes, starting with a cost of one.
The two minima are 5 and 6. To count menus, start empty and add a label
from each row only when none is present, dropping sets larger than four.
Every feasible menu contains some surviving choice by induction.
Only the four displayed menus survive. Within each, enumerating all
choices and collapsing runs gives just X A B C B C of length at most six.

## Necessary subintervals for the four minimal schedules

At error at most $10^{-16}$, including zero, a six-piece solution
with four labels must assign **at least** these stretches to the
indicated runs. Together they have length 0.000318935679202437,
about 74.26% of the window. These are lower bounds on required
responsibility, without any assumption that the pieces close at zero.

| Run | From | Through |
|---|---:|---:|
| X | L | 4.3434708060977385 |
| A | 4.34350056 | 4.3437003 |
| first B | 4.34370705 | 4.34374069 |
| first C | 4.343771444789 | 4.343794414980018 |
| second B | 4.343829021508432 | 4.343829049355212 |
| second C | 4.34383776 | U |

For X in the original order, replace the left end of A by
4.343485428562, 4.34347668, 4.34350056, 4.34347313 respectively.
The same hull test at **closed** radius $10^{-16}$ leaves only the
indicated label from that menu at each of these twelve endpoints.
Thus all six runs are already required by those points, and neither
endpoint of any pair can belong to a different run. Take the latest
of the four A starts for the common table. This test uses no equality
deletions. With more than six runs the intervening targets need not
use the same label.

## Attaining the bounds

[projection.py](projection.py) replays the [finite induction and integer
projection](../2026-12-15-bridge/README.md#verification-of-every-target)
of #90. It audits the graph, checks all 56 levels above level zero, and
checks each interval of targets by inward bands with outward requested
endpoints. [This run](projection.json) checked 10,453,856 rows with zero
failures. The first group below used 331,396 advances including all four
choices of X. The additional group used 767. All intervals are closed.

| Label | From | Through | Distance at most |
|---|---:|---:|---:|
| each X | L | 4.34347225 | 10⁻¹⁶ |
| A | 4.3434721 | 4.34370564 | 10⁻¹⁶ |
| B | 4.3437049 | 4.343762 | 10⁻¹⁶ |
| C | 4.343757 | 4.343815 | 10⁻¹⁶ |
| B | 4.34381 | 4.343834 | 10⁻¹⁶ |
| C | 4.343833 | U | 10⁻¹⁶ |
| A | 4.34370564 | 4.3437067 | 10⁻¹³ |
| D | 4.34370665 | 4.343711264099 | 10⁻¹³ |
| D | 4.343711265 | 4.343787 | 10⁻¹³ |
| E | 4.343786 | 4.3438335 | 10⁻¹³ |

The first group uses the five bans $F$ of #90. Every G ban contains
an F ban. For the additional A section, append one of `312112, 312113,
3122, 3123` to `1221111` and keep `1113211` on the right. These prefixes
violate F on the left. For each additional root, check G legality,
then start the two automata at the longest respective suffixes that
are proper prefixes of bans. At every reachable state pair every
F-allowed digit is G-allowed and leads to another checked pair.
Induction permits the entire F continuation used in the projection.
The matrix, parity and final digits are those of the full physical
prefix. The projector still checks the concrete shape and ratio bins.

To fill the omitted C and D sections, use the two gap endpoints on
each gap itself. On either side, partition into cells of width at most
half the downward-rounded $e_k$, denoted by $h$. For each cell $[u,v]$
find a legal descendant whose **entire** sum hull lies inside
$[v-h,u+h]$. Every continuation in it witnesses the whole cell.
The side checks overlap the endpoint enclosures and use 2,583 cells
for C and 2,201 for D. Thus C covers [4.343815, 4.343833] at $e_4$
and D covers [4.343711264099, 4.343711265] at $e_5$. The six-piece
assignment uses the first group alone. For four pieces fill C and
omit the return to B. For five extend A and use D and E before the
final C. The driver checks the joins. Choose cuts anywhere in the
successive overlaps.

For three pieces omit X and use $a$ from L to 4.3434721. For two,
extend A with $b$ from 4.34370564 to $m$ and start C at $m$ with $c$.
Indeed $b-4.34370564<e_3$, and the C witness at 4.343757 is at most
$4.343757+10^{-16}-c<2e_2$ away from $c$, so their neighborhoods meet.
For one piece use $b$ all the way to U. All bounds use the stated
extrema, with equality allowed at the controls.

### Spectral witnesses

The [two guard implementations](../2026-12-04-finite-guard/README.md)
check the original G root at radius 30 and ceiling L, with 4,096 joins.
All witnesses outside the first projection group exceed L, including
the exact gap endpoints. For the first group, even a witness just below
L is F-legal and exceeds 4.34. The F root passes radius 8 and all 256
joins at that ceiling, and the individual pairs pass radius 19.
A digit below 3 contributes at most 3.6. At a competing 3 use the
near check when its window sees the mark and the ordinary check
otherwise. Hence the mark realizes the supremum. For the limsup,
concatenate growing centered blocks with checked context pads and
growing runs of twos. Both ban lists are reversal invariant. Away
from marks all limiting windows are ordinary, and at bounded offsets
cylinder contraction gives shifts of the original realization. The
center heights converge to its marked height, giving membership in both
spectra. No infinite successor closure for the target interval is used.

## Replay and scope

Base `47a99548931e97a56a1080ac0fe3f8acc6139a6f`, upstream unchanged at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. The eight menus from
[#91](https://github.com/K-Yamada-2002/Berstein/tree/43365fdafd271939eb01b3b0452551d64d893085/research/2026-12-15-ridge-menu)
motivated the controls. No file or mask from that draft is required.

Use Python 3.10+, Node.js and a little-endian C++17 toolchain supporting
128-bit integers. From the repository root run

```sh
mkdir -p work
d=research/2026-12-16-menu-thresholds
python3 -B "$d/thresholds.py" | diff -u "$d/thresholds.json" -
python3 -B "$d/exact.py" | diff -u "$d/exact.json" -
python3 -B "$d/projection.py" > work/projection-replay.json
```

The recorded projection used `--table work/widestep/finite` with SHA-256
`67ce6edcf94887df6fb9b47d099984186d8fbf7053388d29375354d440a424f7`.
Omit the option to regenerate in a temporary directory. The original
level search may vary by compiler. Require successful checking of the
actual levels and every projection. The recorded counts describe this run.

A pilot requesting $10^{-18}$ on the first group hit the band cap on
some sections and stalled on others, including A near 4.343472165.
This gives no exclusion. A more general prefix search allowing a late
transfer to F was reduced to the four fixed extensions above.
Can the common A stretch [4.34350056, 4.3437003] be closed under
exact successors before extending either end to meet its neighbors? Even a single such closure would remove a shared obligation
from all four six-piece candidates. The registry and interval figure
are unchanged.
