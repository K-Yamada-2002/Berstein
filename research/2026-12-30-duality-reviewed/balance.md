# From two relative tests to a real neighborhood

## A geometric observation

If $E\subset\mathbb{RP}^1$ is compact, put
$$
 {\cal A}(E)=\{g\in\mathrm{PGL}_2(\mathbb R):gE\cap E\ne\varnothing\}.
$$
This is closed. For two **disjoint**, nonempty compact sets $E,H$,
suppose that for all $g$ in some open identity neighborhood
$$
             g\in{\cal A}(E)\quad\Longleftrightarrow\quad
             g\in{\cal A}(H).                                  \tag{1}
$$
Then both contact sets contain an open identity neighborhood.

Work in a Euclidean chart centered at the identity. If the common
set has no such neighborhood, take a point $u$ of its complement
arbitrarily near the origin. Take a nearest point $v$ of the common
set. More precisely one may minimize on the closed ball of radius
three times the norm of $u$ within the chart. The identity bounds
the minimum distance by $\|u\|$, so $v$ is in its interior. There
are $x\in E,z\in H$ with $v(x)\in E$ and $v(z)\in H$. Both smooth
surfaces
$$
                 g(x)=v(x),\qquad g(z)=v(z)
$$
are contained locally in the common set, by (1). Their two
tangent spaces span the tangent space of the group. Indeed evaluation
at two distinct points is a submersion, as one sees by changing
input and output coordinates to put both pairs at $0,\infty$
and using the two off-diagonal entries at the identity.
Consequently $u-v$ is orthogonal to the whole chart, impossible.
No regularity of a boundary or interior of a projection is required.

There is a quantitative version. In a fixed sufficiently small
chart, at a nearest contact with $E$, moving within the surface
of any witnessing $x$ can correct a small error in the image of
**any** $z\in H$. More directly, compactness and the same submersion
give the following. For any $u$ in the chart and $v$ nearest to $u$
in $\mathcal A(E)$, suppose locally $\mathcal A(H)\subset
\mathcal A(E)$. Then
$$
     \operatorname{dist}(v,\mathcal A(H)) \ \ge\
                     c\,\operatorname{dist}(u,\mathcal A(E)) .   \tag{2}
$$
The inclusion is required on the whole larger chart, and $u,v$
are near its center. Here is a proof. If (2) fails, take a sequence
with the left side $o(\delta)$ for $\delta=\|v-u\|>0$.
Let $w$ be a nearest point of $\mathcal A(H)$ to $v$. Pass to limits
of the two witness points, $v,w$ and the unit direction $(u-v)/\delta$.
That direction is normal in the limit to the first surface through
$v$ as before. At $w$ it must be normal in the limit to the second
as well. Indeed for every bounded tangent vector $T$ to that surface
at $w$, points $w+s\delta T+O(s^2\delta^2)$ belong to
$\mathcal A(E)$ for small real $s$ of either sign, with uniform
remainder for bounded $T$ by compactness. Their distance to $u$
is at least $\delta$. Squaring, dividing by $\delta^2$, passing to
the limit, then taking $s$ to zero with either sign proves the
claim. Tangent vectors can be chosen to approximate any tangent
of the limiting surface by smoothness. The two normal lines have
trivial intersection. This version is not needed for (1).

## Future and past of a graph

We give one proof for regular and signed digits. Use a finite strongly
connected labeled graph, allowing multiple edges. To each edge attach
a matrix
$$
              F=\begin{pmatrix}0&1\\ \epsilon&d\end{pmatrix}
$$
with $d>0$ and $\epsilon=\pm1$. The forward map is $x\mapsto
1/(d+\epsilon x)$ and the transpose map in the reverse graph is
$r\mapsto\epsilon/(d+r)$. Use superscripts $+$ and $-$ for the forward
and reverse systems. Their path sets from vertex $i$ are $K_i^+$ and
$K_i^-$. The reverse system uses $F^t$ on the edge with the arrow
reversed. Let $p_r(x)=x/(1+rx)$ and $J(r)=-1/r$, using infinity at
zero. The real projective sets to be compared at $i$ are
$$
                     E=K_i^+,\qquad H=J(K_i^-).
$$
We require $1+rx>0$ on the product of the two coordinate intervals,
so $E,H$ are disjoint.

For regular digits in $\{1,2,3\}$ take both intervals to be
$[1/4,4/5]$. For the [signed digits](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-nearest/coding.md)
take $[.224,.45]$ for $x$ and $[-.382,.619]$ for $r$.
The two families preserve these intervals and contract
uniformly, by direct substitution. For a nonempty word $U$ with
matrix $\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$
in either system, $d>0$, and the images of zero by the matrix and
its transpose lie in bounded intervals. For regular digits at zero
the first image belongs to $[1/3,1]$ and all further images stay
in $[1/4,1]$. For signed digits one may use $[0,1/2]$ and
$[-.4,.625]$ for the two systems including zero. Denominators
are positive on these enlarged intervals. Products map zero to
within $o(1)$ of the corresponding infinite continuations as
the lengths tend to infinity, uniformly. For signed digits the
two enlarged intervals are contracted with constants at most
$1/4$ and $1/1.6^2$, respectively. For regular digits use the
uniform contraction on $[1/4,1]$ after the first step.

We require a loop of digit 2 and one of digit 1 for regular
digits, or loops of $2^+,3^+$ for signed digits. The loops may
be at distinct vertices. In either system the loop matrices are
symmetric, and their larger eigenvalues have irrational log ratio.
They are the units $(d+\sqrt{d^2+4})/2$ in distinct quadratic
fields. Equality of two positive powers would give a rational
number with an algebraic conjugate of smaller magnitude. We
assume the path sets are infinite. This follows here by accessing
either loop and using prefixes of one loop followed by a path
to the other. The two limits have distinct quadratic fields,
also after the prefixes.

## Two kinds of persistence

For either sign $a$ with opposite sign $\bar a$ consider
$$
    S^a_{ij}(r,s,T)=p_r(K_i^a)+T p_s(K_j^a),\qquad T\ne0.
$$
A realizable shape at $i$ means $r\in K_i^{\bar a}$. Define

* $(H_a)$ as in [the original transfer](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-21-transfer/README.md).
  At some realizable pair of shapes and some ratio a fixed
  nondegenerate closed interval works throughout a **real**
  neighborhood of the triple.
* $(W_a)$ uses the **relative topology** on
  $K_i^{\bar a}\times K_j^{\bar a}\times\mathbb R^*$ in the same
  statement.

There is no need for a common interval in the following equivalent
description of $(W_a)$. For some $i,j$ the set of triples in the
relative space for which $S^a_{ij}$ contains *some* nondegenerate
interval is nonmeagre there. Indeed this is a countable union of
relatively closed sets obtained by specifying a closed interval
with distinct rational endpoints. Closedness follows from
compactness of the tail sets and continuity. Nonmeagreness forces
one of them to have interior. The converse uses the Baire property
of the locally compact space.

**Theorem.** If $(W_+)$ and $(W_-)$ hold then $(H_+)$ and $(H_-)$
both hold. In fact at every vertex and for each of the two tail
sets $K$, every projectivity sufficiently near the identity has
$gK\cap K\ne\varnothing$. The two relative tests may use unrelated
vertices, ratios and intervals.

### Transport on actual paths

We detail a consequence of $(W_a)$. Use this system as the forward
one in the next two steps, writing $K_i$ for its tails and $R_i$
for its opposite tails. At the 2 loop vertex $o$ with
$\rho=\sqrt2-1$, there are a nonzero $h_*$ and a neighborhood of
$(\rho,\rho,1,h_*)$ such that
$$
     p_s(y)=A p_r(x)+h,\quad x,y\in K_o                         \tag{3}
$$
is solvable throughout the neighborhood **when $r,s\in R_o$**.

For an initial shape $r$ and a path $U$ the identity
$$
 p_r(F_U x)=p_r(F_U 0)
       +\frac{\det F_U}{(d+rb)^2}p_{r_U}(x),\quad
                    r_U=\frac{c+ra}{d+rb}                      \tag{4}
$$
uses the four matrix entries in row order. The updated shape is
the transpose acting on $r$, so a realizable shape stays
realizable. The same identity holds with all matrices transposed
and the graph reversed. On each arm use a fixed connector to one
of the two loops, then a long repetition of that loop, a connector,
and a fixed final path into the required vertex of $(W_a)$.
Choose this final path by tracing an opposite tail giving the desired
shape. Long enough final paths force both updated shapes into
the required relative neighborhoods, by contraction.

Start with the coefficient ratio $-1$ in the sum at $\rho,\rho$.
After (4) on each arm, the new ratio is the old ratio times the
quotient of the two signed derivatives at zero. Choose loop parities
for its sign. Its magnitude is asymptotic to
$C\lambda_1^{4m}\lambda_2^{-4n}$ with $C>0$, using $2m+e,2n+f$
repetitions of the distinct loops with larger eigenvalues
$\lambda_1,\lambda_2$. For positivity of the leading terms, on
the left of a loop power the row is a positive multiple of
$(r',1)$ with an allowed updated shape, and on the right the
last column is a positive multiple of $(x',1)^t$ with $x'$ an
allowed image of zero. Pair with the positive eigenvector
$(1/\lambda_i,1)^t$ on both sides. By irrational rotation
we can choose both counts arbitrarily large with the ratio in
the required open interval. Fix those two paths. Pull back the
interval in $(W_a)$ through (4), keeping a nonzero interior
value with the sign in (3). Continuity in the initial data proves
(3). In fact the same argument works at all starting shapes
and ratios, and the two paths may start with prescribed prefixes.

### A contact in the opposite variable forces one in this variable

Fix a vertex $i$. We prove from $(W_a)$ alone, for all
projectivities sufficiently near the identity, that
$$
              g\in{\cal A}(J R_i)\ \Longrightarrow\
                         g\in{\cal A}(K_i).                      \tag{5}
$$
In fact if the premise holds then the conclusion can require
both points to be in any **fixed** cylinder at $i$, shrinking the
neighborhood accordingly. This is a relative version of the
[identity argument](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-28-boundary-fibers/criterion.md#proof-of-1-implies-3).

Suppose $g_n\to1$ with the premise and no such conclusion.
Write $\epsilon_n>0$ for the norm of the three coefficient
differences in the chart with lower right entry one. After
a subsequence
$$
       (g_n(x)-x)/\epsilon_n\longrightarrow P(x)
$$
uniformly on bounded intervals, with $P$ a nonzero polynomial
of degree at most two. This follows by normalizing the three
differences and taking a unit-vector limit. Choose a finite
path $V$ from $i$ through the prescribed prefix to the loop
other than the 2 loop such that its continuation $x_*$ repeating
this other loop has $P(x_*)\ne0$. Such continuations are dense
in the cylinder by strong connectivity and contraction, and the
cylinder is infinite. Fix a connector $W$ to $o$ and put
$$
       U_n=V\,D^{2m+e} W\,2^{2l},\qquad D=1\text{ or }3^+
$$
with $D$ the other loop. Use $\tau=\det F_{U_n}=\pm1$ and
choose $e$ so that $\tau P(x_*)$ has the sign of $h_*$ in (3).
By the same positive leading term computation as before,
$d_{U_n}^2\sim C\lambda_1^{4m}\lambda_2^{4l}$ with $C>0$
and the 2 unit second. Choose $m,l\to\infty$ so that
$$
           \epsilon_n d_{U_n}^2\ \longrightarrow\
                         |h_*|/|P(x_*)|.                        \tag{6}
$$
For each fixed tolerance in the logarithm and each lower bound
on $m,l$, take finitely many allowed $m$ giving a net modulo
$4\log\lambda_2$. Then choose $l$ for all sufficiently large
targets. Let the tolerance decrease and the lower bounds increase
by diagonal selection.

Take $r_n,s_n\in R_i$ with $g_n(Jr_n)=Js_n$. Set
$r'_n=F_{U_n}^t(r_n)$, $s'_n=F_{U_n}^t(s_n)$ in projective
notation. Both belong to $R_o$ and tend to $\rho$. As
$F_U^{-1}J=JF_U^t$ projectively, the map
$$
       G_n=F_{U_n}^{-1}g_n F_{U_n}
$$
takes $Jr'_n$ to $Js'_n$. Therefore
$p_{s'_n} G_n p_{r'_n}^{-1}$ fixes infinity and is exactly
affine. **There is no error in this affine reduction.**

To compute its limit, use the same affine coordinates on both
sides, $X=\tau d_{U_n}^2(x-F_{U_n}0)$. By (4) these turn $F_{U_n}$
into $p_{c_{U_n}/d_{U_n}}$, which tends to $p_\rho$ since the
path ends in a long run of 2s. They turn $g_n$ into a map
converging on bounded $X$-intervals to $X\mapsto X+h_*$
by (6) and $F_{U_n}0\to x_*$. This also gives projective group
convergence, by evaluating at three distinct finite points.
It follows that $p_{s'_n} G_n p_{r'_n}^{-1}$ has coefficients
tending to $(1,h_*)$. Now (3) gives the required solution,
and applying $F_{U_n}$ gives the contradiction.

### Coincidence and ordinary persistence

Use (5) for the forward system. Use it for the reverse system
at $J^{-1}gJ$ as well. Since $J^2=1$ projectively, this gives
exactly (1) with $E=K_i^+$ and $H=J K_i^-$. The two sets are
disjoint by the denominator condition. The geometric observation
proves real openness for both systems. In particular, use any
realizable shape $\rho_0$ at the vertex. Near
$(r,s,A,h)=(\rho_0,\rho_0,1,0)$, the projectivity defined by
$p_s(y)=A p_r(x)+h$ is close to the identity, so has a contact
for all four **real** parameters sufficiently near that point.
For this last step $r,s$ need no longer be realizable.
This gives $(H_a)$ in both directions.

If a single orientation has been tested, (5) still holds.
A real neighborhood for the opposite orientation also suffices
for the premise of (5) everywhere near identity. This last
situation occurs if the opposite orientation has its own
$(H_{\bar a})$, which of course implies $(W_{\bar a})$.

## One test for a symmetric language

There is a useful shortcut. Suppose in the forward system at
some vertex $i$ a cylinder $C\subset K_i^+$ satisfies
$$
                               C\subset K_i^- .                 \tag{7}
$$
Then $(W_+)$ alone suffices for $(H_+)$. By the cylinder form of
(5), a contact of $g$ with $J C$ forces one with $C$ for all
$g$ sufficiently near the identity. Apply **the same implication**
to $J^{-1}gJ$. It reverses the implication. Now (1) gives
a real neighborhood of contacts with $C$, which is enough.

In particular suppose a list of forbidden ordinary words is closed
under reversal, every forbidden word contains a 3, and the essential
suffix graph is strongly connected. Write $k$ for at least the
maximum length of a ban, and $o$ for the 2 loop vertex with
all-2 past. Use the suffix graph retaining all bilateral paths.
The one-sided values in $K_o^+$ correspond to legal words preceded
by infinite twos. If $x\in K_o^+$, take its word, extend to the
left by those twos, and reverse. A cut after $k$ of the twos
has suffix state $o$, since the last $k$ digits suffice to
determine that state. Reading the past outwards from this cut
gives $F_{2^k}x$. Hence (7) holds for the full cylinder
$C=F_{2^k}K_o^+$. This does not assert that the two entire path
sets at the vertex are the same. The two required loops exist by
using constant 1 and constant 2, since every ban contains a 3.

Thus on these graphs $(H_+)$ is equivalent to $(W_+)$, and also
to the **nonmeagre** condition on individual intervals above.
In the direction from $(H_+)$, actual shapes meet the real open
neighborhood by definition. In fact for every vertex pair the
individual tests then succeed at every triple by (4) and the
two-loop argument.

The direct consequence if $(H_+)$ fails is that for each vertex
pair a residual set of triples in the relative space gives
compact nowhere dense sumsets. This is a statement of category.
It gives no null-set conclusion.
