# Three independent scales of actual displacements

Use the [vertex and signs](radius.md) for either graph. This time
the sets are the actual compact sets of continued fractions. In the
parameter box
$$
 w=-B(z-z_*),\qquad |w_i|\le W=1.7\cdot10^{-6}
$$
put $\eta=(51-10\sqrt{26})^2<10^{-4}$ and define
$$
 I_1=10^{-9}[1180,1420],\quad I_2=10^{-9}[1596,1650],\quad
 I_3=10^{-9}[1050,1300].
$$
For **each** $i$, choose either $w_i<0$ or
$w_i\in\eta^{n_i} I_i$ with $n_i\ge0$ an arbitrary integer.
Every resulting $z$ gives $g_z K\cap K=\varnothing$.

## Localization at the six endpoints

The [exact checks](bands.py) give $\|B^{-1}\|_\infty<85$ in
maximum row-sum norm. They also give $\|n(x,y) B^{-1}\|_1<7$
at the four corners of $[1/4,4/5]^2$, hence everywhere there
by bilinear interpolation. Thus only the three pairs in the table
can yield contact, since all other signs have margin $>69\cdot10^{-6}$
and $7W$ is smaller. Also $|t-t_*|,|v-v_*|\le85W$, $|t_*|<.048$
and $|v_*|<.047$.

For a pair $i$ write $x=x_i+b_i X$, $y=y_i-b_i Y$, so $X,Y\ge0$.
The exact condition $D_z(x,y)=0$ becomes
$$
             w_i=(1+t-vy)X+(1-t+v x_i)Y.                 \tag{3}
$$
Both coefficients are between $.87$ and $1.10$. The negative
choice is impossible for contact. For the positive choice with
$n=n_i$, both $X,Y<2\cdot10^{-6}\eta^n$.

Consider one of the two sides, with endpoint $e$, inward sign
$s$ ($b_i$ or $-b_i$), and distance $X$ for this paragraph. The
greedy word is $U P^\infty$, where the given cylinder word $V$
is a prefix of $U$ and $P$ returns to the same state. If the
point begins with $U P^j$, delete the displayed copies of $P$.
Write $\xi$ for the resulting distance from $e$. Then
$$
          X=\frac{\eta^j \xi}{1+k(1-\eta^j)\xi},
           \qquad k=\frac{s}{e-\bar e},\qquad |k|<1011.     \tag{4}
$$
The bar denotes algebraic conjugation. Indeed $F_U F_P F_U^{-1}$
has fixed points $e,\bar e$ and multiplier $\eta$ at $e$, so it
multiplies $X/(1+kX)$ by $\eta$. Equivalently (4) follows by
matrix multiplication. The denominator is positive on the
whole input hull after $U$, since the conjugated map has no
pole on it and the denominator equals 1 at $e$.

Here is the full forcing check.

* Deviating from $U$ after $V$ costs more than $2.2\cdot10^{-6}$
  in distance. Deviating during the first $P$ after $U$ costs more
  than $2.2\cdot10^{-10}$. At each digit [the program](bands.py)
  lists the other possible outgoing edges and uses the closer
  endpoint of an outer hull. Absence of any such edge means there
  is no deviation.
* A first deviation in the cycle after $j<n$ complete copies
  now gives $X>2.1\cdot10^{-10}\eta^j>2\cdot10^{-6}\eta^n$
  by (4) and monotonicity. Thus the first $n$ cycles are forced.
* With $j=n$, solving (4) for $\xi$ gives
  $\xi<2.1\cdot10^{-6}$. The ratio of $X/\eta^n$ to $\xi$ differs
  from 1 by less than $.0022$ (with continuous interpretation
  at zero). The analogous statements hold on the other side.

## A finite exclusion independent of the exponents

After division by $\eta^n$, (3) uses the two distances
$\xi,\zeta$ in the original cylinders beginning with their $U$.
Each coefficient is within $.003$ of the corresponding one of
$$
                 1+t_*-v_*y_i,\qquad 1-t_*+v_*x_i .
$$
Indeed the variation before the factor from (4) is bounded by
$1.8\cdot85W+.047\cdot 2\cdot10^{-6}$ and the factor costs at
most $1.10\cdot.0022$ more.

The check covers each set of distances in $[0,2.1\cdot10^{-6}]$
by intervals of width at most $10^{-8}$. It uses all outgoing
edges at each split, the enclosing hulls from the radius proof,
and outward rounding at unit $10^{-14}$. Coefficients are enlarged
by $.003$ on either side, with outward rounding at unit $10^{-7}$.
For each pair of intervals the resulting closed sum interval
is strictly to one side of $I_i$. [The record](bands.json)
uses $10^{-14}$ for the departure bounds, $10^{-21}$ for
`lower` and `upper` (the largest end below the band and smallest
start above it), and $10^{-9}$ for the chosen bands.

## Distinct components and radii

When all choices are positive the norm is strictly **smaller**
than $R_*$. Indeed the change in squared norm is
$$
  -2c^\top w+\|B^{-1}w\|^2
     \le \big(-1.2+4\cdot85^2 W\big)\max_i w_i<0 .
$$
Using the three upper ends at $n_i=0$ gives norm
$.149474016724130113436032883324\ldots$. Displacements form an
open set, so $R(K)$ is strictly smaller than this norm.

Different triples of exponents lie in different connected
components of the open set of displacements, even allowing paths
leaving the parameter box in the trace chart. To see this in one
coordinate $i$, choose the side with $s=+1$, keep the other at
its endpoint, and take the far endpoint in the cylinder $U$.
On the chosen side $U=V$, $0<k<1$, and the distance $\xi$ is
in $(.0004,.006)$ by [the bounds](bands.py). Insert $j$ copies
of $P$. The right side of (3) for this fixed pair is between
$.0003\eta^j$ and $.0066\eta^j$ throughout the box. For $j=n+1$
this is below every point of $\eta^n I_i$ and above every point
of $\eta^m I_i$, $m>n$. Thus the sign of a single continuous
plane equation for points of $K\times K$ distinguishes the
components. It cannot change on a connected set of displacements.

In particular there are at least $(N+1)^3$ different components
meeting $\|z\|<R_*$, each containing a ball of radius
$10^{-8}\eta^N$ there. Take exponents from 0 to $N$ and use
the centers of the three intervals. Each coordinate has margin
at least $27\cdot10^{-9}\eta^N$, and the norm of each row of
$B$ as a functional in the chart metric is less than 2. The same
argument with a fixed shift of all the exponents works in every
neighborhood of $z_*$. The accumulation here is at a positive
distance from the identity.
