# Three stopping scales and marked words

We prove an upper bound matching the [lower bound for arbitrary
labelled graphs](../2026-12-29-loss/states.md). Use $q=41/10$ or
$43/10$, $X=X_q$, $s=d(X)$, and the exact marked equality set
$\Gamma$ with dimension $\delta$. All implicit constants are
independent of the resolution. Put
$$
 P=2s-\delta,\qquad \alpha=P/\delta.
$$
We use the [two-stream graph, separation, uniform guard, proximity
and regularity](../2026-12-29-loss/clock.md#inputs-from-the-two-equalities)
and the [pressure and grid estimates](../2026-12-29-loss/bounds.md).
In particular $1/5<\delta<2s/3$ and $s<1$, by the
[certified bounds for $s$](../2026-12-29-loss/rates.md) and
[those for $\delta$](../2026-12-29-tangencies/pasts.md). For any digit
word $w$ write $\ell_w=Q_w^{-2}$ and give it weight $\ell_w^s$.
Recall $Q_w$ is the denominator continuant,
$\ell_{ab}\in[\ell_a\ell_b/4,\ell_a\ell_b]$,
$16^{-|w|}\le\ell_w\le 2^{1-|w|}$, and reversal preserves scale.
With any number of pieces the product of weights is an upper
bound on the weight of their concatenation.

## A finite decision at scale $t$

At a marked 3 read the two arms in increasing distance from the
mark, at each step extending the arm of larger scale. Use the left
on ties. Stop at the first applicable rule below.

1. If the marked string does not occur in $X$, reject.
2. If the upper bound for its central height with arbitrary exterior
   fractional parts in $J=[1/4,4/5]$ is strictly below $q$, accept.
3. If both arm scales are at most $t$, leave the decision open.

Write $F_t$ for the list rejected and $D_t$ for the list left open.
Both are lists of words with distinguished centers, in physical
left-to-right order. On ordinary sites the *strict* test forbids all
of $F_t,D_t$. The *weak* test forbids just $F_t$. These tests
are pointwise conditions on complete windows. A site 1 or 2 is
always safe. Throughout the proof these lists are defined using
occurrence in the true shift. This is an existence proof.

The [balanced count](../2026-12-29-loss/number.md#matching-constructions)
gives $O(t^{-\delta})$ words in the two lists together, each arm
of length at most $\lceil\log_2(1/t)\rceil+1$. Indeed a scale
$\le t$ is never extended in this test. In $D_t$ both scales
are in $[t/16,t]$. The members of $D_t$ have total weight $O(t^P)$.
Their markers have height in $[q-2t,q+2t]$ with arbitrary ternary
exteriors. The lower bound follows from rule 2 and the upper from
rule 1, since the range has width at most $2t$.

## A list extending the open decisions

Take large integral $L$ and set
$$
 r=2^{-L},\qquad e=1/1000,\qquad c=1-e/8,\qquad
 v=r^c,\qquad u=r^e,\qquad h=r^P.
$$
Thus $r<v<u$. At every open word in $D_v$ continue the same
balanced decisions down to $r$. Keep the accepted leaves as
the inner list $\mathcal B_-$ of marked words. Include also the
open leaves $D_r$ for the outer list $\mathcal B_+$. Use the
first applicable stopping rule at each new node. In particular
an element of either list has a unique central $D_v$ subwindow,
where the center is part of the data.

Both lists have $O(r^{-\delta})$ elements and each has total
weight $O(v^P)$. For this last claim group the leaves by the
larger arm scale in $(t/2,t]$ for dyadic $t$ between $r$ and
$2v$ (enlarge the endpoints by a fixed factor if needed).
Both scales are comparable to $t$. The parent was undecided,
with scales comparable to $t$. Its occurrence in $X$ has marked
height within $O(t)$ of $q$. The parent arms are therefore
within $O(t)$ of a pair in $\Gamma$, using proximity. The same
holds at the leaf, since extending a cylinder on this scale
changes its points by $O(t)$. Cover $\Gamma$ by $O(t^{-\delta})$
balls of radius $t$. Only boundedly many arm prefix pairs of
these scales meet an enlarged ball by cylinder separation.
Hence the weight per scale is $O(t^{2s-\delta})$. Sum geometrically.
Each arm of a listed word has length between $cL/4$ and $L+1$.
The entire word has length at most $3L$ for large $L$.

## Two useful consequences

There is an absolute integer $b$ (for the fixed $q$) with both
properties below. They hold for either list and for $D_t$
with small $t$.

* Each arm except possibly its outermost $b$ digits is a prefix
  of the corresponding arm of an exact pair in $\Gamma$.
  Indeed a first difference after prefix $p$ separates two
  fractions by at least a fixed multiple of $\ell_p$, by the
  separation of digit images and the derivative bound.
  Moving back $b$ digits increases scale by a factor at least
  $2^{b-1}$, so proximity gives the assertion.
* With arbitrary ternary exteriors, **all sites except the mark
  and the outermost $b$ sites at either end** have height
  $\le q-\eta$ for a fixed $\eta>0$. Compare with the exact
  witness after discarding the bounded exceptions just obtained.
  Use the uniform noncentral guard and the exponential bound
  on continuity of height, increasing $b$ as necessary.

We also need a bound on the number of **different factors**
of arms, in either orientation. In either list $\mathcal B_\pm$
it is $O(r^{-\delta})$, including factors at arbitrary offsets.
For a factor of an exact stream starting within the common graph,
prepend the digits on that stream from a fixed access path to
the starting vertex, including an entrance. There are only
finitely many starting vertices and the added lengths are bounded.
Any finite portion reaching the graph from within an entrance can
be handled by restoring the omitted initial digits of the entrance.
These are prefixes of projections of $\Gamma$ after prepending.
For scales in $(t/2,t]$ there are $O(t^{-\delta})$ such prefixes
by regularity and separation. Boundedly many further outer digits
and reversal change this count by a bounded factor, with scale
still comparable. All factors have scale $\gg r$ since each full
arm does. Summing over dyadic scales proves the bound.
This step is useful even for a prefix tree, since one arm is
read from its far end toward the center.

Finally,
$$
 cP+e(s-\delta)>P,\qquad
 v^P u^{s-\delta}=o(h L^{-k})\quad\text{for every fixed }k .
                                                               \tag{1}
$$
Indeed $s-\delta>P/8$. This absorbs polynomial factors when a
listed word and a second almost maximal site occur close together.
