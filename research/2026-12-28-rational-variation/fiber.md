# Recovering the whole marked fiber

Use [the notation in the statement](README.md),
$J=[5/19,19/24]$, $F_d(t)=1/(d+t)$ and $F_u$ the composition
in word order. The continuant scale is $\ell_u=Q_u^{-2}$.
On $[0,1]$ we have $\ell_u/4\le |F_u'|\le\ell_u$.
The three images of $J$ are separated inside $J$. Digits
$\ge5$ force height $>5$ and a 4 among digits at most four
forces height $\ge4.4$. Digits 1 and 2 at a ternary mark
give height below 4.

## 1. Exact guards

Use the [137 necessary words](../2026-12-25-fiber-430/necessary.bans)
and [109 inner words](../2026-12-25-fiber-430/inner.bans) in
their **separate** roles. The [chart check](chart.py) replays
[the guard test](../2026-12-25-fiber-430/audit_guards.py).
The [second check](crosscheck.py) recomputes the two facts as follows.

* For each necessary word a site has height strictly above
  $q$ for all exterior tails in $[1/4,4/5]$. The smallest
  certified excess in the first check is $1/169869680$.
* At a 3 whose radius-eight window avoids the inner words,
  the height is strictly below $4.29999$ with arbitrary
  tails from $J$. The second check grows both sides by one
  letter at a time. At each step it discards a window if
  it contains a banned word or if its free upper endpoint
  is already strictly below the cap. No window survives
  through radius eight.

Both lists are reversal invariant. At first impose only the
necessary bans on each arm and the exact sum $x+y=13/10$.
The [paired equation graph](../2026-12-25-fiber-430/README.md#2-finite-exact-graph-of-rational-equality)
stores the residual equation $y=T(x)$ in outward coordinates
after prefixes $u,v$,
$$
 T=F_v^{-1}\circ(13/10-\cdot)\circ F_u,\qquad
 T=\begin{pmatrix}a&b\\c&d\end{pmatrix},\quad |ad-bc|=100.
$$
It reads left when $|c+2d|<20$, right otherwise. The suffixes
needed for the necessary bans are part of the state. The
second implementation uses directly the integer coefficients
of $(cx+d)y-(ax+b)$, up to sign. Keep a legal digit if the
new bilinear equation admits a zero in $J^2$, using all four
corners. Delete vertices without infinite continuation.

There are 6,413 reachable states of which 4,878 survive.
The finite gradient bounds at any live vertex give
$$
 |a|+|c|,\ |c|+|d|\le 52,\qquad
 \frac{1}{2K_0}\le Q_u/Q_v\le2K_0,\quad K_0=26/5.
$$
Indeed at a zero the two partial derivatives have product
of magnitude 100, so their ratio is bounded in absolute
value between $K_0^{-2}$ and $K_0^2$. This ratio in one
order is $|F_u'|/|F_v'|$. The continuant assertion follows.
Thus both lengths grow along every infinite path. Nested
cylinders with a zero at every finite step give the exact
sum, and the deterministic reading rule recovers every
possible pair. This proves exactness for the outer equation.

Now every live path avoids all **inner** words on either
output. The first check tests all 218 word and arm choices
by following matching digits and allowing intervening steps
on the other side. The second traverses the product of
the live graph with both inner suffix automata from the
root. All 4,986 reachable states have all required transitions.

Read exactly 24 edges from the root. All 106 resulting paths
have at least ten digits on each side. For each noncentral
3 at distance at most eight from the mark, bound its two
fractions on these prefixes with free tails from $J$.
There are 32 paths with some such lower endpoint above $q$
by at least $210741268/13896982715$. The other 74 pass all
the strict upper tests, even mixing the 74 left with the
74 right choices. The largest upper endpoint in any of these
5,476 tests is $14448734418/3362569985<4.29999$.
Every farther 3 sees a complete radius-eight window in just
one arm. This proves exactness for $D_q$ after the 74 entrances,
including all noncentral guards and the mixed-arm assertion.

The [outer proximity theorem](../2026-12-25-rational-proximity/README.md)
gives an outer exact pair within $C r$ in both arms,
$C=246009706315776/31787$, for all sufficiently small $r$
as in the statement. Across a first different digit before
the 24-step cut there is a fixed positive separation by
the one-digit gaps and the derivative bound. Thus the
approximate and exact pair share these prefixes for small $r$.
The 32 rejected entrances violate $H\le q+r$ there by the
fixed lower bounds. The nearby pair therefore belongs to $D_q$.
This also proves proximity with the same constant for
sufficiently small $r$.

## 2. Synchronous representation

Pruning states with no incoming edge repeatedly stabilizes
after 23 steps at a single strongly connected graph with
4,786 states, 6,026 edges and period two. All entrances
above are in this graph at their cut. From any state
there are at most three consecutive outputs on a single
arm. Advance the entrances through any initial right-only
steps, leaving 81 distinct paths. Collapse each next left
step and all ensuing right steps up to the next vertex
reading left. This gives a primitive graph with 2,430 states
and 3,898 edges, labelled by one left digit and between
zero and three right digits.

For a prescribed start and one, two, three or four future
left digits, the summed excesses of possible first edges
over one for nonempty choices are 897, 290, 27, 0. For
a state $i$ and possible four-letter left word $abcd$,
retain the decoration $(i,abcd)$. Write $j$ for the next
state of its unique first edge. Exactly the decorated states
$(j,bcde)$ that exist are its possible successors. Any
continuation from such a state realizes the required suffix.
All paths now read their left digits and emit the uniquely
specified right output. This graph has 10,696 states and
16,727 edges. Two-direction reachability and the gcd of
edge distance differences verify primitivity.

Use the slightly larger ambient interval $I=[0.26,0.80]$
for this graph. Its one-letter images are disjoint in
its interior. Translate $F_{abcd}(I)$ by a distinct integer
$i$ for each undecorated state. On each resulting interval set
$$
             \mathscr T(i+x)=j+1/x-a .
$$
The image is precisely $j+F_{bcd}(I)$ and meets just the
permitted successor intervals, containing them in its
interior. The derivative magnitude is at least $0.80^{-2}>1$.
This gives an expanding Markov map whose survivor set
codes the decorated graph. The fractional projection in
each decorated state has bounded distortion and disjoint
subcylinders. Thus all states have the same Hausdorff
dimension and the Gibbs probabilities at pressure zero
give mass comparable to $\ell_u^\delta$ on paths emitting
$u$ on the left. Here the zero is indeed $\delta$, since
$D_q$ projects to a finite union of Möbius images of
these sets and the other coordinate is $13/10-x$.

For clarity, stop at the first left scale $\le r$. Each
cylinder interval has length comparable to $r$ and disjoint
interior from the others at the same start, by Markov
separation. The stop cylinders form a partition and each
has mass comparable to $r^\delta$. A ball of radius $r$
meets boundedly many and contains one at scale $c r$
if centered on the set, for fixed small $c>0$. This proves
Ahlfors regularity. Finite unions and the entry maps
preserve it, by adding the finitely many measures.
There are $\asymp r^{-\delta}$ stopped paths. Any fixed
band $\ell_u\asymp r$ has $O(r^{-\delta})$ paths by the
finite number of steps possible in that band. All counts
allow the full decorations. The finite common margin,
joint regularity and proximity hold for the actual
classical marked set.
