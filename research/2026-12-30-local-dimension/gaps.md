# A smaller fiber exponent at either end of a gap

For $t\in J=[4.1,4.52]$ write $F_t(e)$ for all pairs $(x,y)$
of arms with $H\le t+e$ and $|h_0-t|\le e$, witnessed by a
common bilateral word. This is the approximate fiber of the
[earlier gap argument](../2026-12-28-assouad/README.md).
Use the sup metric and covering numbers by radius-$r$ balls.
Put
$$
          \sigma=1/25,\qquad
          \sigma_0=\sigma-\frac{1}{2\cdot10^{10}},\qquad
          \sigma_1=\sigma-\frac{1}{4\cdot10^{10}} .
$$

**Claim.** If $(t-g,t)$ or $(t,t+g)$ misses $S$ for $g>0$,
then for $0\le e\le r<R\le1$, $|I|=2R$,
$$
        N_r(F_t(e)\cap(I\times\mathbb R))
                       \le C(t,g)(R/r)^{\sigma_1}.             \tag{17}
$$
The same holds in the other coordinate. In particular the
Assouad dimensions of $F_t(0)$ and both projections are
strictly below $.04$. Neither the constants nor the sizes of
the initial scales are asserted uniform up to accumulation of gaps.

We also get, when the gap is on the **right**, for some $\eta>0$,
$$
 \overline{\dim}_{\rm B}(L\cap[t,t+\eta])\le2\sigma_0<.08,
 \qquad
 \overline{\dim}_{\rm B}(M\cap[t,t+\eta])<.714.               \tag{18}
$$

## The right side and the finite formula

The upper verified interval extends past $4.52$ and is in $S$,
so the upper-side case needs only the lower part of $J$.
Choose an exact overlap graph $Y=X_b$ with $t<b<t+g$,
$b\notin M$, using the argument of [(14)](target.md#fixed-windows-off-s)
for the small component bound, taking $b$ sufficiently close and
radius sufficiently large. In detail the
[split computation](../2026-12-28-split-bounds/README.md#what-the-computation-has-to-show)
bounds nonprincipal components from the threshold and past tests
alone, without requiring the strict inequality $p_P<t$. Here
$p_P\le t$, since any higher site in $P$ could be retained above
$t$ in a word ending in 2s in both directions. Its maximum would
be in $(t,t+g)\cap S$. See also
[the frozen component](../2026-12-28-assouad/corners.md#a-frozen-principal-component).
We have $d_P=d(t)$, and in the middle range
$I_0=[4.127328,4.216371]$ we have $d_P<.674$. The exponent
$\sigma_0$ is valid for all other components by the margin
calculation below. Outside $I_0$ the other components can be
taken simple, and $d_P<.685$. Use (2) at the cut $a=t$.
The pair $P,P$ never qualifies and $L$ uses only the other
components. This proves (18) by adding the singleton $t$ to a
shorter window, using (3). It also gives an Assouad upper bound
$d_P+\sigma_0$ for the centered triples with $t<H<b$.

For (17) on the right there is a direct graph proof. Work at
small $r$ with $t+r<b$ and central digit 3. At a central vertex
outside $P$ at least one direction cannot reach $P$ and so
(4) of [the finite proof](finite.md#a-uniform-count-for-arms)
applies to that arm with $s=\sigma_1$.
At a central vertex in $P$ let $X,Y'$ denote the largest left
and right fractions staying in $P$. Then $3+X+Y'\le t$.
If $x\le X,y\le Y'$, both deficits are at most $r$.
Otherwise one arm is strictly larger than the corresponding
extremum. On that side no replacement at any visited $P$
vertex by a ray in $P$ can improve it. Such a replacement would
remain in $P$ from the center to infinity. The visit to $P$
is therefore of type 2 in (4), and all other components have
dimension at most $\sigma_0$. We get (4) on that arm as well.
For either choice of arm the other varies by at most $3r$ over
an interval of length $r$ in the chosen coordinate. The initial
$2R$-interval on one side restricts the other to length at
most $4R$. Finite unions and a fixed adjustment for large $r$
prove (17) in this case.

## Changing the pressure test in the two-cut proof

For the lower-side gap the
[earlier zero-dimension estimate](../2026-12-28-assouad/README.md#theorem)
already suffices on the separated ranges, with the needed
approximation estimate. This includes both endpoints of $I_0$
by [the recorded bands](../2026-12-28-bands/bands.txt).
The very top range cannot have such a gap. In the remaining
interior of $I_0$ we use the
[two-cut comparison](../2026-12-28-assouad/splits.md) and
[its version with pressure](../2026-12-28-assouad/middle.md).
We detail the change needed to use the full bracket, since it
also constrains later splits.

Use $D$ for the length of a sample interval in the first
coordinate and $s$ for separation, with
$$
             \max(32e,10^6D^3)\le s\le D\le D_0 .
$$
Take $D_0$ small enough for the two-cut comparisons, $2D_0<g$,
$D_0<10^{-18}$, and so any two ternary fractions at distance
at most $2D_0$ have a common prefix of length at least **26**.
Choose $t$'s leaves in the
[full bracket test](../2026-12-28-split-bounds/check.cpp)
by taking $a<t\le b$ at every threshold subdivision, trying
each initial pair of digits and the actual past at the split.
This choice exists since $t$ is interior to $I_0$.
There are finitely many leaves. Put $c$ equal to the largest
of 4 and their selected lower thresholds. Require also
$4D_0<t-c$. At every necessary test the witnesses have
heights at most $t+e\le b+10^{-18}$. Every successful bridge
has newly inserted heights at most $a\le c<t$ for all the
represented incoming fractions. The maximum past length is
22 and the four preceding digits put the finite denominator
ratio in the tested invariant interval, by
[the rounding and ratio argument](../2026-12-28-split-bounds/README.md#stopping-costs).
All tested suffixes are thus already fixed *on the arm*.

As in the [sample argument](../2026-12-28-assouad/middle.md#what-is-needed-of-a-split),
a usable cut is an eventually all-2 insertion bounded by $c$
at its new positions, with two members sharing the retained
prefix on each weak side of its coordinate. Among the two
on each side we can use one at distance at least $15s/16$.
The new-site bound is needed with one witness's incoming
past. Changing the opposite arm later costs at most $2D$.

### Discard before using a cost

Take a finite part with no usable cut, in the coordinate being
tested. At its common prefix $w$ do the following for one step,
considering nodes down to depth **30** below $w$, without
reading beyond those nodes. For a single point it suffices to
discard it. Drop children with just one point, charging their
points. Two surviving children must be an adjacent pair $j,j+1$,
since 1 and 3 admit an all-2 insertion. If just one survives
at the initial node, advance one digit. Otherwise choose the
verification leaf there and **keep that leaf** through the step.

At this split a successful minimum bridge $A$ starting in $j$
allows at most one remaining $j$ point at least $A$ in the
unprefixed coordinate. Two such points together with the
$j+1$ points would give a usable cut. Drop that possible
exception. Likewise drop at most one $j+1$ point at or below
a successful maximum bridge $B$ starting in $j+1$.
Reversal of order by a prefix preserves the two-sided count.
The remaining points satisfy the entire bracket $[B,A]$,
with the tested outward enclosures, or the trivial endpoint
on a failed search. **Propagate that bracket** by the necessary
state through each further digit. Repeat at each descendant
split at depths less than 30. At a singleton successor just
pass on the previous necessary state. This is valid because
the actual incoming fraction and every surviving unread tail
are retained by the necessary arithmetic, and the bridge
search resets only its own trial interval. No sibling used to
justify a discard is required to survive later discards.

We may do this pruning conceptually on the whole finite step
before applying the cost induction. It costs at most
$6\sum_{i=0}^{30}3^i$ points. A split still present after
pruning satisfies the bracket and both necessary lookaheads
using the surviving infinite witnesses. A split reduced to
one child may instead be treated as a singleton in the cost
induction. Omitting that split's bracket only weakens later
necessary restrictions. The bridge computation at any later
node depends on the incoming interval, which evolves by the
digits alone, since `bound` resets the allowed interval.
Thus the earlier pruning remains valid for the code's
singleton alternative. If the initial split disappears,
advance one digit with the remaining child or take an empty
list. Consequently a zero in `paircost` never discards an
unbounded surviving child on the strength of an empty sibling.

### Margin and iteration

For the surviving sample the
[stopping proof](../2026-12-28-split-bounds/README.md#stopping-costs)
now gives a prefix-free cover of length increments 1 to 30
with
$$
 \sum_{w'}(\ell(w')/\ell(w))^\sigma\le
         \rho=999999994/10^9 .
$$
The [recorded costs](../2026-12-28-split-bounds/result.txt)
include the other split bound $999998794/10^9$.
A singleton costs at most $1.263^{-2/25}<.99$.
All ratios are at least $16^{-30}$, so the same sum at
$\sigma_0$ is at most
$$
 \rho\,16^{30(\sigma-\sigma_0)}
 \le \frac{1-6\cdot10^{-9}}{1-4.5\cdot10^{-9}}<1,
$$
using $\log16<3$ and $\exp z\le1/(1-z)$ for $0\le z<1$.
This also supplies the margin used in (18).

Start with the longest common prefix of a nonsingleton part,
of scale at most $200D$ by the
[prefix estimate](../2026-12-28-assouad/splits.md#prefix-estimates).
Repeat the steps with fresh leaves, stopping at scale less
than $s/2$. A leaf contains at most one point. The sum of
$\ell^{\sigma_0}$ over all nodes is $O(D^{\sigma_0})$ by
geometric summation. A node has scale at least
$16^{-30}s/2$ except possibly an already stopped root.
Thus the entire part, including the bounded discards per step,
has $O((D/s)^{\sigma_0})$ points.

Finally split the sample into the
[dyadic groups with room on both sides](../2026-12-28-assouad/splits.md#choosing-cuts-with-room-on-both-sides).
For a missing lower side use the first coordinates in the
lower half of each group and the second coordinates in its
upper half. If both have usable cuts, the
[retained-site comparison](../2026-12-28-assouad/splits.md#every-retained-noncentral-height)
gives a padded maximum in $(t-2D,t-s/4)\cap S$, impossible.
In detail its center lies in $[t-D-e,t-s+e]$. Each retained
site is below $t-s/2$ by comparison with an extreme before
the whole sample splits and a witness at the cut afterwards,
using $10^6D^3\le s$. All inserted sites are below that bound
by $c+2D<t-s/2$. These cuts are already finite, so no
periodic approximations of the separators are necessary.
At least one half is therefore bounded by the count above.
Balanced halves give a total sample bound
$O((1+\log(D/s))(D/s)^{\sigma_0})$.

Use the [scale iteration](../2026-12-28-assouad/README.md#proof)
with $s=\max(32r,10^6D^3)$ until scale $32r$. Powers telescope.
There are $O(1+\log U)$ factors, each $O(U)$ for
$U=1+\log(2R/r)$, since the logarithmic scale ratios triple
at each full cubic step. Their product is absorbed into
$(R/r)^{\sigma_1-\sigma_0}$ after changing the constant.
The last intervals have both coordinate diameters $O(r)$,
as in the right-side proof. This proves (17) in full.
