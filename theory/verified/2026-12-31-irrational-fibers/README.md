# A finite-state obstruction for irrational continued-fraction sums

31 December 2026. Base main
`9e90aac272dc7edb2042875b62eaced861c62c2d`.
This is an elementary obstruction to extending the rational-fiber
finite-state machinery to irrational levels. No claim of literature
priority, spectral gap, interval inclusion, or nonexistence of
irrational fibers is made.

The earlier [exact rational-fiber theorem](../../../research/2026-12-25-general-rational-fiber/README.md)
constructs a finite graph deciding $x+y=s$ at rational levels $s$,
including positive-dimensional fibers. The analogous exact residual
matrix graph cannot repeat even a single state when $s$ is irrational.
In fact the obstruction holds for *any* finite directed paired-word
graph recognizing only pairs with an exact irrational sum.

## Result

For a positive-digit finite word $w$, use $F_d(x)=1/(d+x)$,
$F_{uv}=F_u\circ F_v$. Write
$C_w=\prod_{d\in w}\begin{pmatrix}0&1\\1&d\end{pmatrix}$;
the empty word has matrix I.

For irrational real $s$, put
$$
K_s=\begin{pmatrix}0&1\\1&-s\end{pmatrix},
qquad H_{u,v}=C_u^T K_s C_v.
$$

1. Along any sequence reading outward digits into either or both arms,
   the exact residual matrix $H_{u,v}$ cannot revisit a previous
   projective state after reading at least one new digit.
2. Let a finite directed graph have an initial vertex and edges
   labelled by paired finite positive-digit words, not both empty.
   Consider its infinitely long paths from the initial vertex whose two
   concatenated digit strings are both infinite. If every such path
   gives a pair $(x,y)$ with $x+y=s$, then the graph produces
   **only finitely many distinct pairs**, and both continued fractions
   of each produced pair are eventually periodic.
   It is not required that all pairs with sum $s$ are represented.

In particular no infinite irrational additive fiber, and no
positive-dimensional subset of such a fiber, can be exactly described
by a finite graph of this kind. This is about paired-digit presentations,
not general finite descriptions, arbitrary symbolic encodings,
approximate charts, or graphs with external nonregular path selection.

## Proof of nonrecurrence

At any two fixed initial prefixes $(u,v)$, write $A=C_u$, $B=C_v$.
Then
$$
H=A^TK_sB=H_0-sH_1,\qquad
H_1=(A^Te_2)(B^Te_2)^T,
$$
where $H_0,H_1$ have rational entries and both displayed rational
vectors are nonzero. If further words $(p,q)$, not both empty, return
to the projective state, put $P=C_p,Q=C_q$. Then
$P^THQ=\gamma H$ with real $\gamma\ne0$.
All digit matrices are unimodular and $H$ is invertible.
Taking determinants gives $\gamma^2=\det P\det Q$.
Thus a real equality requires the same determinant signs
and $\gamma=\pm1$. Comparing rational and irrational coefficients
in the four entries separately yields
$$
P^T H_1 Q=\gamma H_1.
$$
The rank-one coefficient $H_1$ is the outer product of the
two nonnegative bottom rows $(c_u,d_u),(c_v,d_v)$, with
$d_u,d_v\ge1$. Its sum of all four entries is
$$
(c_u+d_u)(c_v+d_v).
$$
Appending any positive digit $k$ to one arm changes its bottom
row $(c,d)$ to $(d,c+kd)$, so its sum strictly increases
from $c+d$ to $c+(k+1)d$. This includes the very first digit,
even when its continuant is still 1. Therefore every append on
either arm strictly increases the sum of entries of $H_1$.
In particular the new coefficient cannot be $+H_1$ or
$-H_1$: all its entries are nonnegative and its sum has
strictly increased. This is the contradiction.
This proves statement 1, for every irrational $s$, not merely
quadratic irrationals.

**Separate projective argument.** Conjugate the two further-word maps
by their respective fixed prefixes, obtaining rational unimodular
Möbius matrices $G_1,G_2$. If they preserve $x+y=s$ identically,
$G_2$ is projectively $R_sG_1R_s$, where
$R_s=\begin{pmatrix}-1&s\\0&1\end{pmatrix}$. The determinant
comparison again fixes the projective scale to ±1. If the bottom
row of $G_1$ is $(c,d)$, that of $R_sG_1R_s$ is $(-c,cs+d)$.
Rationality and the irrationality of $s$ force $c=0$, so $G_1$
fixes the rational projective point at infinity. A nonempty digit-word
matrix has no rational fixed point, and rational conjugation preserves
this property. The same argument with the roles exchanged rules out
any nonempty word on the other arm as well.

For completeness, the rational fixed-point fact in that separate
proof follows from trace and determinant. A nonempty CF matrix is
integral unimodular, so a rational eigenvalue is an integer equal
to ±1. For odd word length, determinant −1 and an eigenvalue ±1
would force trace zero, but the trace is positive. For positive
even length, determinant +1 and such an eigenvalue would force trace
±2, but the trace is at least 3. The product of the first two digit
matrices has trace $2+ab\ge3$, and multiplication by further
two-digit products, with nonnegative entries and diagonal entries
at least 1, cannot decrease either diagonal entry. This applies
also to rational eigenvectors and rational conjugation.


## From a cyclic vertex to a unique tail pair

For statement 2, take any reachable vertex $v$ having a directed
cycle and admitting a continuation reading infinitely many digits on
both arms. Fix one prefix path from the initial vertex to $v$.
Let $A,B$ be its two matrices. All possible continuation tail pairs
$E_v$ satisfy the same nondegenerate projective equation
$$
(x,1)A^T K_s B(y,1)^T=0.
$$
(The left $(x,1)$ is a row vector.) It uniquely relates $y$ to
$x$, or conversely, on the admissible pairs, since the matrix is
invertible and the fixed prefix Möbius maps are injective.

Fix a cycle at $v$, whose labels concatenate to $(p,q)$.
Prepending that cycle to any of the continuations still gives an
admissible continuation. Thus
$$
(x,y)\mapsto (F_p(x),F_q(y))
$$
maps $E_v$ injectively into itself. If $E_v$ contains three
distinct pairs, they have three distinct first coordinates,
and both nondegenerate projective equations given by $H=A^TK_sB$
and $P^T H Q$ hold at all three. Two Möbius maps agreeing at three
distinct points agree identically; equivalently those two matrices
are proportional. This is the impossible recurrence proved above.
So $E_v$ contains at most two distinct pairs.

Because the cycle map is injective on this nonempty finite set, it is
a permutation. Some positive iterate fixes each pair. At least one
of $(p,q)$ is nonempty. Any nonempty CF word of positive digits
has a unique fixed point in $(0,1)$, as does any positive iterate:
e.g. its maps contract uniformly on an invariant interval
$[1/(D+1),(D+1)/(D+2)]$ containing all tails, where D bounds the
finite graph's digits. Hence all pairs in $E_v$ share that arm's
coordinate; the nondegenerate equation then forces the other.
Therefore $E_v$ is a **singleton**.

Every infinite path reaches a vertex lying on a directed cycle
within at most the graph's number of vertices, because the first
repeated vertex is cyclic. The part before the first cyclic vertex
has bounded length. There are only finitely many such prefix paths,
and after each one the continuation tail pair is unique. This proves
finiteness of the produced pairs.

Finally fix an admissible infinite path. Some vertex appears
infinitely often. Since both digit streams grow without bound,
two visits to that vertex can be chosen with a positive number
of digits read on both arms between them. The resulting cycle
fixes its unique continuation pair. Both tail coordinates are
therefore fixed points of nonempty positive-digit CF words:
their expansions are periodic. The finite prefix before that
vertex makes the original expansions eventually periodic.
This also covers graphs having some one-sided cycles, paths
repeating those cycles forever simply being inadmissible.

## Quantitative growth in another algebraic embedding

This is a further obstruction to retaining *bounded exact algebraic
coordinates* as a replacement for bounded rational-matrix coordinates.
Suppose $s$ is an irrational real algebraic number with another
conjugate $s'\ne s$, possibly complex, and an exact pair is being
read on positive digits at most $D$. Read next on the arm with
smaller current continuant $d_u,d_v$, breaking ties arbitrarily.
The continuant update keeps their ratio within
$[1/(D+1),D+1]$, because each new digit multiplies its continuant
by a factor in $[1,D+1]$.

Write $E$ for the bottom-right entry of $H$ in the real
embedding at $s$. By evaluation of its bilinear residual at
the corner $(0,0)$,
$$
 E=d_ud_v(F_u(0)+F_v(0)-s).
$$
The exact pair gives $F_u(x)+F_v(y)=s$ for $x,y\in(0,1)$.
Each prefix Möbius map has absolute derivative at most $d_u^{-2}$
or $d_v^{-2}$ on $[0,1]$, by unimodularity. Consequently
$$
 |E|\le d_v/d_u+d_u/d_v\le 2(D+1).
$$
In the embedding $s\mapsto s'$, the same integer coefficient
matrices give $E'=E-(s'-s)d_ud_v$. If $N=|u|+|v|$ digits
have been read, a continuant at least doubles after every two
positive digits. Hence $d_ud_v\ge 2^{(N-2)/2}$, and
$$
 |E'|\ge |s'-s|\,d_ud_v-2(D+1)
       \ge |s'-s|\,2^{(N-2)/2}-2(D+1).
$$
Thus even the bottom-right entry grows without bound, at least
exponentially in the number of digits, in every distinct embedding
of the level field. The bounded real residual used by the rational
algorithm does not give bounded algebraic coordinates. This
inequality is not an algorithmic complexity lower bound for all
possible encodings.

## Scope

The irrational case differs from the exact rational matched-return
method because in the rational case the rank-one coefficient
comparison is unavailable. For instance the existing rational
fiber theorem gives finite graphs with branching recurrent states.
Here no such finite-word paired graph can carry an infinite
irrational fiber. This does not rule out finite interval-cover
certificates (which represent ranges of sums, not a fixed exact sum),
countable-state descriptions, or the possibility of large irrational
fibers themselves. No conclusion about Berstein's conjecture follows
without additional arguments.

A further consequence is that if an irrational sum does not belong
to the compositum of at most two real quadratic fields, there cannot
be even one admissible path in such an exact finite paired-word graph.
This includes every transcendental sum and every algebraic number
of degree other than 2 or 4. The converse is not claimed: membership
in such a compositum does not ensure any positive-digit expansion
with the required model restrictions.

## Independent algebraic checks

The separate projective-conjugation argument above is a second
algebraic proof of the nonrecurrence lemma. In fact rational
unimodularity of both conjugates forces not only c=0 but also a=d
(compare the upper-right entry of the conjugation once c=0);
thus the only such rational maps are simultaneous opposite integer
translations. This is stronger than needed.

`algebra_audit.py` independently expands both generic matrix
identities in an exact sparse polynomial ring, checks the determinant,
and verifies the trace/determinant obstruction for all positive
ternary words of lengths 1–9 as finite controls. It reproduces the rational
paired return at sum 11/10 from the earlier [4.1 collar model](../../../research/2026-11-26-buffered-three-at-4p1/README.md), and distinguishes an irrational singleton
finite-word graph (both all-2 arms realize 2(sqrt(2)-1)) from a
repeated residual state. The singleton graph is legitimate even
though its exact projective residual does not recur. The finite
checks illustrate, not replace, the general algebraic proof.

```sh
python3 -BS algebra_audit.py | diff -u algebra-audit.json -
```

The controls also check strict bottom-row-sum growth at every
one-digit append of the 29,523 words. Finally the exact directed
quadratic arithmetic follows the all-2 irrational singleton for
80 balanced digits: the real bottom-right residual stays below 1,
whereas its conjugate exceeds 17,262,003,481,809,949,098,980,225,092,516.
The continuant product is 3,051,519,929,713,402,294,221,039,791,281.
This concretely illustrates the quantitative bound in another
embedding, using a rational square-root bracket of denominator
10^100; the analytical proof is independent of this example.
