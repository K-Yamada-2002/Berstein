# Inputs, strict cuts and verification

Base `e5b865a7d7460e6ad0ab802131e46a21d47df002` with the fixed
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. No changes
to the pinned proof, registry or interval figure. The claim is
analytic. The scripts check only the specified finite inequalities.

## Relation to earlier work

* Use the [ternary insertion checks](../../theory/verified/2026-12-27-pressure-support/proof.md)
  and [four-digit cuts and component argument](../2026-12-28-components/interpolation.md).
  The use of two cuts in a common stopping block and the drop in
  height far from the center are adapted from
  [the proposal in #133, Sections 1–3](https://github.com/K-Yamada-2002/Berstein/blob/e0c2633d757ca630529bfbbdbd02fd6ddf4aea9f/research/2026-12-25-revisable/positive/README.md).
  We allow peak ties before choosing subcylinders, and work with
  exact slices and the measure of missing heights. No periodic
  differentiation or Stieltjes measure identity from that proposal
  is assumed. No submitted programs were needed.
* The [density proof](../../theory/verified/2026-12-27-density-one/README.md)
  uses a fixed binary measure at selected rational centers. We use
  the same renewal argument for fixed systems obtained from the
  principal components, including normalized restrictions.
  [renewal.md](renewal.md) specifies the external theorem and
  the mixed derivative bound. The stopping tests are in $L^1$,
  with an additional bound in some $L^{1+\alpha}$. The
  [obstruction to a continuity shortcut](../../theory/verified/2026-12-27-density-criterion/README.md)
  remains applicable.
* The arm dimension and full shift estimates in [marked.md](marked.md)
  use Moreira's continuity theorem with its stated notation, and
  the [principal component proof](../2026-12-28-components/support.md).
  The near-diagonal count for a collision of a fixed pair of
  cylinders uses no independence assumption on actual solutions.

## Exact comparisons

[guards.py](guards.py) repeats the comparisons with the same
padding length of 60 in both ranges. It uses the invariant
intervals $[263/1000,792/1000]$ and $[1/5,5/6]$, respectively.
Until a mixed transition to 4 can occur we use the first interval
with alphabet 1 to 3. For the second alphabet the ceiling
$4.52173$ forbids $14,41,24,42,343,31313$. Use the lower
endpoints of the outward intervals at 4, or at the middle
3 in the last word. At a 4 adjacent to 3 the other arm must
begin with one of $3,43,44$. This gives the stated threshold
$310/69$.

In the following table the entries in the middle give bridge
words **before** the pad. At a split one may use either word,
as soon as the bridge cylinder separates any pair of continuations
in the two children. A slash in the last column separates the
forced sets for the respective children when no test succeeds.

|Alphabet|Split|Bridge words|Forced without a cut|
|---|---|---|---|
|both|1 and 2|1133 or 23111|113 / 231|
|ternary|2 and 3|2133 or 331|213 / 331|
|four|2 and 3|21312 or 331|2131 / 33 or 34|
|four|3 and 4|31312|31312 / 4|

For example, test every prefix of length 4 beginning with 2 in
the four-digit third row except 2131 and prefixes with a known ban.
Its entire interval lies above the 21312 bridge, which in turn
lies above every 3 child. Use the reversed inequalities when the
bridge is taken in the other child. The nonadjacent 1 and 3,
or 1 and 4, use just the pad. For 2 and 4 use 3 followed by
the pad. A branch to 4 implies that the last preceding digit
is 3 or 4, used in the safety checks of 3 and 31312. At internal
3 sites use the upper endpoints from the known digits and allow
arbitrary tails in the invariant interval. At all 1 and 2 sites
the height is below 4. Longer pads preserve containment of
every tested interval. The [output](guards.json) gives
$\tau=10^{-4}$ and slack at least $.009$ below the respective
insertion ceilings as valid common choices.

At a no-cut split advance by the forced words in each child.
For the four-letter 2/3 case if both 33 and 34 occur then, unless
a cut is reached just after the 3, the 3 branch there forces
31312 and the 4 branch must continue by 4. Thus the original
list is $2131,331312,344$. If a cut is reached at that 3,
paths through it are already removed for the no-cut count unless
the stop occurs by that node. In this last case use one representative
forced interval for the stopped 3, for example 33 or 34 as available.
It counts one prefix. In general whenever the stop occurs inside
a forced continuation, charge one full extension of that bounded
length, hence of scale at least the stopping scale times a fixed
constant. Distinct stops have disjoint extensions. Discarding paths
that would meet a cut before completion can only lower the count.
Unary nodes have just one smaller-scale successor.

The multipliers on the continuant start with denominator ratio
at least $1/4$ or $1/5$, since the old stop is nonempty. Bound
the sum of their powers $-8/25$ by integer roots rounded up in
units of $10^{-12}$. Across the two ternary lists and five
four-letter lists the maximum is $.999972959382<1$. Thus at the
compressed frontier the sum of relative $\ell^{.16}$ is at most 1,
giving the stated $O(B^{.16})$ count. For unrestricted stops use
the 80-letter bound from [four.py](../2026-12-28-components/four.py)
at exponent $.72$ on the four digits avoiding just $14,41,24,42$.
It is uniform in the preceding digit and denominator ratio. Sum
over all lengths by grouping in 80s with a bounded remainder.
Each stop contributes at least $(25 B)^{-.72}$ relative to
the initial stop.

## Local replay

Python 3.12.2, assertions enabled. These comparisons passed.
The preliminary calculation for the binary dimension tested
$\sum Q_w^{-2s}$ at $s=.57$ and $.5625$, lengths 1 through 11
in floating point, before the integer calculation at length 8.

```sh
set -eo pipefail
s=research/2026-12-28-slices
m=research/2026-12-28-components
p=theory/verified
a="$p/2026-12-27-pressure-support"
python3 -BS "$s/guards.py" | diff -u "$s/guards.json" -
python3 -BS "$m/four.py" | diff -u "$m/four.json" -
python3 -BS "$a/check_independent.py" | diff -u "$a/independent.json" -
python3 -BS "$p/check-binary-pressure.py" | diff -u "$p/binary-pressure.json" -
python3 scripts/check_upstream.py
python3 -m unittest discover -s tests -v
python3 scripts/render_intervals.py --check
```

The next issue for the conjecture is control at exceptional
locations or an argument excluding individual gaps. The power
bound is consistent with even finitely many small gaps.
