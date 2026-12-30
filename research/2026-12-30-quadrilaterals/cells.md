# A tiling for two lattices of equal covolume

Take real lattices of covolume one in dimension two, red and
blue. A site is a primitive lattice vector up to sign. Write
$[u,v]=|\det(u,v)|$. Place the sites at their directions on
the projective line. We use two generic conditions.

* No two sites have the same direction.
* No positive definite form attaining its minimum one on the
  union has four or more active sites.

These hold off a countable union of proper algebraic subsets
of the relative unimodular change of basis group. For the
second condition one color alone has at most three shortest
directions, as proved below. For any given four sites using
both colors consider the four linear equations in the three
coefficients of a form. Any three distinct directions give
independent equations, since a nonzero binary quadratic form
has at most two zeros on the projective line. The augmented
determinant is a nonzero polynomial on the group. Indeed one
may send a blue site to a different length on a red line,
keeping three distinct directions in total. The two equations
on the common line then conflict. Thus the generic pairs are
dense, residual and of full measure. These conditions exclude
a rational relative matrix.

## Triangles

Use the disc of positive definite symmetric matrices of trace
one. A site $v$ gives the ideal point $v v^t/\operatorname{tr}(v v^t)$.
Chords are straight and crossing is alternation of endpoints.
Consider the closed intersection in symmetric matrices

$$
    \mathcal D=\{H:H[v]=v^t H v\ge 1\text{ for every site }v\}.
$$

It contains large multiples of the identity in its interior.
Every member is positive definite. A negative direction would
give a negative lattice value by density of rational slopes in
a lattice basis. For a singular semidefinite form approximate
zero by the values of a linear form on nonzero integer vectors,
by subtraction of two nearby fractional parts or an exact zero.
Division to primitive vectors does not increase a nonnegative
value. Only finitely many constraints are relevant near any
given positive definite matrix.

For $X$ in the disc minimize $\operatorname{tr}(HX)$ on
$\mathcal D$. Bounded sublevels are compact since they bound
$\lambda_{\min}(X)\operatorname{tr} H$. There is an extreme
minimizer, for instance by minimizing successive coordinates
on the compact minimum face. It has three independent active
constraints, since otherwise a small movement in both directions
along the active walls would be possible. At any $H\in\mathcal D$
the cone of objectives for which it minimizes is the positive
hull of the active $v v^t$. One inclusion is immediate. For the
other, separation from this closed finitely generated cone
would give a direction preserving the active inequalities and
decreasing the objective. A small move works by local finiteness.

Thus the vertices give ideal triangles covering the open disc.
If two vertices minimize for the same objective, any nonzero
coefficient in the positive combination for one has to come from
a constraint also active at the other, by equality of the
objectives. Hence the triangles meet in their common face.
A compact subdisc meets only finitely many, by the uniform
trace bound and local finiteness on the resulting compact set
of $H$. Every side has a triangle on each side.

Every site occurs. By an area-preserving change of coordinates
take $v=(1,0)$. For sufficiently large $Y$ the form
$\operatorname{diag}(1,Y)$ has $v$ as its only shortest site.
Only finitely many other vectors in the unit box need checking
and none is horizontal. Decrease $Y$ until another site $w$
becomes active. There is a first contact at positive $Y$ since
$\mathcal D$ is closed and contains no singular form.
The objective $v v^t+w w^t$ after normalization has an extreme
minimizer which must also have both sites active.

In particular **any** two sites of different colors with
$d=[u,v]<1$ are joined. Give both length one and make them
orthogonal by a choice of form. In its Euclidean coordinates
both lattices have covolume $1/d$. Every other site has length
at least $1/d>1$ by taking a determinant with the indicated
unit site of its own color. As before minimize for the sum.

## Pairing the triangles

At a vertex use the norm $\sqrt{H[\cdot]}$. In either color
the covolume in these Euclidean coordinates is at least
$\sqrt3/2$. Indeed start with a shortest vector of length
$l\ge1$, complete it to a basis and reduce the projection of
the other vector onto the first to length at most $l/2$.
Its perpendicular component has length at least $\sqrt3 l/2$.
Equality in the covolume bound gives a triangular lattice
with three unit directions. Two independent unit vectors of
one color are a basis, since their area is at most one.
Their acute unoriented angle is at least $\pi/3$. Hence there
are at most three unit directions per color, and three require
covolume $\sqrt3/2$. Then the other lattice would also have
three, contrary to genericity.

Each triangle has a unique same-color side. Pair across it,
as it must also be the unique such side of the adjacent
triangle. This gives ideal quadrilaterals with alternating
colors. Each side has determinant less than $2/\sqrt3$ by
the covolume estimate and the two unit lengths at a triangle.
**Both diagonals** have determinant one. For the second one
suppose the common side is red with sites $W,R$ forming a basis.
Use the chart $W=\infty$, $R=0$ in this basis. The opposite
blue sites are represented by $(a,-d)$ and $(c,b)$ with
$a,b,c,d>0$. Their determinant is $ab+cd$. The scalar product
of the red basis in either contact form has absolute value
strictly below $1/2$. Consequently

$$
   a^2+d^2-ad <1< a^2+d^2+ad,\qquad
   c^2+b^2-cb <1< c^2+b^2+cb.                         \tag{1}
$$

In particular $a^2+d^2<2$ and $b^2+c^2<2$. By Cauchy,
$ab+cd<2$. It is a positive integer in the blue lattice.
This proves the claim also with colors interchanged.

For either color and either vertex $W$ of it we may now use
the above coordinates. In cyclic order write $W,U,R,V$ with
$U=-a/d,V=c/b$. The side determinants are

$$
  [W,U]=d,\quad [U,R]=a,\quad [R,V]=c,\quad [V,W]=b,
  \qquad ab+cd=1.                                       \tag{2}
$$

If the pairing was across $UV$ apply (1) in that color
instead. Then in particular the triangle $WUV$ gives
$d^2+b^2+db>1$.

## Stars and paths

All mixed edges survive. In the chart at $W=\infty$ the
neighbors have positive denominators bounded by $2/\sqrt3$,
so only finitely many lie in a bounded real interval.
Consecutive neighbors give one quadrilateral with $W$.
Indeed one can continue across either incident edge to the
next cell. The resulting strictly increasing and decreasing
lists extend to both infinities by local finiteness in these
coordinates. No neighbor can occur between the two of a
single cell, by disjointness of interiors.

The dual graph is a tree. Its vertices are joined by finite
paths by compactness of segments in the disc. Each edge
disconnects it since the chord separates the disc. A chord
ending at two distinct non-site directions crosses a doubly
infinite chain. It cannot end in a last cell, whose closure
meets the circle only at its vertices.

Conversely on either end of a doubly infinite simple path
take the nested closed arcs cut off by successive sides away
from an interior point of the initial cell. Their diameters
tend to zero by local finiteness in compact subdiscs. On paths
whose side determinants are bounded below by a positive number,
**neither limit is a site**. Indeed a ray of the tree to a site
must eventually follow its star. One can start it at a star
cell since changing the starting cell changes only a finite
initial part. It cannot leave across a nonincident side,
as the closed arc there misses that site. But on both tails
of the star at infinity there are neighbors with arbitrarily
small positive denominator. For the opposite lattice use
successive convergents to the irrational horizontal direction
in its basis. The vertical errors tend to zero with both signs
and horizontal components tend to infinity in absolute value
with fixed sign. These sites are neighbors by the observation
for $d<1$. The non-site limits in opposite directions are
distinct since they lie in complementary arcs at an initial
side. Their chord crosses exactly the prescribed chain.
