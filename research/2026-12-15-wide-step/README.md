# Toward a larger step below 4.343891464532065090

2026-12-15, based on [#87](../2026-12-15-sharp-frontier/README.md) at
`78a46a8a0e9f74c5421deb8c708e2a8c14d78ede`. Two separate results follow.

* A redesigned 17-word language has a sharp ordinary maximum near
  **4.343461952988399152**. The new entry passes the noncentral tests.
  One specific failed dependency can be bypassed. **Exact closure is UNKNOWN**.
* For **every** real target in the following windows, a point of
  $S=L_3\cap M_3$ lies within the stated distance. These bounds are
  computer-assisted, independent of the 17-word candidate.

| Closed window | Distance at most | Width of a disjoint open subinterval at most |
|---|---:|---:|
| [4.2817441929, 4.32602] | 2 × 10⁻¹³ | 4 × 10⁻¹³ |
| [4.32601931, 4.343895] | 4 × 10⁻¹⁵ | 8 × 10⁻¹⁵ |

Use the midpoint for the width bound. By overlap with #87 the respective
width bounds apply from each left endpoint through 4.52 for either
classical spectrum and their intersection, using the previously recorded
upstream inclusion for the final stretch. The numerical ceilings are
1/25 and 1/1250 of the [earlier uniform ceiling](../2026-12-14-projection-restarts/README.md)
of 10⁻¹¹. Neither existence nor absence of a gap follows. There is no new
interval entry or Lean verification.

## A lower ordinary maximum with a wider finite language

[Exact checks](ridge.py) and [receipt](ridge.json). Replace six of the
17 common bans in #87 and omit the two additional bans of #86. The
resulting reversal-invariant set allows about 0.266% more finite
64-digit words than #86. The count uses all legal finite words, without
an infinite extension condition. The two languages need not be nested.

The maximum at an ordinary position is
$$
 C=(30975009-72260\sqrt{10})/7078801.
$$
Its outward arms around the 3 are
$11121311\overline{2313}$ and $1223\overline{2313}$.
The periodic tail has value $(-5+2\sqrt{10})/3$. The checker verifies
the join, prepends the stems and brackets $C$ strictly between
4.343461952988399152 and 4.343461952988399153 by squaring.

As in [the periodic argument](../2026-12-15-sharp-frontier/README.md#interval-proof),
discard radius-10 windows whose upper bound with free tails in
$[1/4,4/5]$ is below the lower decimal. Only four survive. Their
first nine digits on each side are `111213112 / 122323132` up to exchange.
Nine digits remember every crossing ban. The displayed continuations
take the smallest legal digit after even length and the largest after
odd length, verified through full memory and one even period.
The first differing digit therefore proves the upper bound.

At the mark use outward prefixes **12211 / 11132**. No competing window
at offsets 1 through 10 on either side survives, enforcing bans only
within each arm. Farther away, the inward arm must differ from either
maximizer before the mark because neither reversed prefix occurs in
either maximizing arm. Thus the same bound applies. Digits 1 and 2
have height at most 3.6. The separate radius-18 run at 4.343462 is
used for its 4,096 legal padding joins only.

For the equal knots $j/64$ of the fixed-table method, the literal root
has geometry 7290 and ratio bin −34. Atoms 14 through 32 span
$[C,4.343895]$. To check each physical pair, extend both extrema
greedily by 12 digits and check completion by twos. Enclose the
extrema by free-tail cylinders. With bottom rows $(c_i,d_i)$ and
minimizing tails $t_i$, enclose the derivative ratio
$((c_1t_1+d_1)/(c_2t_2+d_2))^2$ between successive powers of 509/500.
The checker also verifies membership of both shapes in the refined
boxes. This locates the target inside the convex hulls only.

### Bypassing the first failed dependency

The [sweep-8 traversal](experiments.md) starting at root atom 18
requires a whole interval of ratios and target positions at each step.
It first appends `11` on the left. After reflection it asks for bins
−76 and −75. From the latter it appends `2` on the original right and
eventually fails on geometry 291, bin −5, first ratio slice, atom 4.
Tracking the literal prefixes proves two independent reasons this
particular request is unnecessary for root atom 18.

1. After the first move the actual ratio is in bin 74 before reflection,
   hence −75 after reflection. After the second it is in bin **−4**
   in original order, outside −5.
2. The entire root atom ends below 4.34357. The entire cylinder
   `1221111 / 111322` starts above 4.34367. Instead append `11` on each
   side. On `1221111 / 1113211`, geometry 308 and bin −36, knot 18
   is below the old knot 18 and knot 26 is above the old knot 19.
   Thus **atoms 18 through 25** here suffice for this physical target.
   This comparison does not rely on the exploratory bitmap.

A zero-error closed family covering all required root atoms would give
the proposed inclusion by shrinking cylinders and the same padding
argument as #87. No such family has been verified. The next test is
to propagate the concrete target intersections and prefix matrices
until reaching reusable closed rows, avoiding a reset to full atoms
and ratio bins at each early step.

## Proof of the finite distance bounds

[Driver](verify.py) · [recorded checks](verification.json).
Use the [moving-band induction, sections 1–3](../2026-12-13-moving-bands/README.md)
and the [absolute projector](../2026-12-13-shared-shapes/cover.cpp).
The two languages have respectively 24 and 34 side states.

| Bans on each arm | Entry | Range | Noncentral ceiling |
|---|---|---|---:|
| 1312, 1313, 2131, 3131 | 112/12 | 4.2817441929 to 4.29 | 4.281744192895 |
| same | 11/12 | 4.29 to 4.32602 | 4.289 |
| 1313, 3131, 21312, 111312, 213111 | six pairs below | 4.32601931 to 4.343895 | 4.3260193 |

The six pairs are `112/133`, `113/1322`, `113/1323`, `113/133`,
`11111/1211` and `11111/122`. All listed arms are legal.

**Induction.** The unfolded input audit checks the state transitions,
extremal tails, shape bounds, derivative enclosures and constant tags.
With parity $p_i$, write $w_i=2+p_i$ and let $D_i$ be the absolute
derivative of the placement at its minimizing tail. Each side takes
fraction $(16j+(2p_i-1)\min(j,64-j))/1024$ of its own width at knot
$j$. Level $h$ certifies distance at most
$\sqrt{2^{-h}w_iw_jD_iD_j}$ on the entire band. Six rounds of
one-sided gap bounds and the compact-sum gap inequality give the
starting levels. If upper derivative factors $x,y$ satisfy
$2^bxyw_{i'}w_{j'}\le w_iw_j$ with $b\ge1$, the successor need only
certify level $\max(0,h-b)$. The unchanged integer checker tests
nesting, all required child bins and overlapping chains at maximal
recorded levels above the starting estimates. The same chains weaken
to lower levels, so positive dependencies decrease strictly. Across
levels 1–49 and 1–56 it checked 5,225,263 and 10,453,856 such rows
respectively, with zero failures. The induction ends at finite error.

**Projection.** Put $U=2^{48}$ and take $B=5\cdot10^{12}$ or
$25\cdot10^{13}$. For each actual prefix pair the projector checks
shape membership and intersects every required ratio bin. It rounds
band endpoints inward and the requested window outward on the dyadic
grid after subtracting 3. With $d_i^-$ a positive integer lower bound
on the anchor denominator, it requires
$$
 B\lceil U\sqrt{2^{-h}w_iw_j}\rceil\le U d_i^-d_j^-.
$$
The resulting distance is at most $1/B$. Only input limits changed in
the projector. In signed 128-bit arithmetic the left side is below
$2^{98}$, since $B<U$ and the rounded factor is below $4U$.
Prefix coefficients are below $2^{24}$, giving scaled projection
numerators below $2^{121}$. Ratio comparisons multiply squared
denominators below $2^{72}$ by grid cuts below $2^{53}$.
The knot sums fit in signed 64 bits. The four lower shards use
845,799 advances and the upper one uses 334,387. Each advance covers
an interval of targets.

**Membership.** Both [guard implementations](../2026-12-04-finite-guard/README.md)
check ordinary windows and every nonzero offset through radius 19,
including windows crossing the mark. Beyond that radius the windows
are ordinary. Each ceiling is below the window start minus $1/B$,
so the approximating marked height dominates every competitor.
This gives a Markov value. Concatenate increasingly long centered
blocks using the checked pads for their live suffixes and growing
runs of twos. The 100 or 256 joins are legal, bans are reversal
invariant and no ban lies in a long run of twos. Limits away from
marks are ordinary. At bounded offsets they are shifts of the same
realization by cylinder contraction. The limsup is exactly the marked
height, giving a Lagrange value too.

## Replay

Little-endian host, Python 3.10+, Node.js, C++17 with 128-bit integers.
Run from the repository root with assertions enabled.

```sh
d=research/2026-12-15-wide-step
python3 -B "$d/ridge.py" | diff -u "$d/ridge.json" -
python3 -B "$d/verify.py" | diff -u "$d/verification.json" -
```

Both completed locally. The full regeneration agreed with the separate
replay of the saved finite levels. Floating discovery order can change
table hashes on other systems. The fixed checker verifies the actual
levels used for projection. See [parameters and search limits](experiments.md).
