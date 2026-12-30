# Finite tests by separation scale

Use [the characterization of centers](centers.md) and the
same chart, graphs and notation.

## A component meeting a small ball stays close

For some $\alpha>0$, given sufficiently small $r>0$,
**every** component of $E>0$ meeting $\|z\|\le r$ is
internal and has diameter at most $C r^{1+\alpha}$.
This is a conditional bound on any components present.
We give the argument since the maximum in the definition of
a center could otherwise be at the boundary of the chart.

Choose three fixed, disjoint cylinders of $K$, with disjoint
hulls separated by positive distances. For each cylinder
$F_W K_i$ and each $\|z\|\le2r$, apply
[the return estimate (7)](../2026-12-29-returns/returns.md#repetition)
to $F_W^{-1}g_zF_W$ at the terminal state $i$. All needed
[reversal and loop hypotheses](../2026-12-30-duality/graph.py)
hold for both graphs by `symmetric`. Strong connectivity
and a loop of length one give primitivity. For cp35 take
the padding length 10 in that test in place of two if
necessary, since any binary path stays legal from $o$. Conjugation is a fixed smooth change of
coordinates near the identity. Undoing it costs a bounded
factor on the compact tail interval. The resulting pairs,
one per cylinder, satisfy
$$
           |D_z(x_j,y_j)|\le C r^{1+\alpha},\qquad
           |x_j-y_j|\le C r,\quad j=1,2,3.                  \tag{4}
$$
Here take any $0<\alpha<\lambda-1$ in (7) to absorb logarithms.
The second inequality follows from uniform closeness to the
identity.

For two points $z_-,z_+$ of the same component in the $2r$-ball
apply (4) at their midpoint. Each affine function $D_z(x_j,y_j)$
has the same sign at the two points. Its difference between
them is in magnitude at most twice its midpoint magnitude.
The three row normals
$$
                         (x_j+y_j,1,-x_jy_j)
$$
form a uniformly invertible matrix. At $y_j=x_j$ its determinant
is up to a constant the product of the three differences of
the $x$'s, bounded away from zero by the chosen hulls.
Hence $\|z_+-z_-\|\le C' r^{1+\alpha}$. By convexity a
component meeting the $r$-ball cannot even reach the sphere
of radius $2r$ when $r$ is small. This proves the assertion
for the entire component.

### Elementary proof of the qualitative bound

For (6) only $o(r)$ in place of $O(r^{1+\alpha})$ is needed.
Here is an argument independent of the renewal estimate.
Work in each of the same three cylinders. Append fixed
connectors, repetitions of `11`, a fixed connector, then
repetitions of `22`, using states with the digit loops.
Take two distinct legal tails at the last loop state.
The resulting values $x_{mn},y_{mn}$ converge to a common
point $x_*$ of the first cylinder as both repetition counts
go to infinity. For some constant $c>0$,
$$
   |x_{mn}-y_{mn}|\sim
        c\,\lambda_1^m\lambda_2^n,\qquad
   \lambda_1=((1+\sqrt5)/2)^{-4},\quad
   \lambda_2=(1+\sqrt2)^{-4}.
$$
Indeed the two positive period matrices, divided by their
larger eigenvalues, converge in powers to strictly positive
rank-one matrices. In the exact difference of the two fractions,
the determinant has absolute value 1 and the two denominator
factors have positive limits after this normalization.

Given chart points of norms $O(r)$ as $r\to0$, pass to a
subsequence on which $D_z(x_*,x_*)/r$ has a limit $h$ in
each cylinder. If $h=0$, just use the pair $(x_*,x_*)$.
Otherwise choose $m,n\to\infty$ with
$c\lambda_1^m\lambda_2^n/(r|h|)\to1$. This is possible since
the logs have irrational ratio, by the two distinct quadratic
fields and reciprocal conjugates. For any fixed precision
use a finite consecutive range of $m$ starting beyond a prescribed
minimum to approximate all phases modulo $|\log\lambda_2|$.
Then $n$ can be taken arbitrarily large for sufficiently small
$r$. Let precision and both lower bounds increase in stages.
Order the pair so that $x_{mn}-y_{mn}$ has sign opposite to $h$.
The part of $D_z$ other than $x-y$ has partials $O(r)$,
so the resulting $D_z$ is $o(r)$.
Every sequence has a subsequence with this property.
The same midpoint and invertible matrix argument yields the
uniform $o(r)$ bound by contradiction.

## Enumerating only finitely many endpoints

Fix a rational $0<\eta\le1$. Stop each continued fraction
when its denominator $d$ first satisfies $d^2\eta\ge9$.
Take the two greedy extremes of each resulting cylinder of
$K$. There are finitely many by growth of continuants,
and each hull has length at most $1/d^2\le\eta/9$.
The first denominator also satisfies $d<12/\sqrt{\eta}$,
since one step multiplies a denominator by at most 4.
On the chart and hull,
$$
                 0<g_z'(x)\le(9/8)/.46^2<6.
$$
On each product of stopping cylinders the values of
$g_z(x)-y$ therefore have diameter at most $7\eta/9$.

Enumerate pairs of increasing lists of four distinct endpoints
from the stopping hulls, with either first sign. Apply (2),(3)
of [the center formula](centers.md#computing-the-candidate).
Keep only candidates in the chart with $e\ge\eta$.
On each ordered pair of stopping cylinders require
$$
          g_z(\min X)-\max Y\ge e
          \quad\text{or}\quad
          g_z(\max X)-\min Y\le -e,                          \tag{5}
$$
where $X,Y$ denote the two cylinders.
This decides $E(z)\ge e$ exactly. Indeed if this holds, the
small diameter prevents both signs from occurring on the
product and strict monotonicity gives (5). The converse is
immediate. Moreover every attaining pair must be a pair of
the specified endpoints. This proves completeness for every
internal component with maximum at least $\eta$. All
comparisons are real algebraic, with a fixed upper bound on
degree, so there is no undecided equality test. For example
square roots can be compared by squaring with sign checks,
one quadratic extension at a time.

Each surviving candidate is a displacement with its exact
separation $e$. It is the unique maximum for its component
even if this component extends to the edge of the chart.
Retain each distinct candidate only once. If desired one can
test internality by intersecting the closed supporting half
spaces at (5), now with right hand sides zero and the chosen
signs after clearing denominators. The resulting polyhedron
must be bounded with all vertices inside the chart. It has
nonempty interior and contains the center. These conditions
are necessary and sufficient by the segment argument for (1).

## What would decide (H)

For $m=0,1,\ldots$ put $\eta=2^{-m}$, keeping only
$\eta\le e<2\eta$ to avoid duplication. Write $c_m$ for the
minimum chart norm of the surviving centers, or $1/2$ if
there is none. Then
$$
              \text{(H)}\qquad\Longleftrightarrow\qquad
                    \liminf_{m\to\infty} c_m>0 .             \tag{6}
$$
Indeed any center is a displacement, so
[the projective criterion](../2026-12-28-boundary-fibers/criterion.md)
gives the forward implication. If (H) fails, choose
displacements tending to the identity. The first part of
this proof shows that their components have centers tending
to the identity, within $O(r^{1+\alpha})$ of each given
point of norm $r$. Their positive separations tend to zero
by continuity, so they occur at unbounded $m$. This also
shows that every limiting direction of displacements at zero
is realized by such a sequence of centers. There is no
specified last $m$ in (6).

In particular these tests differ from
[the four-word test](../2026-12-30-unique/four.md).
There the individually specified map has a prescribed contact,
and testing for a second one uses a limit or a strict miss.
Here **each whole scale has a finite decision procedure**,
including all signs of equality. The scale is defined by a
maximum gap between two compact sets in one component.
It does not measure the distance to the identity.
