# Distance to the opposite contact set

Here is a quantitative version of the geometric step for ordinary
fractions. Let $K$ be **any** nonempty compact subset of
$[1/4,4/5]$. Work in the trace-two chart
$$
          g_z=\begin{pmatrix}1+t&u\\v&1-t\end{pmatrix},\qquad
          z=(t,u,v),\qquad
          \|z\|^2=2t^2+u^2+v^2 .
$$
The involution $J(x)=-1/x$ acts by conjugation as the isometry
$z\mapsto(-t,-v,-u)$. Write $A$ for the union of all affine
planes $g_z(x)=y$ with $x,y\in K$ and $B$ for the corresponding
union with $x,y\in JK$. The equations are read after clearing
denominators, so one can take distances to these closed sets in
all of $\mathbb R^3$. On $\|z\|<1$ all matrices have positive
determinant since $|t^2+uv|\le\|z\|^2/2$. In this region $A,B$
give exactly the contact sets. Both contain zero.

For $0<R<1/2$ put
$$
  D(R)=\max_{\|z\|\le R}d(z,A),\qquad
  \Delta(R)=\max_{z\in B,\ \|z\|\le R}d(z,A).
$$
Here distance is in the chart norm. Then
$$
   \Delta(R)\le D(R),\qquad
   \frac{279}{400}D(R)\ \le\ \Delta(R+D(R))\ \le\ \Delta(2R).
                                                                  \tag{13}
$$
In particular the two functions have the same initial zero
interval, within the range under consideration. Equivalently, the
first possible radius of displacement can be tested by matrices
having **exact** opposite contact.

## Proof

In Euclidean coordinates $(\sqrt2t,u,v)$ the first plane has
normal $((x+y)/\sqrt2,1,-xy)$, from the equation
$$
                      (x+y)t+u-xyv=y-x .
$$
For any $r,s\in K$ the second plane with pair $Jr,Js$ has normal
$(-(r+s)/\sqrt2,rs,-1)$ by conjugation. The scalar product is
$$
       \tfrac12((x-r)(y-s)+(x-s)(y-r)).
$$
Its absolute value is at most $121/400$. Each normal has norm at
least one. This conservative bound is uniform in all four points.

Fix $z$ in the $R$-ball, choose a nearest $w\in B$ and take
one of its witnessing planes. The vector $z-w$ is perpendicular
to that plane. By the conjugating isometry,
$\|z-w\|\le D(R)$. Take a plane in $A$ realizing the distance
from $w$ to $A$. Then
$$
     d(z,A)\le \Delta(R+D(R))+\tfrac{121}{400}\|z-w\|.
$$
All choices exist by compactness or closedness. Maximizing and
using $D(R)\le R$ proves (13). The maxima over $B$ have the
same definition at the larger radii $<1$.

To see the exact assertion on zero intervals, if $\Delta$ vanishes
up to radius $R$, the two sets coincide in the open ball by
conjugation. Their common set is relatively open there, by the
[nearest point proof](balance.md#a-geometric-observation) applied
at any boundary point in the ball. It is relatively closed and
contains zero, so it occupies the ball, and closure gives $D(R)=0$.
Alternatively, for the open-ball statement, if $D$ first becomes
positive strictly below $R$, the continuity of $D$ gives a slightly
larger radius $h$ with $D(h)>0$ and $h+D(h)<R$, contradicting
(13). Continuity follows also from the 1-Lipschitz property of
distance and radial rescaling of balls.

This proof uses distance to a union, without counting or claiming
that the nearest plane is unique. In particular, for a displacement
of size $D(R)>0$ the pair on the opposite side can be chosen at
distance at most $D(R)$ from the given matrix, retaining at least
$279/400$ of the displacement.
