# The order of visits just above a spectral gap

28 December 2026 JST. Independently reviewed, scoped copy of PR #152 source head `1fd2dc46634592ba420322ee9ff78a64724cd981`. The scope is the two support ranges, gap-endpoint order restriction and complexity proof. No separate low-chain, interval-exchange, conjugate-rate, or general join theorem is reviewed here.

Let $(a,b)$ be an open interval disjoint from **either** $L$ or $M$.
Use the following table. The upper endpoint $B_1$ and the
exceptional orbit are from the [verified high-chain threshold](high-threshold.md).

| range of $b$ | $c$ | exceptional periodic orbit |
|---|---|---|
| $4.082<b\le4.1255$ | $4.082$ | none |
| $4.1255<b\le4.127328$ | $4.12519$ | none |
| $4.216371<b\le B_1=4.324137906377829\ldots$ | $4.216371$ | period `31331311` |

Write $h_i(u)=u_i+[0;u_{i-1},\ldots]+[0;u_{i+1},\ldots]$,
$H(u)=\sup_i h_i(u)$ and $X_b=\{u:H(u)\le b\}$.
Let $Y$ consist of words of $X_b$ such that $h_i$ has limsup $b$
towards **at least one** of the two ends. In the last row omit the exceptional orbit.
The full alphabet of positive integers is allowed.

## Results

The [past-dependent cuts](separators.md) also prove equality of
the support of variation of arm dimension with the accumulation set
of the Lagrange spectrum,
$$
          S=L'\quad\text{on}\quad
          (4.082,4.127328)\cup(4.216371,B_1].
$$
This assertion does not require a gap. Under the gap hypothesis
we obtain the following restrictions.

1. At any position with $h_i>\max(a,c)$ take the pair of outward
   fractional tails $(x,y)$. The union of these pairs over **all**
   words of $Y$ and all such visits is decreasing in the weak sense
   $$
                   (x-x')(y-y')\le0.
   $$
   The heights need not be equal. In fact, a strictly larger pair
   in both coordinates is impossible already for $x+y+3\ge a$,
   provided the central digits are both 3.
2. Call a finite factor marked if it contains a window on which
   the central height is forced above $\max(a,c)$ by the digits of
   the window alone. In any family of occurrences in $Y$ the two
   sides of a marked factor are ordered. For odd length the orders
   are opposite, for even length the same. Each even palindrome
   containing a mark forces the **entire bilateral word** to be
   symmetric about its midpoint.
3. If there is a bound on the distance between marks, the word
   complexity is eventually **exactly** $p(n)=dn+e$ with integers
   $d\ge0,e$. This holds for any shift-invariant subfamily with
   such a uniform bound. In particular it holds for each minimal
   subshift of maximum $b$, including the periodic exception.
   A [linear upper bound](complexity.md) also holds for finite
   stretches subject to the bound on distances, without assuming
   that these stretches extend to such a subshift.

These are necessary conditions. They do not establish a gap, force
periodicity, or prove Berstein's conjecture. In particular they do not
assume that every word with supremum $b$ has frequent visits to its
highest windows. [The previous endpoint-fiber theorem](../gap-endpoint-fibers.md)
bounds the dimension of near-exact fibers for $M$ without a condition
on the frequency of visits.


## Cuts, including equality at a boundary

The height cap forces ternary digits. Indeed a digit at least 5
is impossible and with digits up to 4 any 4 has height at least
$4+2/5>B_1$. In the top range $b>4.216371$ the
[verified high-chain threshold](high-threshold.md)
excludes `1313` and `3131` from $Y$. Besides the omitted orbit the
only possibility, at $b=B_1$, is a minimizing finite chain with
lower asymptotic heights on both sides. No such exception is needed
in the two lower rows.

At a cut read outwards. For two continuations differing on the
first digit, follow the [menu](separators.md#menu). Its selection in
the lower rows may depend on the **common last digit** before the cut.
The infinite separator lies weakly between the two actual values.
Equality means equality of the whole outward expansion. Every new
position has height at most $c$ with the incoming fractions specified
in that menu. For the infinite version this follows by convergence
at fixed new sites. The finite versions use at least 16 repeats and
then the prescribed ending with 2 padding.

## Proof of the order

Take two words in $Y$ centered at a 3 with respective outward
values $(x_0,y_0),(x_1,y_1)$ satisfying $x_0<x_1,\ y_0<y_1$ and
$3+x_0+y_0\ge a$. Extend the common block in each direction to
just before the first different digit. Both ends of the block are
finite. Replace the two external tails by the infinite separators.

At each cut the new inward fraction is intermediate between the two
old ones by monotonicity through the common block. In the lower
two rows the menu works at both old fractions, hence on the intervening
interval by monotonicity at each new site. To see this for the upper
1,2 split, let $l,r$ be the exterior values at the two cuts. For the
common block of length $n$ the product of the two differences of $l,r$
has sign $(-1)^{n-1}$ because both central coordinates increase.
Transporting one of the exterior fractions through the entire block
therefore gives a difference of opposite sign to the other exterior
difference. In particular at either split 1,2 the past fraction on
the 1 side is the **smaller** of the two. It cannot have past suffix
`313` by the upper bans. The upper menu is consequently safe throughout
the intervening interval as well.

At the center the two individual summands are between their
old values. More generally, at every retained site $i$, both
comparisons have the same sign, positive at even distance from
the center and negative at odd distance. Indeed each step changes
the parity of both prefix lengths in the two comparisons, and
every map $F_j(t)=1/(j+t)$ is strictly decreasing.
The two original values of $h_i$ are therefore different.

The new pair cannot coincide with either old pair. If it did,
that old word would have the two safe infinite separators as
its exteriors and neither end could have limsup $b$. Hence at
every retained position the new height is strictly between the
two old ones, even if one of the two cuts gives equality.
In particular the central height is strictly above $a$ and
all retained heights are strictly below $b$.

There are only finitely many retained positions. Approximate both
separators by the finite versions followed by 2s. By convergence
the strict inequalities persist. In testing a new site, first keep
the opposite separator infinite. The bound there is $c$ by the menu.
Replacing the opposite separator too affects the incoming fraction
by $o(1)$ uniformly, since every further prefix map is 1-Lipschitz.
Hence all new heights are at most $c+o(1)<b$, even if a finite
version falls outside the interval of inward fractions. The resulting
word has a maximum in $(a,b)$ with
infinite 2 padding on both sides. This is a Markov value.
Use the same finite core repeatedly with lengths of intervening
runs of 2 going to infinity. For any fixed radius all sufficiently
late windows are windows of the padded core. Uniform decay of
the tail errors and visits to a maximizing position give the
same Lagrange value. This contradicts either gap hypothesis.

Now let a common factor have length $n$ and include a marked
window. For its exterior values $l,r$ measured at the two cuts,
the sign of the product of two differences at the marked center
is the sign of
$(-1)^{n-1}(l-l')(r-r')$. The order already proved gives
$$
                (-1)^n(l-l')(r-r')\ge0 .
$$
For an even palindrome compare the occurrence with its reflection,
also in $Y$. The product is $-(l-r)^2$, hence $l=r$ and the
infinite extensions mirror each other.

## Verification

The original exact rational `cuts.py` and receipt are preserved. Separate independent `audit_crossings.py` uses dyadic outer propagation, separate radius-31 matrix guards and 32 period repeats, cycle detection for alternating lexicographic comparisons, exact upper-ban checks and positive square-root brackets for the high threshold. See [review-receipt.md](review-receipt.md). Commands, run from the repository root:

```sh
set -eo pipefail
d=theory/verified/2026-12-28-crossings
python3 -BS "$d/cuts.py" | diff -u "$d/cuts.json" -
python3 -BS "$d/audit_crossings.py" | diff -u "$d/independent.json" -
```

The pressure-support and chain original receipts were also regenerated byte-identically during review. The only substantive prior dependencies for the support identification are the previously verified outer graphs, dimension/support theorem, continuity of d, and closure by all-2 padded maxima. The order and complexity rely just on the finite cuts, high threshold, and standard continued-fraction and gap arguments given explicitly here. No interval extension, no actual gap, no Lean formalization, no claim of literature priority.
