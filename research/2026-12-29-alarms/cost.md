# Dimension lost by limiting the two observed segments

Use the [nine-edge locations](../2026-12-29-thresholds/plateau.md)
and the [notation of the statement](README.md).
A path in this argument specifies its ordinary vertices as well as
its digits. The choice of which of the extra 127 locations to test is
fixed, the same on all translates. A test may reject any set of the
observed paths, even when one or both segments are infinite. It acts
independently at each location. No shift of the observation window,
extra memory or communication between tests is allowed. The admissible
set consists of **all** paths passing the tests. We optimize the
Hausdorff dimension of the fractional arms it supplies. If one asks
only for closed shift spaces defined by such tests, the bounds are
unchanged. The constructions attaining the bounds below use finitely
many edges to make every decision. All upper bounds apply in either
choice of direction for the arm.

## Geometry of an isolated occurrence

In the ordinary graph there are just two nine-edge paths capable of
exceeding $U=4.31181$. They start at states 20 and 33, with digits
`121311231` and `211312112`, respectively. Their two extreme arms in
outward order are
$$
 A=121123\,\overline{1323},\qquad B=11231\,\overline{3231}
$$
in one order or the other. The maximum $H=3+[0;A]+[0;B]$ can be
attained at an occurrence with **no other** location from the whole
list of 149. Each of these paths has periodic ends in the component
of the all-2 loop avoiding all locations. The checks in
[sites.py](sites.py) use the [earlier digit comparison](../2026-12-29-thresholds/positions.py).
To maximize the arm after fixing some digits, greedily read in
alternating order, keeping *all* remaining states at each step.
Eventually a set of states and parity repeat. Equal values are
compared as infinite digit strings. Disjoint rational bounds give
the strict inequalities. The listed bridges in [sites.json](sites.json)
run between the two periodic parts and include the mark. The mark
index refers to the 3, starting at 0. A detected occurrence ends
five edges later. The loops are verified in both directions by
reading the left period in reverse as a forward word and the right
period in its usual order.

For any finite digit word $u$, let $\ell(u)$ be the inverse square
of its last continuant, with $\ell(\varnothing)=1$. This number
is invariant under reversal. On $[0,1]$ the absolute derivative
of the prefix map lies in $[\ell(u)/4,\ell(u)]$. In particular
$\ell(uv)\asymp\ell(u)\ell(v)$ with absolute constants and
$\ell(u)$ decreases exponentially, uniformly with the length up
to a fixed factor. Use the invariant interval $J=[1/4,4/5]$.
The three one-digit images are separated by fixed positive gaps.
A first difference after $u$ gives values separated by
$\asymp\ell(u)$. These facts give the same comparisons for reversed
paths. Both extreme arms have scale comparable to $\tau^k$ on
their first $k$ digits. Indeed the four-digit matrices have
determinant 1 and trace 38, with larger eigenvalue $19+6\sqrt{10}$,
and $(19+6\sqrt{10})^{-1/2}=\tau$.

Write $L=\log(1/\epsilon)/\log(1/\tau)$. On either of the
two special paths, the two differences from the respective arm
maxima are nonnegative. To exceed $H-\epsilon$ the digits must
coincide with the corresponding extreme sequence on both sides,
at least $\lfloor L\rfloor-C$ additional edges on each side of the
nine. Conversely coincidence for $\lceil L\rceil+C$ additional
edges on both sides suffices, for one fixed large $C$.
These lengths refer to digits. A prescribed digit word has at
most 34 possible paths, by determinism, and in an existence
argument we can use the particular path realizing the isolated
occurrence. No double 2 occurs anywhere on either isolated sequence.

## A cylinder estimate on the ordinary graph

We include details to keep constants independent of long words.
The graph has 34 vertices, 87 edges and an all-2 loop at 16.
There are paths of length 4 to 16 from every vertex and of length
7 from 16 to all vertices. Hence connections can be made at every
sufficiently large fixed length. For the unique $d$ with pressure
zero, putting $a(u)=\ell(u)^d$ gives
$$
      Z_k=\sum_{|u|=k} a(u)\asymp 1,
      \qquad Z_k(i,j)\asymp 1 \quad(k\ge k_0).
      \tag{1}
$$
Here the sums are over paths, with specified endpoints in the
second estimate. To see this, $\log Z_k$ is subadditive since the
continuant of a concatenation is at least the product. Insert
a connecting path of fixed length for the reverse inequality up
to a constant, and remove the length offset by subadditivity.
The logarithm thus differs from $k$ times the pressure by a
bounded amount. Exponential upper and lower estimates on the
contractions give strict decrease and continuity of pressure as
a function of the exponent. The endpoint estimate follows by
attaching fixed-length connectors on the outside. The sign tests
of [size.py](size.py) locate the zero.

For both directions of reading, one can take a probability on
infinite paths giving each initial path mass $\asymp a(u)$.
Take any cylinder limit of the normalized length-$k$ sums, using
(1) after the prescribed prefix. The same argument with specified
initial vertex works. All conditional estimates after arbitrary
fixed admissible prefixes have the same constants up to fixed
factors, for possible extensions. For a prescribed path at a
specified offset the upper bound is $C a(u)$ by (1), and the
lower bound is $c a(u)$ if there is room for a connector.
The same upper bound holds on length-$k$ paths with mass
proportional to $a$, with both endpoints fixed and $k\ge k_0$.
Digit prescriptions cost at most a factor 34. At scale $r$ stop
when $\ell$ is first $\le r$. The scales at stopping are comparable
to $r$, consecutive continuants having ratio at most 4.
Distinct stopped digit cylinders are separated by at least $cr$,
and have bounded multiplicity as paths. This proves the measure
bound $O(r^d)$ on every interval of length $r$, and the cover by
$O(r^{-d})$ intervals, giving the claimed dimension $d$.
It also gives a local cover by $O((R/r)^d)$ for $r\le R$,
by first stopping at $R$ and using (1) inside each cylinder.

## Avoidance of a pattern

If a path $P$ of length $k$ and weight $p=a(P)$ is omitted,
the total weight of avoiding paths of length $N$ is at most
$$
                         C\exp(-cNp).                         \tag{2}
$$
Indeed, in a block of length $\lceil A/p\rceil$,
conditionally on any entering prefix, count occurrences fitting
in the block after room for a connector. The length can accommodate
at least $c/p$ starting positions as $kp$ is bounded. For fixed large
$A$ the conditional mean is bounded above and below by positive
constants. Two starts at distance $j<k$ have probability at most
$Cp\exp(-c j)$, since the overlap forces $j$ more edges. At distance
at least $k$ the bound is $Cp^2$, using (1) for the intervening
segment. The second moment is bounded. Cauchy–Schwarz gives a
uniform positive chance to hit in each block, even conditionally.
Iterate and use (1) for (2). In particular the dimension is at most
$d-c'p$ by covering with length-$N$ paths and using
$\ell(u)^{-1}\le 16^N$. This works for any subcollection
of avoiding paths, with no regularity assumption on that collection.

In the opposite direction let at most a fixed number of digit
patterns be forbidden, with no `22` in them, of weights
$\le C p$ and lengths $O(\log(1/p))$. The dimension remaining
is at least $d-C'p$. It suffices to consider small $p$.
Choose $N=\lfloor c/p\rfloor$ with small fixed $c$.
Use paths of length $N$ from 16 to itself, each surrounded by
nine twos at each end. The total weight before padding is bounded
below by (1). Discard any path with a forbidden occurrence after
padding. Each occurrence must meet the variable part and can use
at most one digit of a padding run, at either end. Removing this
digit only changes weight by a bounded factor. The discarded total
is $O(Np)$ by (1), so a fixed positive weight remains. In the small
$p$ regime the forbidden patterns have length at least two and a
non-2 digit, as follows from their weights and the absence of `22`.
Any concatenation of retained blocks still avoids the patterns.

For clarity, normalize $a$ on the retained blocks and take the
independent product. The mass of a $j$-block prefix $u$ is at
most $C^j\ell(u)^d$, including the cost of the fixed padding
and distortion at the joins. Since $\ell(u)\le C_0 e^{-c_0 jN}$,
the exponent $d-C_1/N$ gives an upper mass bound at block
endpoints. The loss at an incomplete last block is allowed to
depend on $N$ but not on the number of blocks. The stopped
cylinder estimate above now proves the dimension bound. This
argument also applies in reverse order.

## Applying the estimates

For a sufficient test, forbid the two extreme digit windows,
using on each side the shorter of the available segment and
$\lfloor L\rfloor-C$. At the mark require the correct ordinary
source as well. All paths surviving the same digit prohibitions
without any source restriction pass. The pattern weights are
comparable to
$$
       p=(\max(\epsilon,\tau^m)\max(\epsilon,\tau^n))^d .
$$
The construction by padded blocks gives $D_{m,n}\ge d-O(p)$.
If $p$ is bounded away from zero use an all-2 word and increase
the constant.

For necessity take the particular isolated occurrence from
state 20. Prescribe its **path**, through the shorter of $m$ and
$\lceil L\rceil+C$ on the left and the shorter of $n$ and
$\lceil L\rceil+C$ on the right. If a test family allows a path
containing this prescription, replace the past by that of the
isolated occurrence whenever $m<\lceil L\rceil+C$. Do the corresponding
operation on the right whenever $n<\lceil L\rceil+C$.

If only the past was changed, every earlier location is absent,
including overlaps ending inside the nine-edge path. Every later
test, and the one at the prescribed occurrence, sees identical
data. If only the future was changed the reverse argument holds.
If both were changed, only the designated occurrence remains,
with its entire observation unchanged. If neither was changed,
the prescribed path already suffices. In all cases every test
passes but the actual height is $>H-\epsilon$, a contradiction.
Thus this one path of weight $\asymp p$ must be absent.
Apply (2) for the required upper bound on dimension.

## A total budget

If only $m+n\le K$ is imposed, the least dimension loss up to fixed
factors is
$$
        \left(\max(\epsilon^2,\tau^K)\right)^d .
$$
Both lower bounds follow at once from the product. A split as equal
as possible gives the upper bound since the two scales then differ
by at most a factor $1/\tau$. More generally the loss compared to
the best allocation is within fixed factors of
$$
 \tau^{-d\,(\min(K,2L)-\min(m,L)-\min(n,L))}.
$$
Thus, before the total budget reaches $L$, spending it on either
side is equally good up to constants. Past $L$, further asymptotic
improvement requires using both sides.
