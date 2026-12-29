
# Protecting the old competitors while replacing the tails

Let $q=4.1$ or $4.3$, and $A$ the lower endpoint of the corresponding
determinant-100 gap. Use the [first exact value](../2026-12-28-double/endpoints.py)
or the [second exact value](../2026-12-28-double-430/common.py).
Let $\Gamma$ be the compact set of arm pairs of bilateral words at
which $h_0=H=q$, with $H=\sup_i h_i$. The digit at zero is 3 and
all digits are ternary. Thus $3+x+y=q$ on $\Gamma$.
Use the maximum metric. For a digit word $U$ write
$\ell_U=Q(U)^{-2}$, using the continuant, with $\ell_\emptyset=1$.

## Inputs about the marked component

The following facts come from the earlier proofs.

* Each pair has a coding by one of finitely many entrances followed
  by a path in the strongly connected marked graph $C$.
  Every such coding works. See the
  [independent mixtures](../2026-12-28-double-430/mixed.md).
  There are 202 and 38 entrances respectively. Along the two outputs
  the scales are comparable, by the
  [matrix relation](../2026-12-28-double/loss.md#pressure-and-finite-multiplicity).
  Each graph step adds a digit to one of the arms. Runs on a single
  stream are bounded.
* $\Gamma$ is [Ahlfors regular](../2026-12-28-boundary-fibers/applications.md#regularity-at-every-marked-point)
  of dimension $\delta$, respectively $.24449384479379\ldots$ and
  $.316859440881258\ldots$. In particular the ultrametric from
  the scale of the common prefix in either arm is comparable to
  our metric. Indeed the two coordinates determine one another
  isometrically. On $J=[1/4,4/5]$, the three first-digit images
  are separated and $\ell_U/4\le |F'_U|\le\ell_U$ with
  $F_d(x)=1/(d+x)$. Also
  $\ell_U\ell_V/4\le\ell_{UV}\le\ell_U\ell_V$.
* Use the graph of individual projections and inward paths from the
  mixture proof. Outside four special edges there is a **fixed**
  slack below $A$ at every noncentral 3. At a special edge, each of
  the two greedy maxima bounds its corresponding tail, and together
  they give $A$ after adding 3. The inward fraction loses at least
  $c\ell_U$ where $U$ consists of the $|i|-1$ digits before this site
  in outward order. Crucially it already differs from its greedy
  upper bound **before** reaching the central 3. The root exclusion
  and the first-digit estimate are given in
  [the secondary height argument](../2026-12-28-boundary-fibers/applications.md#uniform-distance-below-the-sharp-secondary-height).
  The difference and this lower bound persist for any change
  beyond the center on the opposite arm.

For both $q$ the [checker](cycles.py) recalculates the four special
edges on the two projections, compares them to the previous record,
and checks that both ends of each belong to the core. It also
checks a fixed slack $1/3000000$ at the other 3s and the presence of
a 3 in **every 100 consecutive digits** of both greedy words at
a special edge. In fact the preperiod plus the period is less
than 100 and the period contains a 3.

## An estimate from the two ends

Fix $p\in\Gamma$ and a small $D>0$. Stop the paired path at the
first crossing of scale $D$ on the first arm, starting the test
after the entrance. Both arm scales at the stop are comparable
to $D$. Continue following a legal paired path a bounded number
of edges and arrange a block of at least 100 digits from $\{1,2\}$
at the end of **each** arm. One can choose the two cuts independently
inside a common infinite continuation. We require bounded extra
lengths on both sides. Their scales are still comparable to $D$.
The following loops in $C$ suffice.

|$q$|Output 0|Output 1|Maximum number of steps from a core vertex to the loop|
|---|---|---|---:|
|$4.1$|`121111122`|`111112122`|47|
|$4.3$|`111112212`|`112122111`|45|

[Exact paths and distances](cycles.json) use backwards breadth-first
search. Repeat the corresponding loop, for example, 15 times and
cut at an occurrence of `22` in the last copy on each side.

Now change both remaining tails **arbitrarily on the three digits**.
All heights through the cuts, except at the center, satisfy
$$
              h_i\le A-c\left(L_i+D/L_i\right)
                      \le A-c'\sqrt D,\qquad L_i=\ell_U .       \tag{1}
$$
Constants throughout are uniform in the initial pair, including
points with several codings.

Indeed all changed pairs are within $O(D)$ of the original.
A digit 1 or 2 gives height below $3.6$ (one may use $\le 3.6$).
At a 3 outside the special edges, comparing with the matched
continuation costs at most $2\cdot2^{-99}$ since the outward direction
has at least 100 fixed digits and the opposite arm also has at
least 100 fixed digits. This leaves fixed slack. We have $L_i\le1$
and $L_i\gg D$ through the cuts.

At a special edge the inward deficit is as above. The outward
greedy word must already differ **before or at the cut**, as the
last 100 digits are binary. Consequently the deficit is at least
$c\ell_V$ for the visible digits $V$ strictly after the site through
the cut. The first differing digit decides the order for all
possible continuations. Since $\ell_{U3V}\asymp D$,
$\ell_V\asymp D/L_i$. Adding the deficits proves (1).

## A sharp scale for every original pair

For $u>0$ let
$$
        E(u)=\{p\in\Gamma:\ \sup_{i\ne0} h_i\le A-u\}.
$$
Keeping the paired continuation on the binary loop gives the exact
same $q$ as before, with no further 3s. In fact any pair within
$c_0D$ of this new point in $\Gamma$ shares the entire pre-cut
words, for small fixed $c_0$. Taking $D=C_0 u^2$ with $C_0$
sufficiently large already gives
$$
                   \sup_{p\in\Gamma}\operatorname{dist}(p,E(u))
                                 \ll u^2.                     \tag{2}
$$
Only the binary-loop point itself is used for (2).

The reverse bound holds even allowing nearby central heights.
Here is a local form. In any ball of radius $V\le1$ centered at a
point of $\Gamma$ there is a point $p_*$ of $\Gamma$ such that
every ternary arm pair with central digit 3 within distance
$c V u^2$ of $p_*$ has **some noncentral height above $A-u$**.
One can take $p_*$ in the concentric half-ball.

To prove it, stop as above at a small fixed multiple of $V$
(use a fixed small multiple also at large $V$). Choose a special
edge. Its two greedy words are realized on a single bi-infinite
path of $C$ on the indicated projection. For the inward half take
longer and longer paths for the greedy prefixes and pass to a
limit. They cannot cross the root, and the finite entrance chains
are acyclic. The outward half starts at the other end of the edge.
Each half lifts to a paired path because the graph on this
projection is a copy of $C$ with silent edges of bounded run length.
The halves join at the specified edge.

Take the greedy inward digits as far as the first scale below
$u/8$. Read the corresponding finite edge segment in forward order,
preceding it by a bounded connector from the stop. Then follow the
special edge and the entire greedy future. The resulting paired
path gives $p_*$ with height at that site greater than $A-u/4$,
by the common inward digits and the exact greedy future.
Reversal of digits preserves the continuant, so $L_i\asymp Vu$.
Ternary arm pairs within $cVu^2$ preserve the digits through the
3 by first-digit separation. The height there changes by at most
$C cVu^2/L_i\le C' c u$ by inverting the prefix on the outward
side and using the unchanged intermediate digits on the inward
side. This gives the assertion at small fixed $c$. In particular
$$
                       d_{\rm H}(\Gamma,E(u))\asymp u^2.       \tag{3}
$$

[Distribution of these distances](distribution.md) ·
[Opening an interval with a remote ceiling](opening.md) ·
[Strict spectral witnesses outside a small exception](tuning.md)
