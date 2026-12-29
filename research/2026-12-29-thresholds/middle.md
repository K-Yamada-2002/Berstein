# A family of isolated heights at the midpoint

Let $q=431/100$, $J=[1/4,4/5]$. Write $F_w$ for the projective map
of the product of matrices
$$
                  D_e=\begin{pmatrix}0&1\\1&e\end{pmatrix}
$$
in the order of the digits of $w$. It prepends $w$ to an expansion.
Write $\ell_w=d_w^{-2}$ with bottom row $(c_w,d_w)$.
For arguments in $[0,1]$ the absolute derivative is between
$\ell_w/4$ and $\ell_w$. In particular scales multiply up to a
constant for two words, and are unchanged by reversal. Each
one-digit image of $J$ lies in $J$, and the three are separated.

## The reflection and the products

Let $X=1123$, $Y=12112$, and use the matrices
$$
 R=\begin{pmatrix}-100&131\\0&100\end{pmatrix},\qquad
 M=\begin{pmatrix}110&14\\-15&89\end{pmatrix}.
$$
Use the same letters for their projective maps where convenient.
By [integer multiplication](middle.py),
$$
          R F_X=F_Y M,\qquad M F_{P_i}=F_{Q_i} M ,
$$
projectively, for all 187 rows $(P_i,Q_i)$ of
[the list](returns.txt). The first list is read toward the left
and the second toward the right, both away from the marked 3.
The identities extend to any finite product indexed by a word $w$
on these 187 symbols. In fact they imply
$\ell_{P_w}\asymp\ell_{Q_w}$ uniformly, since $M$ is fixed invertible,
determinants have absolute value one on both sides after conjugacy,
and the largest entry of either digit matrix is its bottom right.

For any infinite choice let $u,v$ be the limits on the two sides
before placing $X,Y$. Since $M$ has no pole on $[0,1]$ and $M(0)=14/89$,
we have $M(u)=v$ by applying the finite identities at 0 and letting
the common number of blocks grow. Hence
$$
                3+F_X(u)+F_Y(v)=431/100 .
$$

The [avoidance component](plateau.md#a-way-to-change-just-one-side)
$G$ has edges in the direction of reading from left to right. At
vertex 41 each reversed $P_i$ is a loop, and at vertex 52 each $Q_i$
is a loop. With the detector turned on the bridge
$\widetilde X\,3\,Y$ leads from 41 to 52 and triggers just once,
at the site from ordinary state 31 with word `211312112`.
The other positions are uniformly below 4.30. An independent check
reads every full block on just the 34 ordinary states. Take the last
eight digits of a block with the state there, and the first eight of
the next. The checker tests 3,837 such borders directly. Every
possible nine-edge occurrence is checked within a block or at one
border. All checks hold also if the choices of loops on the two
sides are independent. Thus the reflected pairing is needed only
for the equality.

Whenever the central value from these paths or any other two
infinite $G$ paths at these same vertices exceeds 4.30, it belongs to
$L_3\cap M_3$. The Markov assertion is immediate. For the Lagrange
value repeat increasingly long windows containing the bridge,
connecting through $G$ between windows, as for
[the endpoints](plateau.md#endpoints-and-realization). Only the
centers can exceed 4.30.

## Dimension of the equality set

Both lists individually form prefix codes. At $s=13/100$ the
sums of the lower derivative bounds to the power $s$ are strictly
above one. In fact the [integer record](middle.json) gives
$$
 \sum_i \left\lfloor 10^9(c_{P_i}+d_{P_i})^{-13/50}\right\rfloor
       =1014959605
$$
and 1025895308 on the other side. The floors are checked by raising
positive integers to the 50th power. By continuity we may fix
$s_0>13/100$ with the same strict inequalities on the real sums.

For clarity, use probabilities proportional to
$(c_{P_i}+d_{P_i})^{-2s_0}$. The mass of a cylinder is at most
the $s_0$ power of the product of the lower derivative bounds,
hence at most $C$ times its diameter to this power for cylinders
based on $J$. At first crossing of diameter $r$ all cylinders
have diameter comparable to $r$, by bounded distortion and the
finite list. They have disjoint interiors by the prefix code.
An interval of length $r$ meets only boundedly many. This is the
mass bound giving dimension at least $s_0$. Fixed initial words
are bi-Lipschitz on $J$, and the second coordinate is the first
one reflected. This proves the asserted dimension also for the
pairs of fractions in the plane.

## Changing an individual equality path

Fix **any** member of this family. Fix either side. For every
sufficiently long prefix $W$ of this side measured from the center,
there are two alternative continuations, preserving $W$ and the
whole other side, with center heights respectively above and below
$q$ by amounts between
$$
                       c_0\ell_W\quad\text{and}\quad\ell_W
$$
for a uniform $c_0>0$. All other positions still have the same
uniform upper bound below 4.30.

Indeed complete $W$ along the given member to a block boundary.
This takes at most 31 more digits, each costing at most a factor
16 in scale. On the left use the two extreme continuations from
41 in reverse, and on the right those forward from 52.
The rational test `free_choices` shows that in each case the
extreme pair brackets **all** 187 cylinders of a next block
with margins above $1/5000$ on both sides. The claim follows
with $c_0=16^{-31}/20000$ by the derivative bounds, exchanging
the choices when the parity reverses order.

The unique site of $T_{4.30}$ is preserved, even in the enlarged
product. Thus no test attached to any intermediate list $T$ of
[Theorem 1](README.md), using only finitely many edges of either
one of the two sides at this path, can admit the path and guarantee
ceiling $q$. Indeed even the entire opposite ray would be the same
on a path exceeding $q$. This also applies if a test stops adaptively
after reading a finite prefix on one side and makes its decision
from the observed data. It does not preclude a method using other
testing sites, extra state or a choice of different representations.

## Full dimension on both sides at every scale

For every sufficiently small $r>0$, preserve both arm prefixes
through first scale at most $r$. Each scale is at least $r/16$.
For each sign the attainable heights in $L_3\cap M_3$ with this
restriction include a compact set of Hausdorff dimension 1 at
signed distances in $[c_1r,2r]$ from $q$, for an absolute $c_1>0$.
We continue to require that the only site is the same centered one.

Take the preceding one-sided perturbation with the desired sign.
Extend both prefixes on this altered pair until every continuation
through $G$ keeps the sign and the distances, using for instance
$c_1=c_0/32$. This works by contraction. From each end join the
2-loop through $G$, in the direction of the corresponding arm.
Both sides can then have arbitrary binary tails after a fixed pad.
More explicitly vertex 37 is the 2-loop with the detector memory.
The check `binary` shows that all binary words from it are readable
in $G$, and three twos return from any of the 15 binary-reachable
states to 37. For the reversed direction each finite prefix is
therefore possible after a pad of three twos, using the reversed
word on the forward graph. Take a limit to obtain any infinite
binary tail.

Write $K$ for the regular continued-fraction Cantor set on digits
1 and 2. Its dimension exceeds $1/2$ by the same mass argument,
now on blocks of length five. The sum of
$\lfloor 10^7/(c_w+d_w)\rfloor$ over these blocks is 10261463.
It is non essentially affine in the sense of
[Moreira, Theorem 1, p. 1](https://arxiv.org/pdf/1611.00933#page=1).
In detail, suppose a $C^2$ change $h$ of coordinates with nonzero
derivative made the expanding map have second derivative zero
on the image of $K$. The conjugated inverse branches and all their
compositions would also have second derivative zero there.
Taking logarithmic derivatives of absolute derivatives gives, for
$B=h''/h'$ and every binary word $w$,
$$
       B(x)=B(F_w x) F_w'(x)-2c_w/(d_w+c_w x),\quad x\in K.
$$
Let $w$ be a sequence of repetitions of a single digit. The first
term tends to zero, and the ratios $c_w/d_w$ tend to different
positive limits for digits 1 and 2. This gives incompatible values
of $B(x)$. The expanding map is smooth on its defining branches
and uniformly expanding on $K$.

The sum of the two fractional linear images of $K$ with the fixed
prefixes, plus 3, has both partial derivatives nonzero on a
neighborhood of $K\times K$. The cited theorem gives dimension 1.
There is no inference of positive length or of an interval from
this dimension assertion.
