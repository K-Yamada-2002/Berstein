# Realizing a whole neighborhood of a padded maximum

Let $h_i=a_i+[0;a_{i-1},\ldots]+[0;a_{i+1},\ldots]$ and
$H=\sup_i h_i$. Let $E$ be the set of maxima of finite words
padded on both sides by infinite strings of 2s.

**Lemma.** Every $t\in E\cap(4.4,5)$ belongs to the interior of
$L\cap M$. The central word and the digits of the original padding
up to any prescribed finite distance may be retained. If the
original word is ternary then the interval is in $L_3\cap M_3$.

The digits are at most 4. At digits 1 and 2 heights are below 4.
Keep a long finite pad of 2s at each end and after these pads
allow the independent tails $x,y\in K$ of the
[projection lemma](projection.md), read outwards. Every **new**
position with digit 3 has height strictly below 4.4, uniformly.
Indeed its neighbors and next neighbors are ternary. If a neighbor
is at least 2 the two fractions sum to at most $1/2+5/6$.
Otherwise the next neighbors are 1 or 2 by `1313` and `3131`,
and at least one is 1 by `21312`. Therefore the upper bound on
the sum is $11/17+17/23<1.4$, using the common invariant interval
$[1/5,5/6]$. All the relevant short words are legal across the
junction since the padding is long, no forbidden word starts
with two 2s, and the list is closed under reflection.

The old sites of height below $t$ remain uniformly below it, by
contraction through these pads and finiteness off the 2s. The
word before the changes is nonperiodic since $t>4.4$ and it is
eventually constant in both directions. By the
[three-height identity](../2026-12-25-height-multiplicity/README.md)
there are at most two maximizing sites. At one such site $i$, the
height as a function of $x,y$ is a constant plus
$A p_r(x)+B p_s(y)$ by the continuant formula, with $AB\ne0$ and
$r,s\in[0,1]$. Here $A,B$ are the signed inverse squares of the
two denominators. The reference fractions are both $\alpha$.
In the case of a unique maximum the first projection radius now
suffices, shrinking the interval if necessary.

Suppose $i<j$ are both maximizing. For a change $u$ of the left
fraction at $i$ and $v$ of the right fraction there, we have
$$
 h_i-t=u+v,\qquad h_j-t=(-1)^{j-i}(c u+d v),
 \qquad 0<c\le25/36,\quad d\ge36/25 .
$$
Indeed the left fraction at $j$ is obtained from the one at $i$
by extra digits with absolute derivatives at most $25/36$ on the
invariant interval. On the right apply the same argument in the
opposite direction. The bounds concern secants, so no linearization
error is involved. For every sufficiently small $\delta$ of either
sign, use the second projection radius to impose
$$
 u+v=\delta,\qquad (-1)^{j-i}v<0 .
$$
The strict sign on $v$ just prescribes a sign on one physical
tail by monotonicity, and $|v|$ is bounded below uniformly for
the fixed pads. Thus
$$
 h_j-t\le (25/36)|\delta|-(36/25-25/36)|v|<\delta
$$
after a further uniform reduction of the radius. The new maximum
is $t+\delta$, attained at $i$.

This proves the claim for $M$. For $L$, make copies of the
central word with longer and longer truncations of the chosen
tails on both sides. Close each truncation outwards with a 2
unless it ends in `2131`, in which case append `12`. This
preserves legality and allows arbitrarily many further 2s.
Join the copies with growing runs of 2s, respecting orientation.
The bound at every new 3 still applies, including at the ends
of the truncations. The original finitely many central positions
converge in height to those in the chosen realization and all
other sites stay uniformly below $t+\delta$. The forward limsup
is exactly $t+\delta$.

## Detecting interior by dimension

As in the [component argument](../2026-12-28-components/support.md),
write $X_t=\{H\le t\}$, $d(t)$ for the Hausdorff dimension of its
one-arm projection and $S$ for the set where $d$ is nonconstant
in every neighborhood. We claim on $(4.4,4.528)$ that
$$
 S=\overline E
  =\overline{\operatorname{int} L}
  =\overline{\operatorname{int} M},\qquad
 \operatorname{int}S=\operatorname{int} L=\operatorname{int} M.
$$
All equalities of sets on an open range mean after restriction.
Below 4.52173 we already have [the characterization by padding](../2026-12-28-components/refinement.md#results)
and [exclusion of interior outside the support](../2026-12-28-bands/local.md).
For clarity we give the extension through 4.528.

Use the [finite graphs](../2026-12-28-components/interpolation.md#1-the-finite-graphs)
$A(u,k)$ on four digits, based on separate arm minima through $k$
digits at each site. For $4.49\le t<4.528$ take $u\downarrow t$ from
above and $k\uparrow\infty$ with the height error $e_k$ satisfying
$u+e_k<4.529$. Every path avoids `14`, `24` and their reverses by
the lower bounds at a 4. Use [wide.py](wide.py) and
[its output](wide.json) for the following strict cuts.

* At a 1,3 or 1,4 split insert constant 2s. At a 2,4 split use a
  3 followed by constant 2s. If 4 is an option, the preceding digit
  is 3 or 4.
* For an adjacent split, the following table gives a side to test,
  a forced prefix and a bridge (then at least 60 copies of 2).
  If **any** witness on that side lacks the prefix, the bridge
  gives a strict cut between it and any witness on the other side.

|split|side|prefix|bridge|
|---|---|---|---|
|1,2|1|113|1133|
|1,2|2|231|23111|
|2,3|2|2131|21312|
|3,4|3|3131|31312|

The program compares all allowed prefixes of the indicated lengths
using $[1/5,5/6]$ at free ends, and bounds every inserted 3 with
the past free except for the preceding-digit condition when 4 is
an option. Separations exceed $10^{-4}$ and all inserted heights
are uniformly below 4.49 even with arbitrary four-digit exteriors
after the 60 twos.

Write $\ell_w=Q_w^{-2}$ with $Q_w$ the continuant. At a split
without such a cut the possible successor packs are therefore
$(113,231)$, $(2131,3)$ or $(3131,4)$. From any nonempty prefix
the previous denominator ratio is at least $1/5$. The sum of
relative $\ell^{1/5}$ in each pack is strictly below one by the
[integer power bounds](wide.json). A single continuation has weight
at most 1. The [stopping argument](../2026-12-28-components/interpolation.md#2-from-a-tree-estimate-to-an-upper-dimension)
bounds the number of descendants without a cut down to relative
scale $1/B$ by $O(B^{.20})$. This holds also when a forced word
passes the new stop, since that word has bounded length. The
[80-step pressure bound](../2026-12-28-components/interpolation.md#5-two-absolute-pressure-bounds),
which uses just the four exclusions above, gives $O(B^{.72})$ for
all descendants.

Two cuts in opposite directions in a component force it into
the component $P$ of the constant 2 cycle, by interpolating
both arm minima as in the cited graph argument. Therefore any
other component has projection dimension at most $.20$, whereas
$P$ has dimension greater than $.55$. The
[principal heights proof](../2026-12-28-components/support.md#2-principal-heights)
now applies, with $.20$ replacing $.16$. In particular $t\in S$
exactly when the decreasing principal maxima tend to $t$.
Closing a long peak window in $P$ by paths to and from the 2 cycle
then gives $t\in\overline E$. Conversely padded words of maxima
approaching $t$ belong to each such $P$ eventually, proving the
reverse inclusion.

If $t\notin S$, choose a graph whose principal maximum is strictly
below $t$. In a sufficiently fine later graph no central vertex of
a realization $h_0=H$ close to $t$ belongs to its principal
component. Indeed projection of the later principal paths lies
in the earlier principal component, and agreement through a whole
later vertex makes the change in the central height arbitrarily
small. Either there is no path from the vertex to the constant 2
cycle or there is none in reverse. In that direction **no** cut can
occur in the continuation tree, since interpolation of a retained
past with two extensions would give just such a path. Thus for a
fixed vertex the two arm fractions near $t$ have covering exponents
at most $.20$ and $.72$ in one order. There are finitely many
vertices. Centered realizations exist by shifting and compactness,
so the local upper box dimension of $M$ here is at most $.92$.
In particular $\operatorname{int}M\subset S$ locally. Since $S$
is closed, the padded lemma and $L\subset M$ give the claimed
closure identities, and closedness of $L,M$ gives the interior
identities.
