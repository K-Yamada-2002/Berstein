# Recurrence of the projective equations

This is a direct check for the three forbidden factors
`1313`, `3131`, `21312` on each arm. It uses the
[one mixed coefficient representation](../2026-12-20-sections/README.md)
and the [diagonal cuts](../2026-12-13-projective-search/grid.md).
The language, grid, cuts and the list of moves differ from that earlier
bounded rejection. The construction uses full regions in three real
parameters and an explicit surplus on every face.

## Coordinates and cells

Let $J=[1/4,4/5]$, invariant under $F_d(z)=1/(d+z)$, $d=1,2,3$.
Products and compositions for a word are in reading order.
The ten labels in [ordinary.json](ordinary.json) are suffixes of nonempty
legal words. Take the longest matching suffix. These labels include the
last digit and the proper nonempty prefixes of the forbidden factors.
[cover.py](cover.py) checks transitions against literal matching on all
legal histories of lengths 1 through 4, sufficient since the longest ban
has length 5. A negative edge is prohibited.

Let $C_i(z)=(az+b)/(cz+d)$ have the four integer entries of chart $i$.
It is increasing on $J$ with positive denominator and its image contains
$[-1/2-10^{-5},1/2+10^{-5}]$ in its interior. In local coordinates
$X=C_i(z), Y=\sigma C_j(w)$, $\sigma=\pm1$, write the equation as

$$
(X,1)H(Y,1)^t=0,\quad
H=\begin{pmatrix}G&P\\Q&-Z\end{pmatrix},
\qquad PX+QY+GXY=Z.
$$

Use the scale $P+Q=1$. Let $S=2^{32}$, $d=36$, and use the integers
$c_k$ from `cuts` and $R_i$ from `radii`. Each row of
[ordinary.txt](ordinary.txt) has address
$12(2(10i+j)+e)+k$ with $\sigma=(-1)^e$, $0\le k<12$,
starting at zero. Each consecutive pair $a,b$ before the vertical bar
specifies one closed cell

$$
c_k/S\le Q\le c_{k+1}/S,\qquad
|G|\le (R_jP+R_iQ)/S,\qquad
Z=t+Gt^2,\quad a/d-1/2\le t\le b/d-1/2.
$$

Its enlargement moves the two limits of $Q$ and of $t$ outward by
$10^{-5}$, and multiplies the bound for $|G|$ by $1+10^{-4}$.
All enlarged cells satisfy $P,Q>1/6$ and $|G|<1/50$.
The last coordinate is strictly increasing with $t$. Thus the two
$t$ conditions are just **linear** inequalities in the coefficients,
using $Z-(P+Q)t_0-Gt_0^2$ at the two endpoints $t_0$.
There are six faces and eight vertices obtained by setting one limit
of each pair to equality. Indeed the four corners of the trapezoid
in $(Q,G)$ each lift to a segment between two affine graphs that
are strictly ordered everywhere. Also $PQ+GZ>0$ so $H$ is invertible.
Every cell equation, including the enlargement, has a zero on the
diagonal $X=Y=t$ in the interior of the two real chart ranges.

## A legal step

The pairs `u/v` after the bar are proposals. Either word may be empty.
The total length is 1 through 6. Let $i',j'$ be the final states and
$\tau=\sigma(-1)^{|u|+|v|}$. Put $D_\epsilon=\operatorname{diag}(\epsilon,1)$.
Using $F_u,F_v$ also for their matrices, form

$$
A=C_i F_u\operatorname{adj}(C_{i'}),\qquad
B=D_\sigma C_j F_v\operatorname{adj}(C_{j'}) D_\tau,
\qquad H'=(-1)^{|u|}A^t H B.
$$

This is literal substitution with denominators cleared. The signed
charts are invertible and the denominators do not vanish on the
physical domains. No intermediate state has to belong to the table.
Use $H'$ up to positive scale. Also allow an exchange of the two arms.
In this case exchange $P',Q'$ and multiply $G',Z'$ by $\tau$. This
follows by writing the new coordinates as $(\tau Y',\tau X')$.
Exchange the labels as well. Thus the $Q$ cuts above $1/2$ are the
reflected list and the $t$ bands are reversed for $\tau=-1$.

**Claim checked.** Every point of every enlarged cell has a legal step
into an original cell. The move, order and accepting cell may depend
on the point. All six target constraints pull back to homogeneous
linear inequalities on the four parent entries. They imply
$P'+Q'>0$. The two $Q$ bounds give nonnegativity of the sum, and zero
would force all four entries to vanish by the remaining bounds,
impossible under the invertible substitutions.

## Two exact checks

In [cover.py](cover.py) each vertex is an integer ray with positive
$P+Q$, reduced by the gcd, and a set of tight faces. To intersect with
either side of a plane $f=0$ keep the vertices on that side and
intersect all crossing edges. At a strict crossing with $f(v)>0>f(w)$
the new ray is $f(v)w-f(w)v$. Its tight faces include the common faces
and the cutting plane. All true edges of a three-polytope have at least
two shared facet planes. Keeping additional chords is harmless since
their intersections lie inside the clipped set. Unused bits can be
recycled when no vertex is tight on that plane. This rule retains all
actual vertices and all their incident supporting planes inductively.

For each proposed step, first cut by the two outer $Q$ bounds, both
$G$ bounds and both $t=\pm1/2$ bounds, saving outside pieces. Split
the inside by the $Q$ cuts and subtract the ordered $t$ bands of the
corresponding rows. Retain all remaining full-dimensional pieces for
the next step. At a supporting touch a half with empty interior can be
ignored. More precisely, every parent is the union of the retained
closed full-dimensional pieces and the subsets already accepted by
closed inequalities. Every point on a cut belongs to at least one of
those closed pieces. No open cell or strict comparison at a shared
boundary is presumed.

[planes.py](planes.py) works directly in $(Q,G,Z)$ with $P=1-Q$.
It independently obtains the child equation by evaluating the cleared
expression at $(0,0),(1,0),(0,1),(1,1)$. It subtracts each target
cell separately in each order of the axes. Its polyhedra are lists of
halfspaces. A new vertex must be an old vertex or the intersection
of the cutting plane with two old planes. All such intersections are
computed by integer minors and tested against all constraints.
A supporting plane with fewer than three distinct tight vertices
cannot be a facet, so it may be discarded in a full-dimensional
bounded piece. This second replay uses the same data, with no import
of the first implementation.

## Why an infinite continuation exists

Follow legal returns starting from any enlarged cell. At stage $n$
take the diagonal zero of the current equation and substitute all
accumulated prefixes, tracking the order of the original two arms.
This gives an exact zero of the original equation on $J^2$ for every $n$.

Both lengths must diverge. At every zero of a fixed invertible
bilinear form the two partial derivatives are nonzero, since a zero
with either derivative zero gives a nontrivial null vector. Their
absolute ratio, in raw coordinates on the compact zero set in $J^2$,
is bounded above and below. The same holds uniformly for the current
equations at their diagonal zeros by compactness of the finite family
of enlarged cells and nonsingularity of the charts. At a zero,
clearing denominators multiplies both derivatives by the same
nonzero factor. The chain rule therefore bounds the ratio of the
absolute derivatives of the two prefix maps above and below, even
when they have been exchanged. At least one accumulated length
diverges. Each digit contracts on $J$ by at most $16/25$, whereas
prefixes of bounded length have derivatives bounded away from zero.
This proves the assertion for both arms.

The corresponding nested cylinders shrink to a pair of legal infinite
tails. Continuity yields a zero on this pair. The [entrance and height
tests](README.md#ordinary-entries) are separately necessary to obtain
a spectral statement.
