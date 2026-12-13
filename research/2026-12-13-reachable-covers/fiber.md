# How long can both arms follow exact witnesses at 4.2?

Let $q=21/5$. Let $D$ be the left fractional values of two-sided
continued fractions with height $q$ at the mark and height at most
$q$ everywhere. Let $D_0$ restrict to outward arms starting with
`11 / 11` and avoiding `131,32313,31323` separately. No assumptions
on the alphabet or arms are made in the definition of $D$.

**Bounds.** The [finite checks](fiber.py) and the argument below give
$$
 0.441<\dim_H D\le\overline{\dim}_B D<0.442,\qquad
 0.415<\dim_H D_0\le\overline{\dim}_B D_0<0.416.
$$
In particular the upper box dimension of the heights from recombining
exact witnesses, even without checking other positions after the
exchange, is less than $0.884$. This improves the
[previous upper bound](https://github.com/K-Yamada-2002/Berstein/blob/4e8c3c8670bff0059f8535a73fd733d95318125e/research/2026-12-13-fiber-density/README.md) of $0.912$.

There is also a restriction on **approximate** recombination. Within
$[q-r,q+r]$ the total length of heights with a marked 3 for which
both arms are within $r^5$ of respective arms of exact witnesses is
$O(r^{1.022})$. With the three bans and the indicated starting words,
using $D_0$ as the source, the bound is $O(r^{1.088})$ even for
tolerance $r^4$. These restrictions do not preclude a neighborhood
in the spectra. A cover can leave the exact witnesses earlier.

## A finite graph of successive digits

A 5 or larger already exceeds $q$. With digits at most four, a 4
gives at least $4+2/5$. On the remaining three digits all fractional
tails lie in the invariant interval $J=[5/19,19/24]$. The three
images $f_i(J)$ are disjoint, where $f_i(x)=1/(i+x)$ and $F_u$ is
their composition in word order. Digits below three give height
at most $2+2\max J<q$. Thus the mark is 3 and the two fractional
values sum to $6/5$.

For a rival 3 inspect strings $x,y$ to the left and right in
outward order. If the lower ends of $F_x(J),F_y(J)$ sum to more
than $6/5$, the word $\mathrm{rev}(x)\,3\,y$ and its reverse are
forbidden in every witness. For the outer estimate, grow the shorter
arm, right in a tie, up to 12 digits in total. Retain only such
necessary bans. For the inner estimate grow the wider interval,
right in a tie, and forbid undecided cases too. In either case
stop if an earlier ban already rules out the window or the sum
of upper ends is strictly below $6/5$.

For each lower bound the separate `rivals` check proves a strict
bound below $q$ at all other positions. The ordinary test needs
at most 12 digits in total. At distance 1 through 12 in either
direction it fixes the two starting words and the mark, allows
all violations containing the mark, and checks up to 24 digits in
total. None remains undecided. In the inner case it matters that
we start after one of the [six returns](atlas.md#a-test-at-the-actual-42-equation).
In all three graphs the bans apply only within individual arms.

| Graph | Fixed starting words | Bans | Reached | With infinite continuation | Distinct live equations |
|---|---|---:|---:|---:|---:|
| $D_0$ | `11 / 11` | 3 | 239 | 217 | 57 |
| Subset of $D$ | `111112 / 112111` | 151 | 3,257 | 2,751 | 57 |
| Superset of $D$ | empty | 115 | 3,255 | 2,895 | 63 |

Use the [existing integral updates](../2026-12-13-fiber-density/pressure.py).
After full prefixes $u,v$, solve $y=T(x)$ for the remaining tails,
with $T=F_v^{-1}(6/5-F_u)$ as a fractional linear map. Store its
matrix $(a,b,c,d)$ up to sign with $|ad-bc|=25$, together with
the longest suffix of each arm that is a proper prefix of a ban.
Advance the left if $|c+2d|<10$, otherwise the right. Keep every
legal digit for which $(cx+d)y-(ax+b)$ straddles zero on the four
corners of $J^2$. Iterate deletion of vertices with no remaining
children to exhaustion. No exact pair is lost.

Every infinite path in this graph realizes the central equality.
Indeed each surviving vertex has a real solution in $J^2$ by the
corner test and continuity. The partial derivatives at such a
zero have product of absolute value 25, and the matrices range
over a finite set. Their absolute ratio is bounded above and away
from zero. Pulling back the root equation shows that this ratio is
$|F'_u(x)|/|F'_v(y)|$, since clearing the denominators multiplies
both partials at a zero by a common nonzero factor. Thus the two
prefix derivatives are comparable, uniformly over paths. Both
prefixes must grow without bound. Nested cylinders give the claimed
solution, unique for the path.

For $D_0$, 11 live vertices have the initial equation after `11 / 11`.
After removing all 11, pruning still leaves 180 vertices from which
one can avoid that equation forever. This counts paths for the
specified order of reading the arms.

## Integer bounds on every scale

After the fixed starting words, initialize one ratio $r_0=1/2$
on each arm. On appending a digit $i$, multiply that arm's product
$E$ by $i+r_0$ and update $r_0$ to $1/(i+r_0)$. For a word with
matrix entries $(A,B,C,D')$ read after initialization, the product
is $B/2+D'$, between $D'$ and $2D'$. Consequently cylinder lengths
are comparable to $E^{-2}$, including the fixed starting words
which only change constants. By the gradient comparison, both
cylinder lengths are comparable to $(E_L E_R)^{-1}$.

Store up to five further digits on each arm. The reversed stored
suffix applied to $J$ encloses the current ratio on that arm.
On an edge use the maximum possible factor $i+r_0$ for a lower
estimate and the minimum for an upper estimate. Raise its reciprocal
to $s$, round outwards to billionths by integer powers and form
the nonnegative edge matrix $A_s$, adding parallel edges. The
[output](fiber.json) records strict tests for positive vectors $v$.

| Graph | Vertices with history | Lower $A_s v>v$ | Upper $A_s v<v$ |
|---|---:|---:|---:|
| $D_0$ | 1,574 | $s=0.415$ | $s=0.416$ |
| Inner | 3,255 | $s=0.441$ | |
| Outer | 3,326 | | $s=0.442$ |

The vector search starts at $10^{18}\mathbf1$ and takes the
coordinatewise floor of $(v+A_s v)/2$. Only the final strict
integer comparison is used. The inequalities thus hold for the
unrounded extremal weights, and by continuity also at a slightly
larger exponent in the lower tests or smaller one in the upper
tests. Denote that exponent by $\sigma$.

For a lower test distribute each vertex's mass among edges
proportionally to their unrounded weights times the child vector
entries. By $A_\sigma v>v$ the mass of any path cylinder is at most
$C(E_L E_R)^{-\sigma}$ by telescoping. Stop at the first time
$E_L E_R\ge 1/h$. Overshoot is less than fourfold and the products
grow uniformly. The stopped rectangles have both sides comparable
to $h$. They are disjoint because at the first different edge the
choice of arm agrees and the digit intervals are disjoint. All meet
the line of sum $6/5$. For paths projecting into an interval of
length $h$ they lie in a square of side $O(h)$, so only boundedly
many such rectangles occur by area. The projected probability has
mass $O(h^\sigma)$ on every such interval. Summing over covers
gives the lower bound.

For an upper test the total of the products of edge weights times
the final vector entries on any finite stopping antichain is at
most the initial vector entry, by $A_\sigma v<v$. Each stopped
path contributes at least $c h^\sigma$. This gives $O(h^{-\sigma})$
intervals of length $O(h)$, proving the upper bound. Moreover,
starting inside any cylinder stopped at scale $r$, the same proof
gives $O((r/h)^\sigma)$ further intervals at scale $h<r$ uniformly.
Here the vector entries have positive minimum, and the remembered
history still encloses the actual ratios. The number of rectangles
at scale $r$ meeting the exact line over any interval of length
$O(r)$ is bounded by the same area argument.

## Consequence for approximate arms

The right arm set is $6/5-D$ or $6/5-D_0$, respectively. For
$h\le r$, a height within $r$ of $q$ formed with errors at most $h$
lies within $2h$ of $q+x-z$ where $x,z$ belong to the relevant left
set and $|x-z|\le 3r$. At scale $r$ there are $O(r^{-\sigma})$
possible rectangles for $x$ and boundedly many for $z$ given the
first one. Refining both to scale $h$ costs $O((r/h)^{2\sigma})$.
Each resulting pair contributes at most $O(h)$ of length. This
gives $O(r^\sigma h^{1-2\sigma})$. Substitute $h=r^5$ with
$\sigma<0.442$ or $h=r^4$ with $\sigma<0.416$. For exact mixing,
covering both copies at the same scale also gives upper box
dimension at most $2\sigma$.
