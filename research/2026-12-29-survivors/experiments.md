# Finite checks, probes and analytical inputs

29 December 2026 UTC. Base `ba3fb34554aa7e8fdf187016a886c316b747da18`.
Pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local single-process checks. CPU times are user + system seconds
and the bound, with Python 3.12.2 and assertions enabled.
No new interval is entered in the registry.

## Reproduction

```sh
cd research/2026-12-29-survivors
set -o pipefail
(ulimit -t 8;time python3 -BS crossing.py | cmp - crossing.json)
(ulimit -t 18;time python3 -BS sample.py | cmp - sample.json)
(ulimit -t 6;time python3 -BS direct.py)
```

All three commands passed (2.29+.03/8, 6.63+.04/18,
1.64+.01/6). The output SHA-256 values are

* `crossing.json` — `9330b9470a98bc4d1d86eda1a5c10a214d8d858acbb217850f07b2b0667a5337`
* `sample.json` — `f9adfa9cea4b71f67f70b1726cf3bbe376a1d8bcb46c244a32943a0328d6ea3e`

The [calculation of the two compatible histories](crossing.py)
is the only new finite graph input to the proofs. The analytical
limit uses the previously derived [parity count](../2026-12-28-tangent/renewal.md#2-the-residue-with-parity-prescribed)
and [its extension](../2026-12-28-rational-variation/tangent.md).
The large-frequency input there is [Naud, Definition 2.1
and Theorem 2.3, p. 121](https://www.numdam.org/article/ASENS_2005_4_38_1_116_0.pdf#page=6).
The left strip at high frequencies is extended across the
pressure zero for the resolvent by
[the strip argument](../../theory/verified/short-window-410.md#2-high-frequency-transfer-and-a-uniform-short-logarithmic-counting-window).
We use no numerical estimate of the spectral rate. The other
finite computations below test the behavior at stated orders.
They do not check the limiting theorem.

## How the cut was found

Using the [two marked graphs](../2026-12-29-tangencies/contact.py),
tabulate the integer residuals with zero upper right entry.
There are 16 and 96 such vertices. All have matrix
$(10,0,c,10)$ with $c$ one of $1,-1,3,-3$, in row order
(2.12+.03/6). The shared periods `12221` and `21122` alone
did not give this through ten copies, starting at the two
entries in [the contact table](../2026-12-29-tangencies/period.md).
From each of these vertices search eight edges forward for
next digit 3 on both arms, then eighteen edges backward and
maximize the shorter final run on 1 and 2 across the two
outputs. There were 328 and 3,326 candidate vertex and history
triples, maximum shorter run 9 on both (2.84+.06/9).
Use the two vertices 124 and 556 and trace their incoming
and outgoing paths (2.28+.03/7). First full witness check
2.20+.03/8. Final check above.

## Directed intervals for the finite samples

Use $t=q+v/N^4$ with $v=0,\pm1/50$, and the
[two Farey trees](../2026-12-29-phase/tree.md). Only central
integer 3 is possible by the denominator-one tests.
In [sample.py](sample.py) the unit is $1/M$, with $M$
the denominator of $t$ times $10^{42}$. Each removed
radius is rounded down by at most two grid units using
integer square roots, the center outwards for the remaining
piece by at most one more. A lower bound on a surviving
coordinate is therefore rounded down by at most 3, and an
upper bound up by at most 3. Taking maxima or minima preserves
these errors, as does reflecting around the prescribed exact
sum. Split the side with smaller next mediant denominator
and stop when both exceed $N$. No rational off the branch
can cut into a final interval: a separating ancestor of
smaller denominator is already at distance at least $1/n^2$
from a rational of denominator $n$ in the discarded child.
Different final boxes have disjoint interiors on the sum line.
Consequently `upper` on the grid and `upper` minus six units
per contributing box bound the true length on the two sides.
The stored `lower` takes also the nonnegative bound into account.

At $v=0$ retain all boxes whose sum can meet the enlarged
window of radius $1/N^2$. The label of each bound is its
rational center, checked at every update within the range.
For final intervals $[a,b],[c,d]$ the length on the sum
$w$ is
$$
  (w-a-c)_+ -(w-b-c)_+ -(w-a-d)_+ +(w-b-d)_+ .
$$
The comparisons to $w=q-3$ and the two individual interval
widths have more than six grid units of margin. Thus `slope`
is the exact integer derivative when only the sum moves,
**before** multiplying by $N^{-2\delta}$ to obtain $b_N$.
For the second and third terms also check whether the two
labeled rationals of equal denominator sum to $q-3$.
Each such event within the enlarged window contributes one
to `pairs`. Check its distance from the enlarged-window
boundary with six grid units of tolerance. The stored
smallest and largest denominators and two central order
statistics refer to these events, without a normalization.
The tree may exchange the two coordinates internally but
still visits both orders of a box with different arms.

We check the true motion over
$|t-q|\le 1/(50N^4)=h$, not only the frozen derivative.
Indeed $|\alpha'_m|,|\beta'_m|<1/(10m^2)$ throughout the
tested windows by differentiation of the radii.
All decisions about which individual endpoint is active
or whether a child can be dropped are verified with margin
$h/5$ plus six grid units. For comparing a sum of two
endpoints with $t-3$, use $6h/5$ plus six units. A pruning
at the larger window has this margin automatically.
The grid and these checks are for $v=0$. Thus throughout
the smaller window the moving length derivative differs
from `slope` by at most
$$
              \frac{\text{boxes}}{5\,\text{min_den}^2},
$$
since only two endpoints per contributing box enter its
length and the recorded minimum ranges over all four.
For all 26 cases this proves strict monotonicity of the
displayed sign. The two separate runs at $v=\pm1/50$
also verify the order of the three lengths. The [second
calculation](direct.py) sorts direct endpoints over every
reduced fraction through $N=100,300$ on both arms with a
different grid, merges overlaps, and computes the product
test. Length enclosures intersect and the box, slope and
pair counts agree for these samples.

## Results

Each entry in the columns for $q$ gives `slope` and `pairs`.

|$N$|4.1|4.3|
|---:|---:|---:|
|100|4, 4|−4, 0|
|300|8, 4|2, 0|
|1,000|−2, 0|4, 0|
|3,000|−14, 0|4, 12|
|10,000|−12, 8|−16, 10|
|30,000|−20, 16|−22, 8|
|100,000|10, 48|−54, 36|
|300,000|30, 32|−18, 42|
|1,000,000|176, 44|42, 160|
|3,000,000|340, 166|172, 240|
|10,000,000|236, 256|272, 516|
|30,000,000|136, 616|−52, 1,456|
|100,000,000|−326, 652|−84, 2,272|

Initial samples for both centers without the full motion
check took .03+.01/9 for the first four orders,
.76+.01/8 for the next six and 5.46+.03/12 for the last
three. All cases with the motion check took 6.55+.03/20
before adding the assertions for joint success. The direct
calculation took 1.58+.02/6. The final tree replay visited
4,799,658 nodes over all 78 calls. See [the complete
integer record](sample.json).

In particular the derivative at the **last** order is negative
at both centers. The [asymptotic statement](shift.md)
would imply `slope` / `pairs` tending to $1/2$ and eventual
positivity. These sizes are not evidence of such convergence.
The proof uses arbitrarily long paths, suppression of small
neighborhoods of exceptional reverse ratios and the equal
residue in each parity. Its implicit constants and exponents
supply no explicit onset. For example, even a 48-letter
hull test from [the 4.1 chart](../../theory/verified/sharp-pressure-410.md)
cannot be justified by a direct forward look of 48 tested
digits at these orders uniformly: 48 ones already have
continuant 7,778,742,049. No statement about the sign at
other finite orders follows from this table.

Open questions include effective bounds for the onset and
extension of the growth argument to all denominators at one
fixed height. No claim of such extension is made here.
