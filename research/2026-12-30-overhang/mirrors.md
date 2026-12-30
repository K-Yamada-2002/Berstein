# A family of exact fibers

Use [one row of the chart](charts.md) and fix $m\ge6$. In this
file and the next, one may also take the variant $C_N$, $N\ge24$,
in place of $C$. Write
$$
 t=\tau^m,\qquad \rho=\lambda t,\qquad L=\log(1/\rho),\qquad
 A=1-(\lambda+ag)t,\quad V=(g+d)t,
$$
$$
 U(x)=a+\frac{\rho x}{1+gtx},\qquad
 W(x)=b+\frac{\rho x}{1+dtx},\qquad
 E(x,y)=A(x+y)+Vxy-H.
$$
These are $f_{PB^m}$ and $f_{QB^m}$ and a symmetric equation. Direct
multiplication gives
$$
           E(Ux,Wy)=\frac{\rho E(x,y)}{(1+gtx)(1+dty)}.       \tag{1}
$$
Use $ag=bd$ in the multiplication. The identity after multiplication
by the two denominators has degree at most three in $t$ and is
bilinear in $x,y$. The checker also verifies it by interpolation.
By symmetry we have the analogous formula with $U,W$ exchanged
and $g,d$ exchanged. Call the two product maps $T_0,T_1$.

Put $\epsilon=10^{-14}$. For $|E|\le\epsilon$, isolation applies
since $|E-(x+y-H)|\le 3t$. On the first of its two products the
coordinates are at least $a,b$ respectively and
$E(a,b)=-\rho H$. Both partial derivatives exceed $1/2$ on the
square. Thus every negative value in this range has modulus
at most $\rho H$. Moreover if
$$
                   -\epsilon\le E\le\min(\epsilon,\rho/10)
$$
and $x=f_P(x_0), y=f_Q(y_0)$, then
$\lambda(x_0+y_0)\le 2\rho(H+1/10)<\rho$.
So $x_0,y_0<t$ and division by $t$ returns both to $C$.
The same reasoning applies in the other order.

Consequently the **whole** fiber $E=0$ on $C^2$ is coded by
the full shift on $T_0,T_1$, with one point per infinite string.
Indeed the preceding implication forces a return, and (1) proves
the converse by contraction. Different initial choices have
disjoint projections on either axis. Equivalently the first
coordinate is the Cantor set of $U,W$ and the second coordinate
is determined by the decreasing projectivity
$$
                    J(x)=\frac{H-Ax}{A+Vx}.
$$
Its derivative is bounded and bounded away from zero on $[0,1]$.
In particular the Hausdorff dimension of the fiber is
$$
            \frac{\log 2}{L+O(\rho)}\quad (m\longrightarrow\infty).
$$
For the upper bound cover by $2^j$ products of diameter at most
$(\rho\exp(O(\rho)))^j$ in the maximum norm. For the lower bound
two addresses which first differ at step $j$ are separated by at
least $c\rho^{j-1}$ on the first axis since $U',W'\ge\rho$.
The equal probability measure on addresses gives the result.

## A sum in actual past coordinates

The relation $E=0$ is also a sum equation for two **realizable**
pasts. This matters for using the examples in a width-splitting
test. Define $p_s(z)=z/(1+sz)$. In the raw continued-fraction
coordinate take as past the repeated word $PB^m$ on the first
axis and $QB^m$ on the other, ending at `3`. For their reversed
continued fractions $r_1,r_2$ in the sense of [the transfer](../2026-12-21-transfer/README.md),
both $r_i=r_*+O(t)$. In fact the shared reversed suffix contributes
$F_{(B^{\rm rev})^m}$, with derivative $O(t)$ on $[0,1]$ by the
two eigenvalues (transposition keeps them unchanged).

In the $Z$ coordinate the two past maps $p_{r_i}\circ Z^{-1}$
are positive affine changes of $p_s,p_{s'}$ with $s,s'=O(t)$.
The poles $-1/s,-1/s'$ are the repelling fixed points of $U,W$,
respectively. To see this in the original coordinate, let a
word matrix have rows $(a_0,b_0),(c_0,d_0)$. The reversed word
has the transposed matrix. Substitution of its positive fixed
point $r$ shows that $-1/r$ is the other fixed point of the
original one. Now (1) gives the conjugacy $JU=WJ$ as projective
maps. A conjugacy sends the repelling point to the repelling
point. Evaluation there in homogeneous coordinates gives
$V=A(s+s')+Hss'$, including a possible pole at infinity. Hence
$$
\begin{aligned}
 E(x,y)&=(1+sx)(1+s'y)\bigl[\Phi_m(x,y)-H\bigr],\\
 \Phi_m(x,y)&=(A+Hs)p_s(x)+(A+Hs')p_{s'}(y).
\end{aligned}                                                     \tag{2}
$$
Below we take $m$ sufficiently large. Each coordinate summand is
increasing and has derivative $1+O(t)$ uniformly. The physical
widths, measured in the summand coordinates, tend to 1 and the
normalized height tends to $H/2\in(.08,.085)$. A translation
of the height in this chart keeps the two pasts unchanged.

## Why the infinite fiber is not itself a marked spectral equation

There is also a formula using **integer** matrices in the original
tail variables. Write $X,Y$ for the matrices of $PB^m,QB^m$ with
determinant 1. They have equal trace $T\ge400$. Indeed their
traces agree for $m=0,1$ by [the check](ties.py), and satisfy
the common recurrence $T_{m+2}=53T_{m+1}-T_m$ since the block
has trace 53. Positivity of the entries gives the lower bound.
We have $\operatorname{tr}(XY^{-1})=2+e$, independent of $m$.
The relation on the two raw tails is given by the matrix
$$
         J_0=X+Y-T\,{\rm Id},\qquad
         J_0^2=(T^2-4-e){\rm Id}.
$$
Indeed after conjugation by $Z$, the two return matrices are the
ones in [the scale calculation](fine.md#2-effect-of-a-move-inside-a-string)
divided by $\sqrt{\rho}$. The common positive multiplier follows
from the determinant and the positive denominators on the original
interval. The formula for $J_0$ then gives the matrix of $J$ up
to a scalar. The second identity also follows from trace zero and
$\det(X+Y)=2+\operatorname{tr}(XY^{-1})$.

In particular this is a rational projectivity, but the absolute
value of its determinant is a nonsquare since
$(T-1)^2<T^2-4-e<T^2$. If it were an equation
$3+F_u(x)+F_v(y)=q$ on the raw tails after two arbitrary finite
digit prefixes, composing with those prefix maps would make
$z\mapsto q-3-z$ a rational projectivity. Then $q$ would be
rational, and the absolute determinant of every rational matrix
for the relation would be a rational square. The prefix matrices
have determinant of magnitude one. The contradiction applies
even to a purported agreement on three distinct contacts, since
they determine the projectivity. Thus passing from these limiting
charts to genuine marked words needs an additional argument.
