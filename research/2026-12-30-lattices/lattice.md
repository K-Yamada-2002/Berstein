# What a prefix can rule out on the other arm

Fix an integer $A\ge4$ and
$$
 E_A=\{[0;a_1,a_2,\ldots]: 1\le a_j\le A\},\qquad
 B_i=\begin{pmatrix}0&1\\1&i\end{pmatrix}.
$$
Write $B_U$ for the product in reading order, $F_U$ for its
projective action, $Q_U$ for its bottom right entry and
$\ell_U=Q_U^{-2}$. Let $g$ be a real projectivity with representative
$G$ of absolute determinant one. We use the lattice
$$
 \Lambda=G^{-1}\mathbb Z^2,\qquad
 \Lambda_U=B_U^{-1}\Lambda
$$
in the space $\mathscr X=\mathrm{SL}_2(\mathbb R)/\mathrm{SL}_2(\mathbb Z)$
of lattices of covolume one. A change of sign of $G$ makes no
difference, and prefix matrices of either determinant act on
this space. The exceptional lattice $o=\mathbb Z^2$ corresponds
precisely to a representative in $\mathrm{GL}_2(\mathbb Z)$. We call
such a projectivity *unimodular*. Every digit matrix fixes $o$.

## Two tests

Write $(c,d)$ for the bottom row of $G B_U$, $r=c/d$.
Suppose $|d|\ge1,\ 0\le r\le1$ and let $x=F_U(z)$ with $z\in E_A$.
There are constants $\epsilon_0>0$, a compact set $K\subset\mathscr X$
and an open set $O\subset\mathscr X$, all depending only on $A$,
with the following property. If
$$
                |g(x)-y|\le e,\quad y\in E_A,\quad e d^2\le\epsilon_0,
                                                               \tag{1}
$$
then

1. $\Lambda_U\in K$.
2. If $r\ge1/2$ and $z$ starts with the digits $A-2,1$, then
   $\Lambda_U\notin O$.

We can take $O$ to include **every** lattice containing $(0,b)^t$
with $0<b\le1/\sqrt2$. This threshold will handle all finite orbits
except the fixed point, including determinant two.

Indeed, for $v=(v_1,v_2)^t\in\Lambda_U\setminus\{0\}$ put
$(p,q)^t=GB_Uv$. Determinants give the exact formulas
$$
 \begin{split}
 |q|&=|d|\,|r v_1+v_2|,\\
 |qg(x)-p|&=\frac{|v_1-zv_2|}{|d|(1+rz)},\\
 |q|\,|qg(x)-p|&=L(v;r,z):=
       \frac{|v_1-zv_2|\,|rv_1+v_2|}{1+rz}.
 \end{split}                                                     \tag{2}
$$
For $q\ne0$, $|q|\,|qy-p|\ge1/(A+2)$. To recall the proof,
take $q>0$ and the last convergent with denominator $q_j\le q$.
In the basis of this convergent and the next, the coefficient of
the first is nonzero, and the two coefficients have opposite
signs if the second is nonzero, since $q<q_{j+1}$. The two errors
of approximation have opposite signs. Thus $|qy-p|$ is at least
the absolute error $|q_jy-p_j|$. Its product with $q_j$ is
$1/([a_{j+1};a_{j+2},\ldots]+q_{j-1}/q_j)$ for the digits of
$y$. This includes $j=0$ with $q_{-1}=0$.

For $\|v\|_\infty<\sigma$ with $\sigma$ sufficiently small,
$q=0$ is impossible by the second identity, as it would give
$0<|p|\le2\sigma$. Otherwise the product for $y$ is at most
$4\sigma^2(1+\epsilon_0)$, also impossible. Take $K$ to be
the lattices with shortest nonzero supremum norm at least
$\sigma$. For compactness, a shortest Euclidean vector has
length bounded above by an absolute constant by the area
pigeonhole principle for a fundamental domain. It is primitive,
and one can reduce a completing vector by its multiples so that
the longitudinal component has length at most half its length.
The transverse component then has length at most $1/\sigma$,
giving compactness since the minimum condition is closed.

For the other test put
$$
 Z=F_{(A-2)\,1}([0,(A+1)/(A+2)]) .
$$
This contains all the specified tails since every tail in $E_A$
lies in $[1/(A+1),(A+1)/(A+2)]$. For $r\in[1/2,1], z\in Z$,
$$
 r+1/z\ \ge\ 1/2+A-2+(A+2)/(2A+3)>A-1 .
$$
At $v=(0,b)^t$ as above,
$L(v;r,z)=b^2/(r+1/z)$ is uniformly below $1/(A+2)$, including
$A=4$. Choose $\epsilon_0\in(0,1)$ so small that the same strict
inequality holds with $\epsilon_0 b^2$ added. Take $O$ to be
the lattices containing a vector $v$ for which, on that entire
compact rectangle,
$$
         rv_1+v_2>0,\qquad
         L(v;r,z)+\epsilon_0(rv_1+v_2)^2<1/(A+2).
$$
This is open by strictness and compactness. Equations (1) and
(2) prove the second test.

## Reaching the open set

At any lattice $\Lambda\ne o$, some word
$$
                       2\,W\,1\,(A-2)\,1                       \tag{3}
$$
with $W$ binary (digits 1, 2) of even length has
$\Lambda_{2 W 1}\in O$. The length can be bounded on each compact
subset of $\mathscr X\setminus\{o\}$. All inserted digits
are at most $A-2$, and the first digit is 2.

Put $\Lambda'=B_2^{-1}\Lambda$. The semigroup
$\Gamma=\{B_W^{-1}: |W|\ {\rm even},\ W\ {\rm binary}\}$
generates $\mathrm{SL}_2(\mathbb Z)$ as a group. Indeed taking
quotients of two-letter matrices gives
$$
 B_1^{-1}B_2=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad
 B_2B_1^{-1}=\begin{pmatrix}1&0\\1&1\end{pmatrix}.
$$
These generate by Euclidean row operations.
In particular the semigroup is Zariski dense in $\mathrm{SL}_2(\mathbb R)$.
For detail, its Zariski closure is a semigroup by separate
continuity. It contains the inverse of each two-letter generator,
since the positive powers are Zariski dense in the conjugate of
the diagonal torus containing it (the eigenvalues are distinct,
positive, and one is greater than one). Finally the two integral
unipotents give both full real one-parameter unipotent groups
in that closure, by the polynomial identity in the parameter.

If $\Gamma\Lambda'$ is infinite its closure is all of $\mathscr X$
by [Benoist and Quint, Corollary 1.2(b), p. 1112](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n2-p08-p.pdf#page=2).
Here the group is connected with simple Lie algebra, the lattice
is $\mathrm{SL}_2(\mathbb Z)$, and the orbit closure is forward
invariant under every element of the Zariski dense semigroup,
as required in that corollary. Thus some $B_W^{-1}\Lambda'$ lies
in the nonempty open set $B_1 O$.

In the finite case the action permutes the orbit, so the full
integral group has the same orbit. We give details of the arithmetic
step. If $\Lambda'=H\mathbb Z^2$, its stabilizer contains positive
powers of both integral unipotents. Conjugating by $H^{-1}$
shows that $H^{-1}E_{12}H$ and $H^{-1}E_{21}H$ are rational, with
$E_{ij}$ the elementary matrix units. Their products give the other
two units. Consequently the linear equations for a matrix $X$
$$
                   E_{ij}X=X(H^{-1}E_{ij}H)\quad(1\le i,j\le2)
$$
have rational coefficients and solution space $\mathbb R H$
since $XH^{-1}$ commutes with all four units. Thus $H$ is a scalar
times a rational matrix. Conversely every such lattice has finite
orbit, being contained in a fixed scalar multiple of $\mathbb Z^2$
with a fixed finite index there.

Scale to a primitive integral representative and use Smith normal
form. With $m$ its absolute determinant, the covolume-one lattice
is
$$
         \Lambda'=C\,\operatorname{diag}(\sqrt m,1/\sqrt m)
                         \mathbb Z^2,\qquad C\in\mathrm{SL}_2(\mathbb Z).
$$
The first invariant factor is 1 by primitivity. The order of the
axes and a sign can be adjusted by signed permutations on the
two sides. Here $m\ge2$ since $\Lambda'\ne o$. The
$\mathrm{SL}_2(\mathbb Z)$ orbit includes a lattice containing
$(1,1)^t/\sqrt m$ by mapping $Ce_2$ to $(1,1)^t$. Hence this
happens for some $B_W^{-1}\Lambda'$. Since $B_1e_2=(1,1)^t$,
the required word exists. A finite subcover by the open conditions
$\Lambda_{2W1}\in O$ proves the uniform assertion.

## Application along a word

At a prefix for which $0\le r\le1$, appending digit $j$ replaces
$r$ by $1/(r+j)$ and multiplies $|d|$ by $r+j$. In particular
the final digit 1 of $2 W 1$ forces $r\ge1/2$. Thus (3) precludes
(1) at that prefix. A compact family of lattices away from $o$
admits a uniformly bounded test of this kind.

Call a finite digit string surviving from $\Lambda$
if $\Lambda_U\in K$ at every prefix $U$ including the empty one,
and $\Lambda_U\notin O$ whenever $U$ ends in 1 and is followed in
the string by $A-2,1$. This is a prefix condition. For a general
projectivity and points in a compact subinterval away from its
pole one can start at bounded depth. Indeed for sufficiently
long prefixes both columns point close to the initial point
projectively. Their bottom entries after applying $G$ then have
the same sign and the second has modulus growing to infinity.
After one further digit, $0\le r\le1$. For $g(x)=a-x$ one can
start at the empty prefix with bottom row $(0,1)$.
