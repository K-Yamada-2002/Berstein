# Uniform relative error near $2+\sqrt5$

Write $S=L_3\cap M_3$ and use [the notation for the tangent](README.md).
For $0<t\le10^{-3}$ and either sign,

$$
 \operatorname{dist}(q_*\pm t,S)\le\frac{t}{4\cdot10^9+1}. \tag{4}
$$

The point $q_*$ itself belongs to $S$ by placing 3 between two
infinite strings of ones and then taking longer centered blocks
separated by twos for the limsup. A disjoint open interval inside
the stated neighborhood has its midpoint at distance $d+w/2$
from $q_*$ where $w$ is its length and $d$ the distance to the
nearer endpoint. Equation (4) gives $w/2\le(d+w/2)/(4\cdot10^9+1)$,
so $w\le d/(2\cdot10^9)$. The same bound holds for gaps of either
classical spectrum.

[Driver](project.py) · [Output](projections.json) ·
[Replay commands](experiments.md).
This is a finite positive error bound. It leaves open whether the
neighborhood is contained in the spectra.

## Three overlapping ranges

Prepend $n$ ones to each of two stems and mark a 3 between the
arms. As in the [one-scale calculation](../2026-12-13-shared-shapes/departures.md#one-template-for-every-scale),
put $p=(-r)^n$, $\beta=\varphi+p\alpha$ and $\gamma=1-p$.
For a remaining fractional tail $z$, define

$$
 V_p(z)=1+\frac{s(z-\alpha)}{\beta+\gamma z},\qquad
 h^n(z)=\alpha+p(V_p(z)-1),\qquad V_p'(z)=\frac5{(\beta+\gamma z)^2}.
$$

The normalized target for $q_n(d)$ is $2-d$ in the sum of two
$V_p$ coordinates. The following intervals of $d$ are each
covered with normalized error at most $1/B$.

| $n$ | $d$ | $B$ | Projected bands |
|---|---|---:|---:|
| 4 | [0.025, 0.047] | 165,000,000,000 | 141,394 |
| all $n\ge5$ | [0.025, 0.065] | 165,000,000,000 | 7,022,496 |
| all $n\ge5$ | [0.065, 0.172] | 64,000,000,000 | 9,377,750 |

For each of the last two rows take one outward dyadic interval for
each $5\le n<30$ and use $[-82,82]2^{-48}$ for **all** $n\ge30$.
The latter contains $[-r^{30},r^{30}]$ and also $p=0$. There are
53 checks in total. Since $0.172r^2>0.025$, the physical ranges of
each parity overlap. The negative side reaches $0.047r^4$ and
the positive side $0.172r^5$, both above $10^{-3}$. Finally
$Bd>4\cdot10^9+1$ in every row, giving (4) after multiplication
by $r^n$.

## The only allowed exceptions

For $n=4$ use just `11 / 11` after the initial ones. For $n\ge5$
use the **same 22 pairs** in [the driver](project.py) at every
scale. After a stem, forbid every newly completed `131` on that
arm. A 3 at the final digit of a stem can be followed by 1 only
if its other neighbor is different from 1. This follows from the
suffix state `13`. Every stem has length at least two.

* Any noncentral 3 outside `131` has a neighbor at least 2, giving
  height at most $3+\max f_1(J)+\max f_2(J)<4.234$ with
  $f_i(z)=1/(i+z)$ and $J=[5/19,19/24]$.
* Each pair contains at most one further `131`, counting also
  an occurrence beginning at the last initial 1. For each of
  the 14 exceptional pairs use the known outward suffix and
  the reversed inward digits including five initial ones. Bound
  both unknown residual tails by $J$. The upper bounds in the
  output are all below 4.234. This also applies to an infinite
  inward string of ones.
* The marked heights exceed 4.235 for the $n=4$ fragment and
  4.234 for $n\ge5$, even with the certified errors. Thus the
  mark is maximal. Increasing blocks separated by long runs of
  twos give Lagrange realizations. No `131` can cross a junction
  with such a separator. Near a mark the shifts converge to the
  original word and away from all marks every limit avoids `131`.

At $p=0$, $V_0=1-T$. Extend each stem to the left by infinitely
many ones. The same estimates put every height at a 3 below
$q_*$. Thus both resulting arms lie in $K$ by the sign test.
This gives $\operatorname{dist}(d,C)\le1/(64\cdot10^9)$ for all
$d\in D$, as used in (1).

## What the replay verifies

Regenerate and audit the [one-ban graph and finite-precision table](../2026-12-13-shared-shapes/README.md#finite-precision).
The 18 side states remember suffix, parity and two digits.
There are 310 reciprocal derivative ratio bins with pitch
$509/500$, and 64 moving atoms. The independent integer checker
verifies 2,943,586 claims beyond the initial estimates with zero
failures. The table stops at level 52. Its induction uses only
strictly lower levels for positive dependencies. A level-$h$
atom certifies distance at most
$\sqrt{2^{-h}w_iw_jD_iD_j}$, where $w_i$ is 2 or 3 according to
parity and $D_i$ is the absolute derivative at the minimizing
tail.

For a digit prefix with matrix rows $(a,b),(c,d)$, the effective
bottom row in $V_p$ is $(\gamma a+\beta c,\gamma b+\beta d)$.
Its ratio is checked strictly inside the original shape bounds,
with one inward dyadic unit of clearance. For a minimizing tail
$\xi$ put $E=(\gamma a+\beta c)\xi+\gamma b+\beta d$.
Then $D_i=5/E_i^2$. The projector intersects every ratio bin
needed for $(E_i/E_j)^2$. With integer lower bounds $e_i\le E_i$
it requires $5B\sqrt{2^{-h}w_iw_j}\le e_i e_j$, rounding the root
upwards. It rounds each projected interval inward and checks that
the advancing chain covers the whole outward-rounded window.
All these tests are uniform over the parameter box. A floating
estimate only selects where to begin the checked bin comparisons.

The [projector](../2026-12-13-shared-shapes/cover.cpp) and
[coordinate change](../2026-12-13-shared-shapes/scaled.patch)
are reused. The driver raises the band limit to 500,000 per
projection and fails if the fixed list of entries is exhausted.
All 22 pairs contributed. The largest single check used 361,325
bands. As a check on sizes, the input denominators are below
$2^{24}$, the scaled effective denominators below $2^{36}$, and
the code uses signed 128-bit products for the squared comparisons
at scale $2^{48}$. The placement and level checks were applied at
every advance. The finite error is never replaced by zero.
