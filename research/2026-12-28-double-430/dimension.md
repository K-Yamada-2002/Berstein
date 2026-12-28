# Local dimension under a moving ceiling on the mixed arms

Use $q=4.1$ or $4.3$ and the [independent combinations](mixed.md).
Write $\delta=\dim_H D<1/2$. Put
$$
 \begin{aligned}
 T(c)&=\{3+x+y:x,y\in D,\ \sup_{i\ne0} h_i\le c\},\\
 f(c)&=\dim_H\{z:\lambda(z)\le c,\ \lambda(100z)\le q\}.
 \end{aligned}
$$
The two ordinary limsups in $f$ have **different ceilings**.
For any open interval $I$ meeting $T=3+D+D$, for $c$ sufficiently
close to $A$ from below (depending on $I$), including $c=A$,
$$
 \boxed{\quad
       \dim_H (I\cap T(c))=\dim_P(I\cap T(c))=2 f(c).
       \quad}                                                   \tag{1}
$$
In particular
$$
       2\delta-\dim_H(I\cap T(A-r))\asymp r^{2\delta}.
$$
The same holds for the loss in packing dimension. Here
$T(A)=T$. In an interval above $A$ these are central maxima
in $L_3\cap M_3$. One need not impose maximality of the
center for (1). For example at $4.3$ every neighborhood of $V$
contains a subset of $T$ of dimension $2\delta$ with **no**
maximal representation by the independent combinations:
use $I\subset(L,U)$ containing $V$.

## 1. Asymmetric ceilings

For finite real $t_1,t_2$ the dimension with respective bounds
$t_1,t_2$ on $\lambda(z),\lambda(Nz)$ is continuous, computable,
and equal to the packing dimension. Apply the
[finite return proof](../2026-12-28-finite-return/README.md)
with the following modifications.

* At site $i$ use the bound for the stream read there in $D_i$.
  The choice is fixed by the prefix and is unchanged whenever
  labels are reproduced. This is all that the four-choice
  bound and the join test use about the common threshold.
* Use an integer upper bound on both parameters. Test each
  site with the corresponding $z_j-2\eta$, where both rationals
  approximate their own ceilings within $\eta/4$. In (8) vary
  the two thresholds simultaneously by $\pm\eta$ as indicated
  there. Unimodular reduction preserves the order, sending
  the first and second coordinates to $V(X)$ and
  $NV(X)$ up to separate unimodular changes.
* The packing upper bound follows by grouping the eventual
  graph paths by both finite initial prefixes. For each $m$
  these paths lie in the enlarged compact sets with thresholds
  $t_j+\eta$ after dropping such prefixes. Equation (9) of
  [the local estimate](../2026-12-28-finite-return/local.md)
  bounds the upper box dimension there by $D_m+4e$.
  Countable stability of packing dimension and $m\to\infty$
  give the claim.

Each arm $x\in D$ satisfies $\lambda(q-3-x)\le A<q$.
A combination in $T(c)$ also has $\lambda(x)\le c$ on both
of its independently chosen arms. The affine equation relating
each to its original partner has primitive determinant of
absolute value 100. Therefore each independent arm here belongs
to a set of packing dimension at most $f(c)$ by unimodular
reduction. The product upper bound and Lipschitz addition give
the upper half of (1). Equivalently use the countable covers
by pieces with the uniform upper box bound just obtained.

By saturation $f(A)=\delta$. Furthermore
$$
  f(A-r)\ge d_{100}(A-r)\ge\delta-C r^{2\delta}.
$$
For the reverse loss, a point counted by $f(A-r)$ eventually
follows the graph at $q$ by the strictness of the elementary
bans. At $4.1$ the two additional isolated cycles contribute
dimension zero. On the principal component $C$ use a word
forcing height above $A-r/2$ on the $X$ stream. The
[single-word loss argument](../2026-12-28-double/loss.md#loss-of-at-least-order-eta)
and [its application at 4.3](gain.md#weights-and-loss-on-the-left)
give $f(A-r)\le\delta-c_0 r^{2\delta}$ for small positive $r$.

## 2. Access to high dimension with a binary past

In the rest of the argument use the dominant graph $C$,
with $X$ the stream whose ceiling is changed. We need to
enter a high-dimensional family after a specified finite
prefix while preserving all heights on $X$. The following
uniform estimate deals with the cost of changing the past.

Fix a directed binary cycle of the two-stream graph, which
exists by the [binary test](mixed.md#exact-realization-and-the-two-exits).
Fix its base vertex. Take a marker $w$ consisting of repeated
copies, with $k$ digits on $X$, ending at the same vertex.
Let a cut immediately follow $w$. For a bi-infinite path let
$H_i$ denote the height at the $i$th subsequent $X$ digit,
$i\ge1$. Call the cut usable at level $c$ if
$$
                 |H_i-c|>16\cdot 2^{-k-i}\quad(i\ge1).
                                                               \tag{2}
$$
If the past is replaced but the marker retained, the change
is at most $2^{2-k-i}$, by the $k+i-1$ common digits. In
particular if the original heights are all at most $c-\rho$
for $\rho>0$, they become at most $c-3\rho/4$ beyond a usable
cut.

**Claim.** For a sufficiently long fixed marker there is
$\gamma>0$ independent of $c$ such that the projected $X$
futures of bi-infinite paths having no usable copy beginning
in the future have dimension at most $\delta-\gamma$.
Allow arbitrary earlier histories compatible with the graph.

Use the [path law](../2026-12-28-double/loss.md#pressure-and-finite-multiplicity)
at exponent $\delta$. Conditional on any finite prefix,
the probability of an extension $p$ is comparable to
$L(p)^\delta$, with uniform constants. The following test
for a bad copy uses no unspecified earlier digits.

After the marker and the first $i$ further $X$ digits, replace
the past before the marker by fractional tail zero. Failure
of (2) at $i$ implies that the remaining outward fraction is
in a known interval of length at most $40\cdot2^{-k-i}$.
Stop that fraction at the first digit length with
$Q^{-2}\le2^{-k-i}$. The scale is comparable by the one-digit
bound. There are boundedly many paths to this stop meeting
the interval, by digit separation and bounded multiplicity.
Thus the sum of conditional probabilities of all such test
extensions, given the marker, is at most
$$
                      C_1 2^{-\delta(k+i)}.                    \tag{3}
$$
Indeed one first sums over the possible paths through the
$i$th $X$ digit, of total conditional probability one.
A test word after the marker uses at most $C_2(k+i)$ edges
by the run bound. These estimates are uniform also if the
unknown earlier history is chosen separately for each path.

At any starting vertex prescribe a bounded path to the base
vertex, then the marker. The total length is at most $b$
for this fixed marker. Its conditional probability $p$ is at
least some $p_0>0$ uniformly in the past. Cover futures
without usable copies by the following countable extensions
of any prefix:

* paths of the prescribed length differing from that word,
  of total conditional probability $1-p$,
* the prescribed word followed by a test extension for some
  $i\ge1$ as in (3).

Take $k$ so large that the series in (3) sums to less than
$1/4$. With a sufficiently small fixed $\alpha>0$, the total
conditional probability weighted by $\exp(\alpha\,\mathrm{length})$
in this cover is at most
$$
 \exp(\alpha b)\left(1-p+p\sum_{i\ge1}
 C_1 2^{-\delta(k+i)}\exp(\alpha C_2(k+i))\right)
                 \le 1-p_0/4 .
$$
Overlaps in the cover cause no problem for the sum. Iterate
the construction, updating the initial vertex. After $j$ stages
the sum of probabilities times the exponential factor is at
most $(1-p_0/4)^j$ by multiplication of exact conditional
probabilities. For a full prefix $p'$ the probability is
comparable to $L(p')^\delta$ and $L(p')\ge16^{-|p'|}$.
Choose $\gamma>0$ with $\gamma\log 16<\alpha$ (natural log).
The resulting cover has vanishing $(\delta-\gamma)$-cost
and diameters tending uniformly to zero. This proves the claim.

## 3. The lower bound in a prescribed interval

Choose a representation in $T\cap I$. Both arms can be read
as $X$ outputs of their own marked paths by reflection and
the exact equality test. Fix prefixes long enough that every
further combination remains in $I$ and both paths have entered
$C$. Use fixed connectors in $C$ to the marker base vertex.
The finitely many positions through the connectors, excluding
the center, have a uniform positive margin below $A$ for all
independent completions. This is the strict assertion in
[the competitor proof](mixed.md#recovering-the-arms-and-bounding-every-competitor).
Take $c$ sufficiently close to $A$ that these positions remain
below $c$, that $c>3.6$ and that $f(c)>\delta-\gamma$.
These choices are fixed for $I$ before approximating $f(c)$.

Let $\max(0,\delta-\gamma)<s<f(c)$. There is a strongly
connected finite memory refinement of $C$ with projected
dimension greater than $s$ and all two-sided heights on $X$
bounded by $c-\rho$ for some $\rho>0$. To see this, take
$\rho$ small with $f(c-3\rho)>s$ by continuity. All corresponding
one-sided pairs eventually have $X$ heights at most $c-2\rho$,
and eventually follow the graph at $q$ since its list is
strictly necessary also for limsups. At $4.1$ the periodic
alternatives have dimension zero. Use sufficiently long
windows of edges so the $X$ height range at any middle $X$
digit has width less than $\rho$ with free past and future.
Forbid windows whose upper bound exceeds $c-\rho$.
Every relevant tail follows this graph after discarding a
prefix. Every infinite path eventually stays in one strongly
connected component. If all component projections had dimension
at most $s$, countably many restorations of prefixes would
give the same upper bound on $f(c-3\rho)$. This proves the
assertion.

By Section 2, some bi-infinite path of this component has a
usable marker. Take the marker itself and copy its future
after each of the two connectors fixed above. This is legal
in $C$, and the entire marker uses binary digits. The
post-marker $X$ heights stay at most $c-3\rho/4$ even when
the actual preceding digits, including the central 3 and
opposite arm, replace the old past. In fact one can keep
a **finite** post-marker prefix and then allow arbitrary
paths in that same refined component from its terminal
memory state. Far enough past the cut, the effect of a
changed past is less than $\rho/4$, by comparison with an
extension through the original marker inside the component.
At the bounded number of earlier post-marker positions
freeze enough additional future edges that the outward
changes are less than $\rho/4$. These estimates are uniform
in the other arm, which affects only the past.
We obtain two independent copies of the same component
projection, with fixed prefixes, all combinations in $T(c)$.

For completeness, take the projection from this last memory
state and select loops giving a regular Cantor set $K$ of
dimension above $s$. The pressure at $s$ is positive by the
[finite path estimates](../2026-12-28-double/loss.md#pressure-and-finite-multiplicity).
Paths of length $n$ have exponentially growing total weight
to exponent $s$. Append bounded connectors back to the starting
vertex. Multiplicity from this operation is bounded since the
first $n$ edges are retained. Group by $X$ length, with $O(n)$
choices. Discard repeated $X$ words within a group of largest
weight, losing at most a fixed factor for this finite graph.
For large $n$ the sum of the minimum absolute branch derivatives
to power $s$ exceeds one by the continuant bounds. Their
continued fraction maps on $J$ have disjoint images, bounded
distortion and strict contraction. Using a slightly larger
interval if needed gives the usual smooth expanding full-branch
presentation. The same disjoint cylinder measure argument
with weights proportional to these powers gives dimension
greater than $s$, by increasing $s$ slightly first.

This $K$ is non essentially affine. Otherwise for a smooth
change of coordinates $h$ of class $C^2$ with nowhere zero
derivative the conjugated expanding map would have zero
second derivative on the set in those coordinates. The
inverse branches and their iterates also have this property.
For each word $v$ of the loop system and $x\in K$, taking
logarithmic derivatives in those coordinates gives
$$
 \frac{h''}{h'}(x)=
 \frac{h''}{h'}(F_v^n(x))(F_v^n)'(x)+
 \frac{(F_v^n)''}{(F_v^n)'}(x).
$$
The first term tends to zero. The second tends to
$-2p/(1+px)$ with $p=[0;\overline{v^{\rm rev}}]$.
Two distinct words of the same length have different such
$p$, a contradiction. This also proves the property for
arbitrarily small choices of the two regular subfamilies.

The sum of the two prefix images is a smooth function of
two independent points of $K$ with both partial derivatives
nonzero. [Moreira, Theorem 1](https://arxiv.org/pdf/1611.00933#page=1)
therefore gives dimension $2\dim_H K>2s$, since
$\dim_H K\le\delta<1/2$. This is the only external image
dimension theorem used in (1). Letting $s$ increase to $f(c)$
proves (1).

## 4. A restriction on central maxima below the gap

Write $L,U,S$ as in [the gap calculation](mixed.md).
Every element of $S$ below $A$ is at most $L<A$. Fix $c$
strictly between $L$ and $A$, sufficiently close to $A$
that the upper loss estimate applies. Then
$$
          \dim_P(S\cap(-\infty,A))\le2 f(c)<2\delta .
$$
On any open interval meeting $T$ below $A$ the full mixed
set has dimension $2\delta$ by (1). Consequently the heights
there admitting **no** central maximum by these combinations
still have Hausdorff dimension $2\delta$. They may have other
representations in the spectra. This is an obstruction for
the specified arms only.
