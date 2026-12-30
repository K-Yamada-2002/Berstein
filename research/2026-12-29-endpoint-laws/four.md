# Both sides of the four largest gaps above 4.1

Let $(a,b)$ be any of the four intervals of
[the gap calculation](../2026-12-28-largest/README.md), with the
same ranks. The exponents $s=d(a)=d(b)$ can differ between
gaps. Write $B,Z$ for the constants of (2) in [the left law](profiles.md)
at $a$. The equality of dimensions follows directly from
$X_t=X_a$ for $a\le t<b$ and continuity at $b$.

We prove that all four are also full complementary intervals
of $S$, and the laws (11),(14) apply on the left of $a$.
On the right of $b$ the corresponding laws hold for the
increment $d(b+r)-d(b)$ and derivative $d'(b+r\,\cdot)$,
with the following changes.

* Use the two **minimizing** arms of each oriented right
  endpoint word with the surrounding periodic tails. Their
  precise allowed sets are defined below. Take their distances
  **above** the minimum. Linearization at a minimum reverses
  the sign in the numerator of the coordinate in (9).
* Use the full positive quadrant, omitting the angle conditions
  in (10),(13). Use $b^{-2s}/(BZ)$ as the prefactor, with $B,Z$
  still taken at $a$. There are two orientations, giving equal
  contributions.

All eight laws have a common log period for their two arms.
For the first left endpoint use $2\log((321+\sqrt{103037})/2)$,
and for every other endpoint use
$$
                      2\log(2665+12\sqrt{49321}).
$$
These are periods, with no claim of minimality or of a
nonconstant scalar coefficient. The case of incommensurable
periods in [the arithmetic result](frequencies.md) does not
apply to these eight points.

## Finite checks and the graph on the gap

The [small extra test](examples.py) uses the
[recorded gap proof](../2026-12-28-largest/order.py).
For each orientation up to reversal there is just one
surviving prefix row with equality on each side.
The greedy bound there is a sum of independent extremal
bounds, with unique equality in each arm. All other rows
assigned the same side are strict, while rows assigned the
other side cannot contain this endpoint. The radius search
does not omit a prefix of a centered global maximum. Thus
there is a single maximizing word up to reversal at each
of the eight endpoints. Both orientations occur and are
distinct by the displayed arms. For the seven nonperiodic
words the upper bounds off the center and at junctions to
constant 2 are strictly below $a$ by
[the endpoint tests](../2026-12-28-largest/ends.py).
Both periodic tails are rotations of `313121313111`.

Choose $a<c<\min(b,4.52173)$ and a large $k$ with
$c+e_k<\min(b,4.52173)$ in
[the finite graph construction](../2026-12-28-components/interpolation.md#1-the-finite-graphs).
Here $e_k$ bounds the variation of a site's height on its
radius-$k$ window. Use $Y=A(c,k)$ with vertices on
$[-k,k-1]$, and call an edge good if its window has minimum
central height at most $c$, bad otherwise. The bilateral
shift of good edges is **exactly** $X_a$ by the gap.
Its principal component $P$ containing the all-2 loop is
primitive and carries dimension $s$ by the
[component bound](../2026-12-28-components/interpolation.md).
This identifies (2) by the same construction. In particular
a cyclic path made of good edges through a vertex of $P$
stays in $P$.

For each nonperiodic left endpoint word the two junction
checks let us follow a long central segment and then pad
in both directions with 2s while keeping all the edges good.
At the central edge use convergence to $a<c$, and away from it
use the radius-14 tests. The radius-14 test on noncentral
windows in the isolated word applies also where the segment
has not changed. The checks joining to 2s cover the remaining
windows, when the ends are sufficiently far from the mark.
Thus the maximizing word is in $P$ by taking a limit.

For the first left endpoint pad `31312121` repeated $n$ times
by all 2s. In the pure period only phases 0 and 2 are maximal
by the eight upper-right entries in [examples.json](examples.json).
At either such phase the first change to the left replaces a
1 by 2 after an even number of digits, decreasing the left
fraction. To the right it replaces a 3 by 2 after an odd
number, decreasing the right fraction. The remaining windows
are covered by the 88 radius-14 checks with $n=10$ for all
$n\ge10$, by periodicity away from the junctions. This shows
membership in $P$ here too. At this endpoint (4) uses both
neighbors in the ordered list of shifts congruent to 0 or
2 modulo 8, taking 0 as the reference phase before shifting
to the chosen mark.

Consequently $a\in S$, since the support of (2) contains a
marked position of height $a$ and
[the exact test](../2026-12-28-ceiling/comparison.md#3-exact-positivity)
gives $d(a-r)<d(a)$ for every small $r>0$. This proves the
left laws. In each oriented right endpoint word, every edge
except the central one is good. Each tail cycle is in $P$.
Indeed its one-sided connection to or from constant 2 follows
from the same junction check. For the other direction note
that the reverse of the common cycle is a rotation of itself
and $Y$ is invariant under reversal. The central edge is bad,
since $c+e_k<b$.

## Isolation of a bad edge

Every word in $X_b$ is either in $X_a$ or a translate of
one of the two oriented right endpoint words. To prove this
even for a putative unattained supremum, first observe the
following localization. For a word in $X_{b+\epsilon}$ with
a marked height tending to $b$ as $\epsilon\downarrow0$,
the two arms begin as in one of the two right endpoint
orientations, for any fixed prescribed prefix length. This
is compactness and uniqueness. All its digits satisfy the
finite factor exclusions used for the greedy calculation
as long as $\epsilon$ is small, since the exclusion test used
an upper limit **strictly greater** than $b$. Thus with the
prefix through the radius used in the greedy test, each arm
is at least its corresponding value at $b$, regardless of
other positions. In particular the marked height is at
least $b$. Applied within $X_b$ this forces attainment if the
supremum exceeds $a$, by the gap. This proves the assertion.

In $X_{b+r}$ a bad edge has central height greater than $c$.
As $r\downarrow0$ all such positions are uniformly close to the
two oriented words. Otherwise take a bilateral limit and use
the preceding classification with $c>a$ and the strict
noncentral bounds. The same greedy argument gives the useful
coordinate estimate
$$
     x\ge x_*,\quad y\ge y_*,\qquad
                (x-x_*)+(y-y_*)\le r,                         \tag{20}
$$
with $(x_*,y_*)$ the two arms of the corresponding witness.
Thus both arms are prescribed through scales comparable to
$r$, as in (6), and distinct bad edges have separation at
least $c_0\log(1/r)$ for a fixed $c_0>0$. Indeed on a central
block of that radius the digits agree with the witness even
through the $k$-windows, all noncentral edges being good.

## One insertion in a closed word

Fix one orientation. Follow the right endpoint word in the
overlap graph, with all edges available. Take two vertices
$i,j$ on the respective tail cycles, far enough before and
after the bad edge. The intervening segment $D$ has edge
labels the central digits of its windows. Its length $m$
is fixed sufficiently large for a second path $C$ **of the
same length** from $i$ to $j$ in $P$, and includes the
whole greedy prefix around the mark. Use boundaries in
the tail cycles and increase $m$ by whole periods if needed
for primitivity. There is a bijection at a fixed marked site
between

1. cyclic paths of length $n$ with segment $D$ at the
   prescribed indices and all remaining edges good, and
2. cyclic paths in $X_a$ with $C$ at those indices.

Keep the return path $R$ from $j$ to $i$ unchanged. It is in
$P$, since its vertices can be reached from $j$ and can reach
$i$. The bijection uses overlap vertices and thus also works
on cyclic digit words with a specified origin. The height at
the bad edge in the first path is the global maximum, at least
$b$, by the gap. Every other site has height at most $c+e_k<b$.
The same argument applies to both infinite exterior paths
chosen in $P$ at these boundary vertices. At the reference
word itself the bad edge has height $b$, so its left and
right arms are the **separate minima** over these choices.
They define the arm sets and measures used in the right
law. Sufficiently long prefixes are fixed by $D$ and the
boundary states. The tails can be chosen independently and
all the resulting edges except this one are good. There is
no use of a good central edge in $D$.

Let $M_W$ be the product of digit matrices
$\left(\begin{smallmatrix}0&1\\1&d\end{smallmatrix}\right)$
in word order. Write
$$
                 J_W(x,y)=(x,1)M_W(y,1)^{\mathsf T}.
$$
Here $x$ reads outward immediately before the segment,
$y$ reads outward starting at the **first digit after** it.
For nonempty $W$ these quantities are positive on the
bounded arm ranges. On the cylinder of $C$, formula (2) is
$$
        Z^{-1}J_C(x,y)^{-2s}\,dm(x)\,dm(y),                   \tag{21}
$$
where $x\in D_i^-$ and $y\in F_{e_j}(D_j^+)$. Indeed use the
first site of $C$ as center and map $y$ by all letters of
$C$ after the first. The Hausdorff Jacobian precisely clears
the denominator in the height factor.

When going from $CR$ to $DR$, the ratio of periodic weights
at $s$ is
$$
    \left(\frac{J_C(x,y)}{J_D(x,y)}\right)^{2s}
                         (1+O(e^{-c_1 n})),                  \tag{22}
$$
where the exterior values can be evaluated on $CR$.
In fact the periodic weight of $W$ is the inverse $2s$ power
of the leading eigenvalue of $M_W$, by the fixed point and
derivative formula. For long positive products that eigenvalue
is the trace up to exponentially small relative error by
the determinant and exponential continuant growth. Also
$M_R/Q_R$ differs by $O(Q_R^{-2})$ from
$(y,1)^{\mathsf T}(x,1)$, using the two convergents of $R$
and the reversed word, with $Q_R$ the continuant. Take traces
after multiplication by the fixed matrices.

Multiply (21) by (22) without its error term. Let $D=UeV$
with $e$ the digit at the mark. In the centered arms
$X=F_{U^{\rm rev}}(x), Y=F_V(y)$ it becomes
$$
             Z^{-1}(e+X+Y)^{-2s}\,dm(X)\,dm(Y).               \tag{23}
$$
Use symmetry of each digit matrix and the two Hausdorff
Jacobians. Thus the original normalization $Z$ applies even
though the mark is a forbidden edge in $Y$ (the graph).
For either orientation the minimizing arms in (23) lie on
the chosen cycles after finite heads, and the normalization
(9) applies. Enlarging the fixed segment by whole periods
prescribes only a longer prefix at each minimum, so leaves
the local arm sets unchanged.

## Right increment and density

Take $T>0$ fixed and replace $r$ in (20) by $Tr$. Choose
$n=\lfloor r^{-\epsilon}\rfloor$, with $\epsilon$ sufficiently
small. The measure $B(x)\nu(dx)$ on $(b,b+Tr]$ can be approximated by
[the periodic measure $P_n^*$](../2026-12-28-ceiling/two.md)
with exponentially small interval errors. We detail the
reduction of this finite sum. The notation $B(x)$ here
refers to the equilibrium exponent at ceiling $x$.
Since $d$ is Hölder, $d(b+Tr)-s=O(r^\alpha)$ for some
$\alpha>0$. Use $\epsilon<\alpha/2$ so the weights can be
evaluated at $s$ with relative error $O(nr^\alpha)$.
The following estimates are for this frozen weight, before
the factor $1/n$ in $P_n^*$.

* For one specified bad position its total weight in
  $X_{b+Tr}$ is $O(r^{2s})$. Indeed stop the prescribed
  prefixes in (20) and sum all other digits in one free
  segment, rotating the word. Each sum over free segments
  is bounded for lengths $\le n$ by the
  [uniform word bound](../2026-12-28-absolutely/words.md)
  at $b+Tr$, since changing exponent to $s$ costs at most
  $\exp(O(nr^\alpha))$. The weight on each fixed segment
  is at most its continuant to the power $-2s$, by the
  product bound, including the two outward prefixes.
* For two specified bad positions the bound improves to
  $O(r^{2s+\xi_0})$ for some $\xi_0>0$ independent of
  $\epsilon$. Rotate and take the shorter separation $j$.
  It is at least $c_0\log(1/r)$ by (20). Apply exactly the
  overlapping-prefix bound of (6), now on a cycle, with
  the first two prefixes and the second forward prefix.
  Their union fits on a segment of length at most
  $n/2+O(\log(1/r))$. This costs an extra factor
  $O(2^{-sj}+r^s)$, summing the bounded number of free
  segments by the preceding argument.

Take $\epsilon<\xi_0/2$ as well. Thus after the factor $1/n$
and normalization by $r^{-2s}$, paths with two or more bad
sites have total mass $O(nr^{\xi_0})$, and the weight
replacement has a power error. Every remaining path contributing
to $(b,b+Tr]$ has exactly one bad site. Periodic equality
at $b$ is impossible by uniqueness and the strict off-center
bound. Count the bad site at zero and drop $1/n$ by rotation.
For each orientation its segment $D$ is prescribed for all
small $r$, so use the bijection above.

We can now replace the sum on $CR$ by the law (21). For
interval tests through the marked height, the error is
exponentially small in $n$ before scaling. Indeed the
overlap cylinder and $n/4$ exterior letters in either direction
are within a block of length at most $n/2+O(1)$. Use
[periodic convergence](../2026-12-28-periods/README.md)
at $a$, and evaluate (22) and the marked height after
insertion with these truncated exteriors. Truncation has
exponentially small error, and any threshold band of this
width has exponentially small mass by regularity in one
variable in (21), the derivatives of the fixed digit maps
being bounded away from zero. Both periodic upper and lower
tests follow by enlarging the band. After (22) the result
is the sum of the laws (23). This last comparison also
holds after convolution in the coordinate $(h-b)/r$ at
any frequency $R\le r^{-K}$ with $K$ fixed, by integration
by parts with a polynomial factor. The other errors were
in total mass or total variation.

Finally $B(b)=B(a)$ by continuity and constancy along the
gap and $B(x)$ is Hölder, so one may divide by $B=B(a)$.
Using the two minimizing corners of (23), with no winner
comparisons, gives the right version of (11). Its coefficient
is bounded above and below by positive constants by regularity.
In particular $b\in S$. For (14), the arm laws of (23) are
fixed images of arm measures in $P$. The smoothing argument
[(15)–(19)](densities.md) applies at threshold $a$ to those
measures, since the two fixed inserted parts are smooth digit
maps. Use the comparison just proved in place of (18) and
the same global modulus at high frequency. This proves both
right laws.
