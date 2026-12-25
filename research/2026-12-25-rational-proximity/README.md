# Lipschitz robustness of the finite rational equality fiber at 4.3

2026-12-25 JST. This is a structural theorem about approximate central
height, not a statement of a spectral gap or a new interval.

Let $K$ consist of fractional tails with digits 1,2,3 avoiding the
137 necessary words in the separate exact 4.3 fiber audit. Define
$$
 G=\{(x,y)\in K^2:x+y=13/10\}.
$$
Here $G$ is an **outer** equality fiber; it does not impose the
noncentral height constraints crossing the marked digit.

**Proposition.** For all $x,y\in K$ with $|x+y-13/10|\le r$, there are
$(x_0,y_0)\in G$ such that
$$
 \max(|x-x_0|,|y-y_0|)\le C r,
 \qquad C=246009706315776/31787<7.74\cdot10^9.
$$
In particular, for $0<r<1/169869680$, every actual classical witness
of global height $\le4.3+r$ with marked local height in $[4.3-r,4.3+r]$
has its left and right fractional tails in an $O(r)$ neighborhood
of the respective projections of $G$. By the independently verified
strict upper box dimension $<0.317$ of those projections, the set of
possible left fractional tails has length $O(r^{0.683})$ and is
covered by $O(r^{-0.317})$ intervals of length $O(r)$. Similarly the
set of possible joint arm pairs has $O(r^{-0.317})$ squares of side
$O(r)$ as a cover. A finite constant this large is relevant asymptotically,
not necessarily useful at a practical mesh size.

This explains concentration of all near-rational witnesses near a
thin exact **arm-pair** set. It does not constrain the projection
onto the height axis to have small length: the image can still cover
the entire $[4.3-r,4.3+r]$. Nor does it imply proximity to a genuine
height-$4.3$ global witness, because $G$ is an outer fiber.

## General finite-graph principle and bound

Use the original finite rational equality graph from the exact
4.3 fiber audit, including the transient states normally discarded.
For fractional CF maps $F_u,F_v$ with bottom rows $(c_u,d_u),(c_v,d_v)$,
the exact equality after reading prefixes $u,v$ is
$$
 F_u(X)+F_v(Y)=s,\qquad s=13/10.
$$
Its integral bilinear polynomial, up to a sign, is
$$
 P_{u,v}(X,Y)=n\,(c_uX+d_u)(c_vY+d_v)\,
               (F_u(X)+F_v(Y)-s),\quad n=10.
$$
The matrix of the remaining Möbius relation is the one used in
fiber.py; it has determinant of magnitude $n^2$ and yields precisely
this numerator. The equality and sign convention hold at the empty
prefixes and follow for further digits by multiplying the residual by
the positive denominator of the newly read CF digit map (and possibly
a sign). There is no division or normalization except a common sign.

Let $J=[j_0,j_1]=[5/19,19/24]$. Actual remaining tails lie in $J$.
At a feasible state, choose the next arm by the same deterministic
policy as the equality graph. An actual pair in $K^2$ cannot fail a
language edge. If its chosen digit fails the corner equality test, the
new polynomial has the same strict sign throughout $J^2$ (the extrema
of a bilinear function are at the four corners), and its absolute
value is at least the positive rational number $m$ given by the
smallest absolute corner value of that infeasible child.

Write the denominator product of the prefixes as $Q=d_ud_v$.
Each additional digit $k$ multiplies $Q$ by $k+c/d$ on the arm that
was extended, with $0\le c/d\le1$, hence at most $k+1$.
At a failed child, using $x+y-s$ as the actual residual of the
original pair, the polynomial identity gives
$$
 m\le |P_{u,v}(X,Y)|\le n r(1+j_1)^2 Q.
$$

The graph is finite. Its dead vertices (those with no infinite
continuation) form a DAG; no edge leads from a dead vertex to a live
one. At each dead vertex, compute in reverse topological order a
rational bound $R_i$ on the product of the $k+1$ factors until a failed
equation edge, divided by the exact failed residual margin. Direct
failed children contribute $(k+1)/m$; live-to-dead and dead-to-dead
edges with target $j$ contribute $(k+1)R_j$. Maximize over all such
paths, including direct failure at a live vertex. The maximum over
live vertices is $R$. Language-failing paths are omitted because our
pair avoids the language bans. If a dead vertex has no failed equation
path at all its bound is zero, and it cannot be followed to an actual
equation failure.

If the approximate pair follows the equality graph infinitely, the
balanced finite graph proof from the fiber audit shows that both
prefixes grow indefinitely and the actual pair has exact sum $s$.
Otherwise take its last live state before failure. (The root is live.)
The preceding inequalities imply
$$
 1\le n r(1+j_1)^2 R Q_{\rm live}.
$$

At any live state, the finite integral matrix $(a,b,c,d)$ obeys
$|c|+|d|\le nK$, $|a|+|c|\le nK$, where the audited $K=26/5$.
At an exact zero pair $(X,Y)\in J^2$ of the remaining equation,
$(cX+d)(a-cY)$ has absolute value $n^2$ by determinant identity.
Neither factor can have absolute value more than $nK$,
so $n/K\le |cX+d|\le nK$. The ratio of the square roots of the
absolute prefix derivatives lies between $1/K$ and $K$.
Since $d_u\le c_uX+d_u\le2d_u$ and analogously on the right,
$1/(2K)\le d_u/d_v\le2K$. Thus both prefix cylinders have diameter
at most $2K|J|/Q_{\rm live}$.

A live state has an infinite extension in the exact graph, corresponding
to a point of $G$ with the same two prefixes. Both coordinates of this
point lie in the same cylinders as the approximate pair, so the
distance is at most
$$
 2K|J|n(1+j_1)^2 R r.
$$
This proves the general principle for any finite balanced rational
equality graph, with the corresponding $J,n,K,R$. Strictly finite
state size and exact nonzero corner margins are essential; a comparable
statement need not hold for arbitrary irrational marked heights.

## Exact audit and consequence

The independently constructed equality graph has 6,413 reachable
states, 4,878 live, 1,535 dead; maximum dead rank 20.
All 9,407 tested infeasible children have exact residual margin
at least 5/228. The finite DAG bound is
$R=73383542784/1673$ and gives the stated $C$.
A separate guard pass recomputes the largest violating lower excess
for each of the 137 bans, using free ternary tails $[1/4,4/5]$.
Their minimum is $1/169869680$, so every word of global height below
$4.3+1/169869680$ avoids all these bans (and is ternary).

The upper pressure of the 4.3 fiber audit concerns precisely the
left projection of $G$, not just the subset satisfying additional
global height constraints. Since the exact right coordinate is
$s-x$, the joint set $G$ and both projections have the same box
dimension. The $O(r)$ neighborhood of a cover by $O(r^{-0.317})$
intervals/squares of diameter $r$ has the claimed total length
bound for each projection. No lower-pressure hypothesis is used.

Replay from this directory using the necessary.bans from the
separate fiber audit:
```sh
python3 proximity.py ../2026-12-25-fiber-430/necessary.bans | diff -u receipt.json -
```
Adjust the path if the two notes are installed at different directory
names; the input sha256 is recorded below. All arithmetic that proves
the bounds is exact rational or integer; the printed float is merely
a reader convenience.
4d46d89a08559396969d9bcca7104828933d392b12bf02b6ffd0ca08caac1471  public-fiber-430/necessary.bans
