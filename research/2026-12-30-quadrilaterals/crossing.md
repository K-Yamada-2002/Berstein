# Sharp threshold with four digits for a prescribed crossing

Let $R,B$ be two arbitrary lattices of covolume one, and prescribe
one primitive site $W$ of $R$ and $U$ of $B$ with $d=[W,U]>0$.
Use the [height convention](height.md). Call a pair of endpoints
four-digit in a lattice if, in some unimodular chart of that
lattice, it is the pair of forward and negative backward endpoints
of a two-sided continued fraction on digits 1 through 4.
The two lattices may use different charts.

Put
$$
  h=2+M=2\sqrt2,\qquad
  \rho=\frac{h}{4h-1},\qquad
  d_*=\frac1{h-\rho}=0.3915139291512297\ldots
$$
where $M=2(\sqrt2-1)$ is the upper limit of the
[four-digit set $K$](products.md).

**Theorem.** If $d_*\le d\le 2/\sqrt3$, there is a chord crossing
$WU$ which is four-digit in both lattices. In particular both
heights are at most $2h=4\sqrt2$. The lower bound on $d$ is
sharp for this four-digit requirement, even restricting to
mixed sides of the generic tiling. We do not claim optimality
of $2h$ as a height estimate, or a sharp upper cutoff on $d$.

## Coordinates and proof for small products

Put $W=(1,0), U=(0,d)$ by a common change of coordinates of
absolute determinant one. Complete to bases with second vectors
$(\theta,1)$ and $(1/d,d\psi)$ respectively. The phases are
arbitrary modulo one. The ordinary real coordinate in the red
basis at a direction $v$ of affine coordinate $t$ is $t-\theta$.
In the blue basis it is $P/t-\psi$, where $P=1/d^2$.
Choose endpoints $x,-y$ with $x,y>0$, and write $z=P/x,w=P/y$.
These give the positive and negative absolute coordinates before
the phase shifts in the blue basis. We need
$$
                       xz=yw=P.                             \tag{10}
$$

For $3/4\le P\le4$ use (9) in [products.md](products.md).
The red coordinates after an integer translation are then
$u,-(k+l+v)$ with $u,v\in K$ and $0\le k,l\le 2$.
For $k+l>0$ this is a four-digit pair. If $k=l=0$ apply
reciprocation, obtaining $1/u,-1/v$. The two integer parts
of $1/u$ and $1/v$ sum to at most four by the opposite digit
restrictions in (9), so translation again gives a four-digit pair.
This works simultaneously in the blue chart.

In any such pair the Perron heights at all cuts are at most
$4+2M=2h$. The bound for all sites follows by the
[convergent test](../2026-12-30-two-lattices/orbits.md), whose
argument works for a bound bigger than four independently of the
alphabet. We will also use that any site of height **above four**
in a four-digit pair gives a cut. Indeed in a reduced chart a
finite site $p/q$ giving such a height is within $1/(2q^2)$ of
one endpoint. Legendre's criterion makes it a convergent of that
endpoint, so moving the cut along that arm sends it to infinity.
All charts in the lattice sending that site to infinity differ by
an integral translation and possibly a reflection. Therefore, in
increasing order of endpoints, the fractional parts of the larger
one and the negative of the smaller one lie in $K$, and the
difference of the endpoints is a digit at most four plus these
two fractions. This includes the original site at infinity.

## Maximizing the available upper products

For $4\le P\le(h-\rho)^2$ first choose
$i\in\theta+\mathbb Z,\ j\in\psi+\mathbb Z$ so that
$$
 |i|,|j|<1,\qquad
 \min\{(h+i)(h+j),(h-i)(h-j)\}\ge(h-\rho)^2 .               \tag{11}
$$
The two numbers $h\pm i$ are possible upper ends for $x,y$,
and $h\pm j$ for $z,w$. For the choice in (11) negate both
phases if needed and take $s=i+j\in[0,1/2]$. By shifting one
index up and the other down arrange $q=|i-j|\le1$.
The second choice reduces the larger index by one and has
sum $s-1$ and absolute difference $1-q$.

Write $C=h-1/4$, $e=1/2-s$, $e_0=1/(8C)$. The two minimum
products amongst the two signs are respectively
$$
 F_1=(C+e/2)^2-q^2/4,\qquad
 F_2=(C-e/2)^2-(1-q)^2/4 .
$$
If $e\ge e_0$ then
$F_1\ge(C+e_0/2)^2-1/4=(C-e_0/2)^2$.
Otherwise for $q\le 1/2+4Ce$ use $F_1$ and for $q\ge 1/2+4Ce$
use $F_2$. Both give the lower bound
$$
 C^2-1/16+(1/4-4C^2)e^2\ge(C-e_0/2)^2=(h-\rho)^2 .
$$
The selected offsets have absolute value at most $3/4$ for
the first choice and at most $(3/2+e_0)/2<1$ when the second
is used. Undo any negation to obtain (11).

## Filling from the top down

Treat the two products independently. A pair of upper ends
$u,v$ in (11) specifies translates $u-M+K,v-M+K$ with lower
ends $u-L,v-L$, where $L=M-m$ as before. The upper product
is at least $P$. While the lower product exceeds $P$, subtract
one from the larger upper end, say $u$. This is legal since
$u\ge\sqrt P\ge2$ and
$$
 (u-1)v-(u-L)(v-L)=L(u+v)-L^2-v
                  \ge (2L-1)u-L^2>0 .
$$
Both upper ends stay in $[1,4)$ and the process terminates by
strict integer descent of their sum in a bounded range.

The full product of hulls is available by the
[logarithmic splitting argument](products.md). Indeed the ratio
of the ends of either first gap is at most
$$
  1+\frac{.094}{.171+.453}<1.151
$$
because the shift is at least $1-M>.171$, $F_2(m)>.453$ and
$F_1(M)<.547$. The ratio for either entire hull is at least
$4/(4-.621)>1.151$. We obtain (10). In the red chart the
sum of the integer parts of $x-\theta$ and $y+\theta$ starts
at four and can only have decreased. Likewise for $z-\psi$
and $w+\psi$. Each coordinate pair has sum at most $2h$,
hence each sum is at least $4P/(2h)>2M$ by (10). Both digits
are thus positive. This proves the theorem's inclusion.

## Why the cutoff cannot be smaller

Prescribe $\theta=\psi=-\rho$ and $P>(h-\rho)^2$. If a
simultaneous four-digit pair existed, both $x+y$ and $z+w$
would be at most $2h$. By (10) each would also be at least
$4P/(2h)>4$. Both prescribed sites give cuts by the preceding
argument. For some $i,j\in-\rho+\mathbb Z$ we must have
$$
 x\le h+i,\quad y\le h-i,\quad z\le h+j,\quad w\le h-j .
$$
For example take $i=\theta+\lfloor x-\theta\rfloor-2$.
Write $n=i+j+2\rho\in\mathbb Z$.

* If $n\le0$ the first upper product is at most $(h-\rho)^2$
  by the arithmetic and geometric mean inequality.
* If $n\ge2$ the second is at most $(h+\rho-1)^2<(h-\rho)^2$.
* If $n=1$ then $|i-j|\ge1$ and the second is at most
  $(h+\rho-1/2)^2-1/4=(h+\rho)(h+\rho-1)=(h-\rho)^2$.

This contradicts (10). The strict separation persists for
nearby triples $(d,\theta,\psi)$ since the four positive
upper ends bound $|i|,|j|$ by $h$, leaving only finitely many
integer choices. These coordinates describe arbitrary small
perturbations of the two bases up to a common area-preserving
coordinate change. Thus arbitrarily close to the cutoff from
below there are generic counterexamples to the prescribed
four-digit claim, with a genuine side by $d<1$ in
[cells.md](cells.md). This is **not** an obstruction to choosing
a different side or to the Berstein interval.
