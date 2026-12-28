# Four largest gaps of the classical spectra above 4.1

For each of $M$ and $L$ there are exactly **four** gaps of width at
least $10^{-5}$ in $[4.52,4.528]$. They are the same open intervals for
both spectra. In particular the conjecture about the largest gap on
[p. 4 of Erazo–Matheus–Moreira](https://arxiv.org/pdf/2611.27731#page=4)
holds, with uniqueness. [A short proof of the comparison alone](short.md)
uses 31 periodic words of length at most 13.

| Rank by width | Left endpoint | Right endpoint | Width |
|---:|---:|---:|---:|
| 1 | 4.5210390057737648 | 4.5212652356170763 | 0.0002262298433115 |
| 2 | 4.5213382764066977 | 4.5213741093759239 | 0.0000358329692261 |
| 3 | 4.5217154404845067 | 4.5217316675757949 | 0.0000162270912881 |
| 4 | 4.5212947429831802 | 4.5213105133206180 | 0.0000157703374377 |

The decimals are truncated. Ranks 1 and 3 correspond to Berstein's
$(\nu_{**},\mu_{**})$ and $(\nu_*,\mu_*)$ as given on
[pp. 3–4](https://arxiv.org/pdf/2611.27731#page=3).
The exact proof here derives all eight endpoints anew. Every other
gap has width at most $0.00000999$.

**Corollary.** The classification and remaining width bound extend to
$[4.1,\infty)$. On the left, use the separate
[previous verified width theorem](../2026-12-14-projection-restarts/README.md) (or the [sharper mesh bound](../2026-12-28-mesh/README.md)) and
[the membership of 4.52](../2026-11-23-right-of-452/README.md).
On the right, Freiman's Hall ray starts below 4.528, as recalled on
[p. 2 of Erazo–Matheus–Moreira](https://arxiv.org/pdf/2611.27731#page=2).
The same four gaps occur on $[4.521,\nu_F]$.
This leaves the inclusion $[4.1,4.52]\subset L$ open.

## Endpoints

A row `a / u` denotes $[0;a,\overline{u}]$ with the head read outward
from the mark. The symbol `–` means an empty head. Add the two arms to 3.

| Rank | Side | First arm | Second arm |
|---:|:---:|---|---|
| 1 | left | `– / 12121313` | `– / 13121213` |
| 1 | right | `1213444311 / 313121313111` | `13123131 / 213131113131` |
| 2 | left | `1213443113 / 131213131113` | `1312311313 / 121313111313` |
| 2 | right | `1213313121 / 313111313121` | `1312313121 / 313111313121` |
| 3 | left | `12133313 / 121313111313` | `13123313 / 121313111313` |
| 3 | right | `12132131312133313 / 121313111313` | `13123131 / 213131113131` |
| 4 | left | `1213443113 / 131213131113` | `1312312313 / 121313111313` |
| 4 | right | `1213444311 / 313121313111` | `1312311131 / 312131311131` |

For example, the first gap is

$$
\left(\frac{\sqrt{103037}}{71},
\frac{4022948549368042+38461491992\sqrt{49321}}{891673015189305}\right).
$$

All remaining endpoints belong to $\mathbb Q(\sqrt{49321})$.
[The exact record](order.json) gives triples $[p,q,r]$ for
$p+q\sqrt r$, obtained by taking the positive periodic fixed point
and applying each head by a fractional linear transformation.
The first left endpoint comes from the pure period `31312121` marked
at the first digit. Its upper-right matrix entry 71 is minimal over
rotations, so this is its Markov and Lagrange value by the
[periodic height formula](short.md).

### Realization at the other seven endpoints

Take the doubly infinite sequence specified by the row. To check the
noncentral heights use the radius-14 upper estimate of the short proof.
With heads of lengths $h_1,h_2$ and periods of lengths $d_1,d_2$,
check all nonzero positions from $-h_1-14-d_1$ to $h_2+14+d_2$.
Any farther window repeats a window already tested.
On either arm also check every window crossing from a whole number
of copies of its period to a string of 2's. Reflection deals with
the left junction. The all-2 windows have height below 4.

All resulting upper bounds are strictly below the corresponding
lower test limit in the next table. This proves attainment in $M$.
For $L$, concatenate finite blocks with the given heads and
increasing numbers of **whole** periods on both sides, separated by
increasing runs of 2's. Extend arbitrarily to the left. Eventually
every window away from a mark occurs in one of the tests and the
marked values converge to the target, giving precisely that limsup.

## Excluding the interiors

Use the compactness reduction and the radius expansion of the
[short proof](short.md) on each of these slightly larger closed windows.

| Rank | Lower test limit | Upper test limit | Counts by radius after reflection |
|---:|---:|---:|---|
| 1 | 4.5210389 | 4.5212653 | 2, 1, 1, 3, 3, 2, 3, 4 |
| 2 | 4.52133826 | 4.52137412 | 2, 2, 1, 2, 3, 3, 3, 2, 4, 3 |
| 3 | 4.52171540 | 4.5217317 | 2, 2, 1, 1, 4, 6, 6, 2 |
| 4 | 4.5212947429 | 4.5213105134 | 2, 1, 1, 2, 2, 1, 4, 4, 4, 7 |

All final marks are 3. [ends.py](ends.py) and [order.py](order.py)
derive bounds for each surviving pair of prefixes as follows.

1. Check a list of 15 factors for the given upper limit. For each
   factor a lower height at some position already exceeds the limit,
   using free tails in $[1/5,5/6]$. This also holds in reverse.
2. For a prefix on either arm form the largest possible continued
   fraction avoiding these factors, or the smallest one. This relaxes
   the constraints across the mark. Keep the longest suffix that is a
   proper prefix of a listed factor. Deleting vertices with no outgoing
   edges until stable retains every infinite path. Only rank 3 needs
   deletions, four in total. The first gap also admits a direct greedy
   continuation with no dead end on any queried path.
3. After an even number of letters, a smaller next digit gives a larger
   value. After an odd number the order reverses. Greedy choice with
   this parity rule is exact by the first differing digit. Repetition
   of a state and parity gives an eventually periodic word.
   For each row the sum of the upper bounds plus 3 is at most the left
   endpoint, or the sum of the lower bounds plus 3 is at least the right
   endpoint. The direction can be chosen heuristically as either
   inequality suffices. Equalities are checked by literal periodic
   identity, strict comparisons by rational enclosures with 90 digits
   of each word.

This excludes every point of the four open intervals from $M$ and
hence from $L$. The endpoint checks prove maximality for both.

## Ordering and completeness

The [847 witnesses](chain.txt) are periodic words of length at most 19.
Use the same matrix test as in the short proof. Enclose each value
between two consecutive multiples of $10^{-8}$. Insert endpoints of
the four gaps using the 90-digit arm enclosures. On cutting at the
four gaps in **spatial** order 1, 4, 2, 3, the following bounds include
the distances to both ends of each remaining segment.

| Segment | Interior witnesses | Spacing at most in units of $10^{-10}$ |
|---|---:|---:|
| 4.52 to gap 1 | 112 | 99900 |
| Gap 1 to gap 4 | 3 | 96400 |
| Gap 4 to gap 2 | 2 | 99400 |
| Gap 2 to gap 3 | 44 | 99000 |
| Gap 3 to 4.528 | 686 | 99900 |

Every distance bound is below $10^{-5}$ and the four widths are
strictly decreasing in the asserted ranking. Periodic witnesses impose
upper bounds even if an endpoint of the range is only a cut.

## Independent calculation and replay

[direct.mjs](direct.mjs) uses no forbidden lists, orbit matrices, or
greedy optimization. It takes $[0,1]$ as the free tail and rounds each
reciprocal outwards in units of $10^{-70}$. For each gap it checks all
oriented central windows to radius 17 with both candidate endpoints
enclosed from 170 digits. There are respectively 24, 24, 6 and 44
survivors. All agree to radius 12 with one of the two endpoint rows or
its reversal. To exceed the left candidate at least one arm must
increase, and to fall below the right candidate at least one arm must
decrease. For every possible first differing letter in that direction
after $n\ge12$ digits, take up to 16 previous digits, the altered digit
and at most two arbitrary further digits. On every such continuation
some height lower bound exceeds the right endpoint. It suffices to
check $n<h+16+d$ for head length $h$ and period length $d$ since then
all later 16-letter contexts and parities recur ($d$ is even).

The independent check also tests radius-19 windows of witnesses and
junctions, all periodic phases by 170-digit tails, all radical formulas
by signed square comparisons, and both spacing certificates.
The input words are shared. No floating-point approximations are used
for any of these inferences.

```sh
a=research/2026-12-28-largest
python3 -BS "$a/largest.py"
python3 -BS "$a/ends.py"
python3 -BS "$a/order.py"
node "$a/direct.mjs"
```

The first command suffices for the comparison in [the short proof](short.md).
The third recomputes all four gaps including the first and checks the
saved record. The fourth independently checks both results.
See [provenance and search parameters](experiments.md).

[Independent third replay and proof audit](../2026-12-28-codex-audit/pr152-largest-proof-audit.md).
