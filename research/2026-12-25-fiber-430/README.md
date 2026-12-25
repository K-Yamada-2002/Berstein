# The exact 4.3 fiber has dimension between 0.315 and 0.317

2026-12-25 JST. Baseline main 688bf3a709898625e204203ef38fb0f0be33118f.
This is a structural result about the exact witness fiber, not an interval
inclusion, a spectral gap, or a limitation of all continued-fraction
covering constructions.

Let $t=43/10$ and let $D$ be the left fractional values of all two-sided
classical words with marked Perron height $t$ at index 0 and every height
at most $t$. There is no a priori restriction on the alphabet or
background language in this definition.

**Theorem.**
$$
 0.315 < \dim_H D \le \overline{\dim}_B D < 0.317.
$$
Consequently even unrestricted recombination of left and right arms of
exact $t$ witnesses (ignoring all noncentral heights of the mixed word)
has upper box dimension less than **0.634**. More strongly, the total
length of heights in $[t-r,t+r]$ represented by some pair of arms both
within $r^2$ of respective exact-witness arms is $O(r^{1.049})$.
This does not preclude generating a neighborhood by leaving the exact
fibers before quadratic proximity.

The lower dimension proof also yields an effective full-sublevel
state-count bound stronger than counting the two matched return words
alone. If a finite labeled graph presents a shift $Y$ satisfying
$X_t\subseteq Y\subseteq X_{t+10^{-80}}$, where
$X_x=\{z:H(z)\le x\}$ is the full ternary or classical sublevel shift,
then the graph has at least **77,055,031,642,843,600,504 vertices**.
At error $10^{-40}$ the bound is **486,184,381** vertices. These lower
bounds use the simpler one-ban subsystem with dimension $>0.28$ and
short entrance stems. They do not constrain a useful *proper subset*
of the sublevel or the existing interval verifier.

## 1. Exact outer and inner languages

Write $J=[5/19,19/24]$ and $f_d(x)=1/(d+x)$, with $F_w$ the
composition in word order. $J$ is invariant under the three digits
and their first-digit image intervals are disjoint. Every classical
word of height at most 4.3 is ternary: digits at least five already
exceed this height, and a 4, with all digits at most four, has height
at least $4+2/5>4.3$. A center of digit 1 or 2 has height at most
$2+2\max J<4.3$, so the marked center is 3 and the reflected left
and right arm values satisfy $x+y=13/10$.

For the upper bound, the 137 words in necessary.bans
(necessary.json records the position of a violating 3)
are forbidden in *every* height-$\le4.3$ word. Independent exact
matrix calculation in audit_guards.py verifies each lower bound
using unrestricted exterior tails $[1/4,4/5]$, not the chosen
language or a numerical guard. Enforcing these bans only within
each arm therefore gives a superset of $D$.

For the lower bound, use the 109 words in inner.bans
and fixed stems
    11213222112221122211222112
    12111111122211222112221122211
The same guard audit checks every legal radius-eight window whose center
is 3, with arbitrary $J$ exteriors, by an exhaustive alternating
tree (436 nodes). Accepted upper endpoints are below $4.29999$;
a branch is pruned only if it has a forbidden factor. Any noncentral
3 farther than eight sites from the mark sees such a window wholly
inside one arm. At the remaining near sites both stems fix the
digits; the only possible such 3 is at position -5. Its direct
rational upper bound using both fixed stems and free exteriors is
strictly below $4.29999$. The stems themselves avoid the bans.
All these comparisons are exact.

For the simpler state-count lower bound, use the single ban 131
with stems 1,1. No center 3 is adjacent to the mark, and every
noncentral 3 sees a legal radius-one window wholly inside an arm;
its height is at most $4369/1032<4.3$ (independently enumerated).
This smaller background graph is used only for the effective
state count, not the tight lower dimension.

## 2. Finite exact graph of rational equality

For the original arm values at the mark the relation is
$y=t-3-x$. After reading finite outward prefixes $u,v$ the remaining
tail equation becomes a Möbius relation $y=T(x)$ with integral
matrix $(a,b,c,d)$ up to sign and determinant of absolute value
$n^2=100$, where $n=10$. Store this matrix and each arm's longest
suffix which is a proper prefix of a forbidden word.

Appending a digit on the left composes $T$ with the CF digit map;
on the right it composes on the other side with the inverse digit
map. The two explicit integral updates in fiber.py follow.
An edge is allowed exactly when no banned word is newly completed
and the bilinear equation
$$(cx+d)y-(ax+b)=0$$
has a zero in $J^2$. Its extrema occur on the corners, so this
test uses only four integer expression signs. A deterministic
reading policy chooses the left arm when $|c+2d|<2n$, right
otherwise. All reachable states and edges are computed to exhaustion,
then vertices with no infinite continuation are removed by a sink
queue. Nothing is asserted if a state budget is reached.

No exact pair can be lost by this graph: read its selected next
digit, satisfying the corner test, and follow the deterministic
choice of arm. Conversely every infinite path gives a pair of
infinitely growing nested CF cylinders with central sum $13/10$.
To see simultaneous growth, write $x,y$ for a zero of the current
remaining equation. At the zero the absolute gradient ratio is
$$
 \left|\frac{a-cy}{cx+d}\right|=\frac{n^2}{(cx+d)^2}.
$$
The denominator cannot vanish at a zero because the determinant
is nonzero. Since $x,y\in J$ and the set of matrices is finite,
this ratio is bounded above and away from zero uniformly.
The relation $F_u(x)+F_v(y)=13/10$ shows by differentiation
at the zero that the ratio is $|F_u'(x)|/|F_v'(y)|$.
One growing arm and one permanently bounded arm would contradict
this estimate. At all finite prefixes the remaining equation has a
real zero in $J^2$; both prefix cylinder diameters therefore shrink
to zero, giving an exact sum by compactness. The deterministic
selection also ensures the rectangle cylinders of two distinct
paths first differing in a digit are disjoint.

For the inner graphs the exact height guards above now show that
each infinite path really gives a witness in $D$. The outer graph
uses only necessary bans and gives a covering superset.

An independent implementation uses the bilinear matrix
$$
 H=(0,n,n,3n-p)
$$
of the original relation $n(x+y)=p-3n$, left updates $C_d^TH$
and right updates $HC_d$, where
$C_d=\left(\begin{smallmatrix}0&1\\1&d\end{smallmatrix}\right)$.
Its reading policy tests the gradient at $x=5/7$ instead of $1/2$.
The proof of exhaustion and infinite paths is independent of this
choice: finiteness is verified by exhaustive graph generation.
The code fiber_context_blocks.py and fiber_alt_history.py
uses this separate form representation and suffix automation.

## 3. Exact pressure inequalities

After each successive digit $k$, the corresponding denominator
ratio updates by $r\mapsto1/(k+r)$, and the denominator product
is multiplied by $k+r$. This ratio stays in $J$. Keep six
recent digits on each arm in the graph; reversing these digits
and applying their CF maps to $J$ gives an enclosing interval
for the current ratio even if its earlier history is unknown.
For an upper pressure estimate use the smallest ratio endpoint in
$(k+r)^{-s}$; for a lower estimate use the largest. Raise rational
numbers to integer powers to round the extremal weights outward
on a grid of $10^9$ (binary integer comparisons, never evaluating
noninteger powers as floating point).

On the resulting finite edge matrix $A_s$, add parallel edge weights.
A damped integer vector iteration generates a positive $v$;
only the final strict comparisons $A_s v<v$ (upper) or
$A_s v>v$ (lower) are accepted. The integer output includes the
smallest strict slack and minimum/maximum vector entries.
Both independent implementations check the same inequalities at
the specified powers, with different forms and read policies.
The latter also uses the longer of the suffix context and explicit
digit history when available, which is another exact ratio bound.

| Graph | Base reached | Base live | Distinct forms | History vertices | Strict pressure |
|---|---:|---:|---:|---:|---|
| Outer necessary | 6,413 | 4,878 | 267 | 6,299 | upper at 0.317 |
| Outer independent | 6,593 | 4,949 | 275 | 6,380 | upper at 0.317 |
| Inner guarded | 5,304 | 3,986 | 264 | 5,893 | lower at 0.315 |
| Inner independent | 5,444 | 4,035 | 272 | 5,825 | lower at 0.315 |
| Inner one-ban | 439 | 293 | 215 | 2,421 | lower at 0.28 |

We explain the dimension implications explicitly. Starting with ratio
$1/2$ on each arm, the accumulated product after a word with matrix
$(A,B,C,D')$ is $B/2+D'$. This is between $D'$ and $3D'/2$
and stays comparable to the usual continuant. Include the fixed
stems in the initial product; all subsequent ratio enclosures
still hold since the ratio after a stem lies in $J$.
The absolute CF derivative is
$1/(Cx+D')^2$; consequently the physical cylinder size is comparable
to the reciprocal square of that arm's denominator product.
The finite gradient ratio above makes the two products uniformly
comparable at every path prefix. Thus if the product $E_LE_R$
of both products first exceeds $1/h$, the stopped rectangle has
both sides comparable to $h$ (overshoot at most fourfold).

For upper pressure, the weighted sum of any finite stopping
antichain, weighted by the final vector coordinates, is bounded by
the initial coordinate. Each stopped path's true weight is a
constant times $(E_LE_R)^{-s}$, and is no larger than its computed
outward weight. Hence there are $O(h^{-s})$ stopped rectangles,
and their projections cover the entire fiber at scale $h$.
For lower pressure define a probability transition from each vertex
proportional to its lower weight times its child's vector entry.
Its normalizing denominator exceeds the current vector entry.
Cylinder mass is at most a constant times the true weight,
by telescoping; in particular each stopped path has mass
$O(h^s)$. All stopped rectangles meet the equality line,
have disjoint interiors, and have area comparable to $h^2$.
Only boundedly many can project onto any interval of length $h$,
because then the equality line puts all their rectangles in a square
of side $O(h)$. The projected measure has mass $O(h^s)$ on every
such interval, proving the Hausdorff lower bound.
Strictness implies these unrounded inequalities persist for
powers in a neighborhood (the finite matrices depend continuously
on the power). Hence both dimension bounds are strict, not merely
non-strict inequalities.

The same upper argument holds starting from any stopped rectangle
at scale $r$: the number of subsequent rectangles at scale
$h\le r$ is $O((r/h)^s)$ uniformly, using the same finite vector.
Among scale-$r$ rectangles meeting the equality line, only
boundedly many project near any given such rectangle. If
$u,v\in D$ and $|u-v|\le3r$, cover their two arms by these
paired scale-$r$ rectangles and refine each to scale $h$.
The number of rectangle pairs is
$O(r^{-s}(r/h)^{2s})$; each contributes an interval of
length $O(h)$ to the sum with errors of size at most $h$.
The total length is $O(r^s h^{1-2s})$.
Use $s=0.317,h=r^2$ to obtain $O(r^{1.049})$.
Exact mixing has upper box dimension at most twice the strict
upper dimension bound, hence below 0.634.

## 4. Effective separated-family bound for all finite graphs

The following strengthens the two-return witness-count argument.
It uses the same lower-pressure graph, but all stopping paths count.

Let $K$ be the maximum of 1 and
$(|a|+|c|)/n,(|c|+|d|)/n$ over its live forms. Then at any zero
in $J^2$,
$$
 K^{-2}\le n^2/(cx+d)^2\le K^2:
$$
the upper estimate uses $|a-cy|=n^2/|cx+d|\le nK$,
and the lower follows from $|cx+d|\le nK$.
Let $j_0=\min J$, and put $B=3K/j_0$.
For any full prefix define $Q=C+D'$ and $E=B'/2+D'$
(denote the matrix top-right entry by $B'$ here).
We have $j_0 Q\le Cx+D'\le Q$, $Q/2\le E\le3Q/2$;
so the two denominator products satisfy
$B^{-1}\le E_L/E_R\le B$ at every path prefix.

Let $\gamma>0$ be the minimum gap between first-digit images of $J$,
here exactly $215/4154$. Stop at the first prefix with
$E_LE_R\ge1/h$, where
$$ h=4B\varepsilon/\gamma. $$
Two different stopped paths diverge on a digit of whichever arm
was selected at their common prefix. Its denominator product
satisfies $E_i^2<B/h$, and the absolute derivative of its full
prefix map is at least $1/Q_i^2\ge1/(4E_i^2)$ on $J$.
The two distinct next-digit cylinder values therefore differ by
strictly more than $\gamma h/(4B)=\varepsilon$ on that arm.
The exact sum relation transfers the same separation to their
left tail values if it was the right arm that diverged.
Thus one exact infinite witness extension of each stopped path
gives an $\varepsilon$-separated family without losing any
paths to projection overlap.

Let $E_0$ be the product of the two initial (stem) denominator
products. The pressure probability above gives each stopped path
mass at most $(v_{\max}/v_{\min})(E_0h)^s$, where the ratio is a
conservative bound independent of its root coordinate. Since their
total mass is one, there are at least
$$
 \frac{v_{\min}}{v_{\max}} (E_0h)^{-s}
$$
distinct separated witnesses. This lower bound is effective even
at finite errors: compute its floor by integer powers and binary
search in effective_states.py.
All chosen path lengths are finite since each digit multiplies
one denominator product by a factor at least $1+j_0$.
For any finite labeled graph containing $X_t$ and contained in
$X_{t+\varepsilon}$, two such witnesses cannot share the vertex
immediately after their marked 3. Otherwise splice the larger left
arm to the larger right arm at that vertex; its marked height
exceeds $t+\varepsilon$, a contradiction. So the separated witness
count is a necessary vertex count for *any* such graph.

For the one-ban graph, $K=24/5,B=1368/25,E_0=9/4,s=7/25$,
and the exact vector entry ratio is in fiber-effective-S.json.
At $10^{-80}$ this gives 77,055,031,642,843,600,504 vertices;
at $10^{-40}$ it gives 486,184,381 vertices. The tighter inner
graph has a larger fixed stem cost, so its finite numerical
count at $10^{-80}$ is smaller despite its better asymptotic
exponent. Both are recorded, with their distinct valid conditions.
No claim is made about an individual safe proper subset.

## Replay

Python 3.10+, standard library only. Run inside this directory:

~~~
python -B audit_guards.py | diff -u audit-guards.json -
python -B fiber.py 43/10 necessary.bans '' '' 6 1 300000 .317 | diff -u fiber-final-upper.json -
python -B fiber.py 43/10 inner.bans 11213222112221122211222112 12111111122211222112221122211 6 0 300000 .315 | diff -u fiber-final-lower.json -
python -B fiber_alt_history.py 43/10 necessary.bans '' '' 6 1 300000 .317 | diff -u alt-43-10-upper.json -
python -B fiber_alt_history.py 43/10 inner.bans 11213222112221122211222112 12111111122211222112221122211 6 0 300000 .315 | diff -u alt-43-10-lower.json -
python -B fiber.py 43/10 oneban.txt 1 1 6 0 300000 .28 | diff -u fiber-final-lowS.json -
python -B effective_states.py fiber-final-lower.json 40 80 120 | diff -u fiber-effective-states.json -
python -B effective_states.py fiber-final-lowS.json 20 40 80 120 | diff -u fiber-effective-S.json -
~~~

The arithmetic replay is separate from the proof of the finite-to-infinite
dimension and splicing statements above. No formalization in Lean.
The interval registry, upstream pin, and figures are unchanged.
