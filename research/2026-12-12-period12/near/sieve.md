# A finite obstruction that allows arbitrary subdivision of the parent ratio

**Scope.** Fix the V1 graphs below, the 64 equal target atoms and
the original common child masks. Require the derivative enclosure and
child interval rule of [the adaptive checker](../../2026-12-12-adaptive-bins/verify.cpp),
including its exception for matching constant tags. Allow the parent
ratio interval to be covered by arbitrarily many pieces of arbitrary
widths, each with its own chain. The same original masks must serve at
the next level. Under these rules, **neither graph admits any nonempty
closed table**.

| Bans | Side states | Menu pairs | Initial stored atoms | After 24 sweeps | After 25 |
|---|---:|---:|---:|---:|---:|
| `131,32313,31323` | 26 | 14,783 | 6,705,920 | 6 | 0 |
| `131` | 18 | 10,247 | 3,214,080 | 32 | 0 |

This rules out a particular route to the [one-band test](returns.md#one-band-would-suffice).
It does not rule out that test, its conclusion, or any point of a
spectrum. Changing the basic grid, letting child masks depend on the
subdivision, tightening the required derivative ranges or changing
introducing new target knots goes beyond this exclusion.

Simply merging adjacent target atoms or adjacent ratio bins does not
evade the test. More generally, consider symmetric tables made of
positive-width closed bands with endpoints on the 64-grid and ratio
ranges that are unions of whole original bins. Keep the same graph,
derivative enclosures and common child band rule, including the
unchanged-bin rule at constant tags. Expand each adopted rectangle
into its constituent original cells. Every donor run used for a
rectangle is still present on its required child bins. Its cover
of the whole parent band covers each constituent atom, so the same
induction below protects all constituent cells. This argument also
allows overlapping rectangles. It requires that adopted ranges at
the next step use the original grid or coarser unions.

## Why a finite set of samples suffices for an obstruction

Use $p=509/500$ and ratio bins $[p^k,p^{k+1}]$ for $-155\le k<155$.
The stored half is $k<0$ and the other half is read by swapping arms
and sending $k$ to $-1-k$. At each sweep select a ratio
$\lambda=p^{k+t}$, $0\le t\le1$, and one endpoint of each of the
two shape intervals. Every cover of the closed box has to work
there. The test does not require that the sampled point correspond
to a concrete prefix. Only the uniform inequalities of this method
are under consideration.

Let the left and right absolute derivative factors of a move have
enclosures $[x_-,x_+]$ and $[y_-,y_+]$. If the chain covering that
sample uses the child bins $a$ through $b$, its required enclosure
implies

$$
 p^{a-k-t}\le y_-/x_+,\qquad
 y_+/x_-\le p^{b+1-k-t}.
$$

Hence every such move must include at least the bins from $k+l$
through $k+h$, where $l$ is the largest integer $j$ satisfying
$p^{j-t}\le y_-/x_+$ and $h$ is the smallest integer $j-1$ satisfying
$p^{j-t}\ge y_+/x_-$. With equal nonzero constant tags we instead
require just $l=h=0$, precisely the unchanged-ratio rule. The
[sieve](sieve.cpp) uses the lower enclosure of the left power and
the upper enclosure of the right power. This can increase $l$ or
decrease $h$, which only relaxes the test. It asserts $l\le h$.
Indices beyond possible differences of two bin indices are handled
by the two sentinels $-310,310$. If even the mandatory range escapes
the chart, the move cannot help.

Intersect the masks of the mandatory child bins and take **all**
consecutive runs. For every allowable move project these runs at the
sampled parameters. With $r$ the chosen shape and $a_0$ the anchor,
the coordinate of a tail $x$ is

$$
 (-1)^{\text{parity}}(x-a_0)\frac{1+r a_0}{1+r x}.
$$

Enclose endpoints outward on the $2^{-48}$ grid. Interpolate each
side at the exact knots $i/64$ and add the right side multiplied by
the enclosed $\lambda$. Merge the projected outer intervals. A move
can be skipped when its entire outer hull is already covered.
For the parent take the **inner** interval from the upper bound of
the left endpoint to the lower bound of the right endpoint. The code
checks that each such test interval is nonempty. If the merged union
misses any of it, no chain using the current stock can cover the
parent atom at this sample. Some early exits retain extra rows, which
is harmless for elimination.

Start with every atom and delete in place. If a closed table were
contained in the current stock before a deletion, all its witnesses
at the sampled parameters would still be available. No deletion can
touch that table. This invariant holds when changing the sample at
every sweep, including when the point is a boundary shared by several
pieces. Empty stock is conclusive for the stated rules. A nonempty
stock at the sweep cap is **unknown**.

## Reproduction

Run `python3 -B research/2026-12-12-period12/near/sieve.py` from the
root. [Orchestration](sieve.py) · [Input hashes and all sweeps](https://github.com/K-Yamada-2002/Berstein/blob/4e8c3c8670bff0059f8535a73fd733d95318125e/research/2026-12-12-period12/near/sieve.json).
The reader and coordinate arithmetic derive from the
[earlier finite test](https://github.com/K-Yamada-2002/Berstein/blob/950b9d24c5fa96bb5f2ad7476113f620ab305317/research/2026-12-12-direct-41/necessary.cpp).
The [graph generator](../../2026-11-29-evening-palindrome/src/generate-selective.py)
uses memory 2, depth 4, spine 10 and 12 shape steps, followed by atomic
bands, balanced moves at 3/2 and the unfolded input audit.

The first midpoint-only pilot on the three-ban input still had
4,465,817 stored atoms at sweep 22. The final run cycles $8t$ through
$0,8,4,2,6,1,7,3,5$. With sweep number starting at zero, the low
two bits select upper instead of lower endpoints on the left and
right respectively. The cap is 32. The positive control retained
all 25,277,370 stored rows of [draft #66](../../2026-12-12-adaptive-bins/README.md)
in one pass. This checks consistency with that certificate. Its own
full verification is separate.
