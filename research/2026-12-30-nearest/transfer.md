# Using either presentation at a rational mark

Write $P_r(x)=x/(1+rx)$. Given either a signed winning graph
or one of the regular outer graphs in [the record](README.md),
write $K_i$ for its forward continued fractions from vertex $i$.
A signed past shape at $i$ is obtained from a left infinite
path entering $i$ using $r\mapsto\epsilon/(d+r)$.
For regular digits use $r\mapsto 1/(d+r)$.

**(H).** For some vertices $i,j$, some attainable past shapes
$r_*,s_*$ at them and some $t_*\ne0$, there is a nondegenerate
closed interval contained in
$$
                 P_r(K_i)+tP_s(K_j)
$$
for all triples in an open neighborhood of $(r_*,s_*,t_*)$.
Openness here is in the real parameters, including shapes that
are not realized by paths.

**Conditional conclusion.** If even one of the fourteen graphs
satisfies (H), all 6,184 reduced rationals of denominator up to
220 in $[4.1,4.52]$ belong to $\operatorname{int}(L_3\cap M_3)$.

## Parameters

For signed maps write a path matrix as
$$
  \begin{pmatrix}a&b\\c&d\end{pmatrix}
  =\prod_{\ell\ \text{in path order}}
     \begin{pmatrix}0&1\\\epsilon_\ell&d_\ell\end{pmatrix}.
$$
The composed map, followed on the outside by $P_r$, equals
$$
  \frac b{d+rb}+\frac{ad-bc}{(d+rb)^2}
        P_{(c+ra)/(d+rb)}(x).
$$
The new shape is exactly the past update along the path.
Initial shapes in $[-.382,1]$ are sent into that interval
and all denominators $d+rb$ are positive by induction.
This also works for regular paths from shapes in $[0,1]$.
Every graph is strongly connected with both a positive digit
2 loop and a positive digit 3 loop by [confirm.py](confirm.py)
and [regular.py](regular.py).

Thus for any vertices and initial shapes in these ranges,
any nonzero ratio, and any neighborhood of any point of their
sum, one can place a nondegenerate interval in this neighborhood
persisting under small changes to those parameters. Fix enough
initial letters on both arms to stay there. On each side plan
a long final part of a past entering the vertex for (H), so
contraction puts the shapes in the desired open sets. Connect
the initial and final paths via the 2 loop on the left and the
3 loop on the right. Fix the parity of the counts to bring the
ratio to the desired sign. With $2n$ and $2m$ extra loops the
absolute ratio is
$$
     C (1+\sqrt{2})^{4n}
       ((3+\sqrt{13})/2)^{-4m}(1+o(1)),\qquad C>0 .
$$
Indeed each loop matrix to a high power, divided by its dominant
eigenvalue to that power, tends to a positive rank-one matrix.
On the left of each power the fixed row is a positive multiple
of $(r',1)$ for an updated shape $r'>-1$, and its pairing
with the dominant vector $(1/\lambda,1)$ is positive.
On the right the second column of the remaining fixed path has
positive lower entry and nonnegative upper entry by evaluating
that path at zero. Hence the leading terms do not vanish.
The logarithm ratio is irrational since equality of two positive
powers would lie in the intersection of the two different
quadratic fields, contradicting contraction under conjugation.
This gives the desired open range for arbitrarily large $n,m$
by irrational rotation. The choices are now fixed. The interval
from (H) pulls back under the affine change, and shortening it
slightly accounts for small continuous changes of all coefficients.

## Signed backgrounds inside regular ones

For the same $n$ the signed hypothesis implies the hypothesis
on its regular outer graph. Apply the preceding argument to the
vertex with the A loop, using $\sqrt2-1$ on both sides. Its
forward tails map to ordinary fractions of precisely the same
value by [the coding identity](coding.md), because the preceding
sign is positive. The regular words have an all-2 past and lie
in the regular approximation by construction. The suffix state
reached after a sufficiently long run of 2s is unique and has
the same past shape. Thus the same persistent interval works
in the larger regular sets. This avoids any cutting inside a
two-digit output.

## Inserting the backgrounds

It suffices to use a regular outer graph. Its ceiling is below
$4.099994$. Use the two sign rectangles, rational entrances,
paired returns and auxiliary exits of
[the transfer proof, Sections 3 and 4](../2026-12-21-transfer/README.md).
Pad the exits with 64 twos, then attach independent tails
from the all-2 vertex, read outwards on both sides.
The limiting normalized height after each fixed prefix has
two nonzero coefficients and regular shapes in $[0,1]$.
Apply the parameter result inside each sign rectangle.
Continuity and the open neighborhood give fixed intervals of
both signs at every sufficiently large pair of exponents.
The two irrationally related contraction logarithms for each
rational give all sufficiently small distances on either side.
The center itself has [the original certificate](../2026-12-14-balanced-rational/README.md).

As in [the regular application](../2026-12-29-order/application.md),
the old prefixes with infinite twos give $q-10^{-3}$ away
from a mark $q$. For a background use infinite twos towards
the mark, with reflection on the left. For concatenation cut
the tails after increasing lengths and append bounded paths
back to the 2 vertex before the separating twos. The finite
pieces with infinite twos on both ends therefore have the
same ceiling bound. Each comparison has at least 32 matching
digits in either direction, giving error at most $2^{2-32}$
at a nonpadding position. Padding digits themselves stay below
3.6. Thus all noncentral heights are below $q-5\cdot10^{-6}$.
Limit the desired values to distance less than $4\cdot10^{-6}$
from $q$. Both the single marked construction and the sequence
of separated marks tending to the desired height now apply,
giving the asserted Markov and Lagrange inclusions.

No instance of (H) in this note has been proved. Even its
conclusion gives no common lower bound here on the sizes of
the 6,184 neighborhoods sufficient to connect them.
