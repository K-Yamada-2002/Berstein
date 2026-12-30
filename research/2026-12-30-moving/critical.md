# Zero length at criticality for two finite digit graphs

Let $A,B$ be the one-sided continued fraction sets from specified
vertices in strongly connected finite, right-resolving, bounded
positive digit graphs. Suppose
$$
 d_A=\dim_H A>0,\qquad d_B=\dim_H B>0,\qquad d_A+d_B=1 .
$$
For a $C^1$ real function $f$ defined on a neighborhood of
$A\times B$ with both partials nonzero, we claim
$$
                        |f(A\times B)|=0.                      \tag{3}
$$
The graphs can differ. The proof below is independent of the
effective orbit theorem. It allows an intervening plateau at
dimension one half in the [height application](heights.md).

## Geometry and the available multipliers

Use $F_w$ and $\ell_w=Q_w^{-2}$ for the fractional linear word
map and continuant scale. The derivative throughout $[0,1]$ is
between $\ell_w/4$ and $\ell_w$ in absolute value.
The two sets admit probability measures giving each cylinder
of code $w$ mass comparable to $\ell_w^{d_i}$ with the exponent
of its graph. For example use [pressure with bounded connectors](../2026-12-28-double/loss.md#pressure-and-finite-multiplicity).
The same bounds hold at every vertex by strong connectivity.
In particular the number of cylinders stopped at common scale
$h$ is comparable to $h^{-d_i}$. Mass and scale are also
comparable in this sense conditionally on any prefix.

At each fixed vertex in either graph there are two different
loops of the same even length. Positive dimension gives arbitrarily
many words and fixed bounded connectors close them. Select two
of the same length by pigeonhole, doubling them if necessary.
Write $A_1,A_2$ for their matrices. They are positive matrices
of determinant one with Perron eigenvalues bigger than one.
Their attracting fixed points are distinct by uniqueness of
irrational continued fractions. Their other fixed points are
also distinct, since these are $-1/z$ for the attracting points
$z$ of the transposed matrices, with reversed digit strings.

**Logarithms of Perron eigenvalues of even loops at this vertex
generate a dense subgroup of the line.** Otherwise it is discrete.
In the eigenbasis of $A_1$ with eigenvalues $\lambda,\lambda^{-1}$,
write $a,d$ for the diagonal of $A_2$ in that basis. One has
$a>0$ by positive left and right Perron vectors. The trace of
$A_1^n A_2$ is $a\lambda^n+d\lambda^{-n}$. The log of its larger
eigenvalue minus $n\log\lambda$ tends to $\log a$, hence is
eventually constant under the discreteness hypothesis. This
forces $d=1/a$, so the determinant of $A_2$ forces an off-diagonal
entry to vanish. That would give a common fixed point.

Fix a terminal positive even loop $U$ in the first graph and
a positive even loop $V$ in the second at the two current
vertices. We can take products
$$
             W=U_1^{n_1}\cdots U_j^{n_j} U^k,\qquad Z=V^l
$$
whose scales $\ell_Z/\ell_W$ approximate any specified positive
ratio, with all exponents arbitrarily large. More explicitly,
given a tolerance, choose a finite list $U_i$ whose log
multipliers have nonnegative sums dense **to that tolerance**
modulo $\log\lambda_V$. This follows by the preceding subgroup
property and compactness of the circle, where closed additive
semigroups are groups. One may use a finite mesh of actual
sums, and translate it by the contributions of any large lower
bounds on the exponents. By diagonalizing each fixed matrix,
$\log Q_W$ is the corresponding sum of log multipliers plus a
constant and an error tending uniformly to zero as the smallest
exponent tends to infinity. Indeed the normalized matrices
converge to positive rank-one matrices, whose product has
positive bottom-right entry. The same holds for $Z$. This
accounts for the translations of the mesh including the
terminal $U^k$ and the two constants. Take $l$ to supply the
required multiple of $\log\lambda_V$. Let the tolerance tend
to zero, choosing the lower exponents afresh for each list.
The previous-to-final denominator ratios converge to the
fractions $r,s$ of the reversed periodic $U,V$ independently of
the mesh. The two images approach the attracting fixed points
of $U_1,V$ if the first factor is kept fixed. We do keep that
factor fixed by inserting a high power of $U$ also at the very
start of $W$, including its contribution in the mesh translation.

## Small images inside any rectangle

For $p_t(x)=x/(1+tx)$ the product $p_r(A)\times p_s(B)$
has finite one-dimensional Hausdorff measure by the stopped
covers. It is purely unrectifiable. On the preimage of this
product under a Lipschitz curve both scalar derivatives vanish
almost everywhere by the one-dimensional area formula, since
both coordinate sets have zero length. Thus the intersection
has zero length. By the
[Besicovitch projection theorem, for example Tao, Theorem 1.6](https://arxiv.org/pdf/0706.2646#page=2),
$$
               |p_r(A)+t p_s(B)|=0
$$
for almost every $t$ of either sign.

Use the two loop products in the previous paragraph, and
subtract $f(F_W(0),F_Z(0))$ from $f(F_W x,F_Z y)$.
After division by $\ell_W$, along a sequence with scale ratio
tending to $q>0$ the result converges uniformly to
$$
           f_x(x_0,y_0)p_r(x)+q f_y(x_0,y_0)p_s(y).
$$
Here $x_0,y_0$ are the two fixed initial limits. Use the
bottom row identity, the even orientations and differentiability.
Choose $q\in[1,2]$ so this limit has zero-length image.
The length of the normalized images tends to zero, since
arbitrarily small open neighborhoods of a compact null set
have arbitrarily small length. The chosen rectangles have
mass comparable to $\ell_W$ because $d_A+d_B=1$.

Apply this observation inside every parent pair of cylinders
stopped at scale $h$, using normalized coordinates and normalizing
the output by $h$. We may work inside finitely many initial
rectangles where $f$ extends across the ambient intervals with
partials bounded in absolute value above and away from zero.
The normalized maps, after subtracting a constant, belong to
a precompact family in $C^1$. This follows from uniform
continuity of the partials, bounded distortion and
$|F_w''|\le2|F_w'|$. Every limit has the same nonvanishing
bounds. Only finitely many terminal vertices are possible.

For each $\epsilon>0$ one can therefore choose, in every
parent, a subrectangle of at least a fixed relative mass
$\delta_\epsilon>0$ whose image has length at most $\epsilon$
times its actual mass. Indeed for each limiting function the
argument gives an arbitrarily small strict ratio of normalized
image length to the product of the two subscales raised to
$d_A,d_B$. Absorb the uniform mass comparability constants.
This remains true on a neighborhood by upper semicontinuity
of the length of compact images. Take a finite subcover.
The corresponding extensions have bounded lengths, depending
on $\epsilon$ only.

Remove the selected rectangles and partition the remainder
by the next common stopping scale, a fixed sufficiently small
multiple of $h$ so that the stops refine all selected cylinders
on both arms. Iterate. After $j$ steps remaining mass is at
most $(1-\delta_\epsilon)^j$. The sum of the diameters of
their images is at most a fixed constant times that mass by
comparability at common scale. Removed images have total
length at most $\epsilon$. Let $j$ tend to infinity, then
$\epsilon$ to zero. This proves (3).
