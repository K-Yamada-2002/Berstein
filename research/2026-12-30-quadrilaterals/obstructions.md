# Heights that forbid the use of a prescribed side

Use [the coordinates at a mixed pair](crossing.md#coordinates-and-proof-for-small-products).
For each of the following pairs of bases,
$$
   (1,0),(\theta,1)\qquad\text{and}\qquad (0,d),(1/d,d\theta),
$$
**every** chord crossing the side from zero to infinity has
maximum height over the two lattices strictly greater than $T$.
All entries, including $T$, are exact.

|$d$|$\theta$|$T$|Nodes|Depth|Distinct witnesses|Largest second index|
|---:|---:|---:|---:|---:|---:|---:|
|$1/2$|$49/200$|4.5509|1993|37|100|148|
|$51/100$|$17/60$|4.6561|3423|46|218|397|
|$53/100$|$41/120$|4.6365|1755|50|96|311|
|$7/10$|$27/125$|4.1917|3851|52|129|393|
|$5/7$|$9/40$|4.179|3163|41|101|286|
|$143/200$|$223/1000$|4.1828|3467|42|115|333|

The second and third examples preclude even arbitrary
three-digit paths simultaneously, since their heights are at
most $3+2[0;\overline{13}]=\sqrt{21}<4.6$. In the last two
examples $d>1/\sqrt2$, and the general determinant test
$d\ge 2/4.1$ still leaves a large margin at these unusable sides.
For each example [the four-digit theorem](crossing.md) guarantees
that some crossing is possible with both heights at most $4\sqrt2$.

## Exact exclusion

Write $x,-y$ for the endpoints where $x,y>0$. At the two sites
of the prescribed side the necessary inequalities are
$$
             x+y\le T,\qquad (1/x+1/y)/d^2\le T .
$$
Since $T<5$ and $Td^2<4$, both variables must lie in $[1/4,5]$.
[avoid.py](avoid.py) covers this square by recursive bisections,
each along just one axis and including the midpoint on both
sides. The bounds on depth and node count are enforced by
exceptions and are never reached on the indicated inputs.

At a terminal rectangle choose a lattice and a primitive pair
of indices $(p,q)$ in its given basis, giving the site $(A,B)$.
Verify at all four corners that
$$
            x+y > T\, |(A-Bx)(A+By)| .                      \tag{12}
$$
This is a pair of strict multi-affine inequalities. Their values
at every point of the rectangle are convex combinations of the
values at its corners, with the usual bilinear interpolation
weights. This proves a violation on the entire rectangle,
including the case of a site as an endpoint. The arithmetic
uses a common denominator for both bases and a grid $2^{-56}$
for the endpoints of the rectangles, with integer cross
multiplication. Each bisection rounds only the *choice* of the
common splitting point, keeping both resulting intervals.
Candidates come from convergents at a test point. The proof
needs only the successful inequalities, with no assumption
of exhaustiveness for that candidate list.

The finite strict comparisons persist in a neighborhood in all
three parameters $d,\theta,\psi$, allowing the phases to vary
independently. Although the tabulated pairs have rational data,
generic nearby examples exist too. Each marked side is present
in the generic tiling by $d<1$. All conclusions concern this
**specified** crossing. They give no lower bound of the same size
on the best height when the side is free, and no spectral gap.
