# Testing a second intersection using four finite words

Fix either graph and take $K=K_o$ at its all-2 state. Put
$$
 \gamma=[0;\overline{3}]=(\sqrt{13}-3)/2,\quad
 J(x)=-1/x,\quad p_r(x)=x/(1+rx).
$$
State B has a 3 loop. For words $U,V,P,Q$ from $o$ to B
require that $U,V$ have **opposite** length parity. Put
$$
 x=F_U\gamma,\quad y=F_V\gamma,\quad r=F_P\gamma,\quad s=F_Q\gamma.
$$
Define $L_W(z)$ to be the bottom coordinate of
$\left(\begin{smallmatrix}1&0\\z&1\end{smallmatrix}\right)
[W]\,(\gamma,1)^\top$. Define the particular projectivity $g$ by
$$
 p_s(g(X))=p_s(y)+a(p_r(X)-p_r(x)),\qquad
                  a=\left(\frac{L_U(r)}{L_V(s)}\right)^2 .   \tag{6}
$$
There is no parameter to optimize in (6). We have $g(x)=y$ and
$g(Jr)=Js$. The coefficients are in $\mathbb Q(\sqrt{13})$,
and the map has a representative of determinant 1 over this
field since $a$ is a square. In particular
$h=F_V^{-1}gF_U$ has a representative of determinant $-1$,
fixes $\gamma$, and $h'(\gamma)=-1$ by (6) and the opposite
parities. In coordinates sending $\gamma$ to infinity it has
the form $z\mapsto-z+c$. Thus it is an involution with trace
zero, also checked for the [short example](lock.json).

**Criterion.** Condition (H) is equivalent to the following.
For some radius $\rho>0$, every map (6) within that radius
of the identity has **another** intersection of $gK$ with $K$.
The only pair in the product of the two designated cylinders
giving contact is $(x,y)$. Hence only the complement of this
product needs to be tested.

### Why the specified contact is alone in its product

Write $r_U=F_{\operatorname{rev} U}(r)$ and similarly $s_V$.
For a tail $\gamma+z$ the difference of the $p_r F_U$ values at
$\gamma+z$ and $\gamma$ is exactly
$$
     \frac{(-1)^{|U|}}{L_U(r)^2}
        \frac{z}{1+(r_U/(1+r_U\gamma))z} .
$$
The analogue on the second side, opposite parity and (6)
show that a contact in this product requires
$$
  \frac{\xi-\gamma}{1+e(\xi-\gamma)}
     +\frac{\zeta-\gamma}{1+h(\zeta-\gamma)}=0,\qquad
  \xi,\zeta\in K_B,\quad 0<e,h<.8.                           \tag{7}
$$
All these tails exceed $.265$, and one not starting with 3
exceeds $.36$ by [the direct check](lock.py). Since
$.302<\gamma<.303$, a summand in the latter case is greater
than $.057/(1+.8\cdot.057)$. A negative summand has absolute
value less than $.038/(1-.8\cdot.038)$. Thus both tails start
with 3. Replace $U,V$ by $U3,V3$. Both $L$'s are multiplied by
$3+\gamma$, the graph states are unchanged, and (7) applies
again. Both tails equal $\gamma$.

### Proof of necessity

Under (H), every sufficiently small projectivity has contact
at each vertex, by [the projective
criterion](../2026-12-28-boundary-fibers/criterion.md).
Choose two disjoint cylinders in $K$, with prefix maps
$F_D,F_E$. Conjugating a sufficiently small projectivity by
either fixed map gives a small one at its end state.
Hence there are at least two contacts and the condition holds.

### From a failure of (H) to an isolated corner

By [the opposite-plane comparison](../2026-12-30-duality/planes.md)
and the projective criterion, on failure of (H) there are
projectivities arbitrarily near the identity which displace
$K$ and take some $Jr$ to some $Js$, with $r,s\in K$.
We may take $r=F_P\gamma$, $s=F_Q\gamma$ as specified above.
Such values are dense by strong connectivity and the 3 loop,
and the displacement condition is open. More explicitly the
maps taking $Jr$ to $Js$ near this point can be written
$$
                      p_s(g(X))=a p_r(X)+b
$$
with $a>0$, $a\to1$ and $b\to0$ as the maps tend to the identity.
Indeed $r-s\to0$ by compactness, and the conjugated map fixes
infinity. Keeping the affine parameters when approximating the
two points suffices.

For the fixed $r,s$, vary $a$ by an arbitrarily small amount
within the open set of displacements at $b$. We may assume
that **no two distinct pairs of cylinder endpoints** have the
same value of
$$
                    f_a(X,Y)=p_s(Y)-a p_r(X).                  \tag{8}
$$
There are only countably many excluded slopes, by injectivity
of each one-variable coordinate. Take an endpoint of the gap
of $f_a(K^2)$ containing $b$, nearest to $b$. This endpoint
is still close to zero since $f_a(X,X)$ tends uniformly to zero.
Every representation at that endpoint is by cylinder endpoints,
by applying the small-product and monotonicity argument of
[the selection proof](selection.md#corners-and-the-two-cycles)
separately at each representing pair. Thus there is only one.
We have an isolated corner and can stay as close as desired to
the identity by starting close enough and choosing all further
changes sufficiently small.

### Matching the derivative exactly

We detail the role of slope variation. In (8) changing $a$ to
$ca$, $c\to1$, multiplies all the first-variable differences
by $c$ and leaves all second-variable differences unchanged.
For a fixed previously isolated corner its extremal input pair
therefore remains the same for sufficiently small changes, and
the separation from other products persists. The level at which
we test the map always follows the value of the chosen input
pair. In a passage involving large powers in (1) of the
[selection proof](selection.md#localization-as-the-two-powers-grow)
use the old normalization, subtracting the new base value.
The only change is again a factor $c$ on the first-variable
differences (the second if the sides were exchanged). For
$c\to1$ the limit is unchanged, including the comparisons
with points outside the two repeated blocks. In particular no
rate relative to the sizes of those blocks is required.

Use that proof until the types are B,B with equal limiting
scales, or until the types differ. At the latter step the two
absolute partials at the new B,B corner, in its new coordinates,
have ratio tending to 1. For each choice of the large powers,
multiply the original slope by the quotient making the two
partials **exactly equal** at the new corner. This quotient
tends to 1. The strict comparisons for the mixed row therefore
persist. Fix one sufficiently late choice. We now have a B,B
corner with equal scales. In the case of equal types B,B from
the outset of this step, equality of limiting scales means
exact equality at the corner after the fixed exponent offset,
since the two multipliers coincide.

Repeat the B cycle equally many more times, and choose the
two arguments in the new product to be $\gamma,\gamma$ in
fraction coordinates. Call the two full prefixes $U,V$. The
normalized derivatives in the two variables at this pair
have absolute ratio tending to 1, also in fraction coordinates
since $Z_B'(\gamma)$ is the same on both sides. Multiply the
slope once more to equalize them there. The factor again tends
to 1. By the preceding argument the entire selected product
is still isolated. Its two coordinate directions in (8) point
the same way at the corner, so $|U|,|V|$ are of opposite parity.
Equality of the derivative magnitudes at $\gamma$ gives exactly
(6). By (7) the only contact in this product is the indicated
one. The other products cannot contribute. This proves the
contrapositive and the criterion.

### Scope of finite tests

For each quadruple, absence of any other contact can be certified
at a sufficiently fine finite level whenever it is true. Partition
outside the selected product by finite words, then compare the
sign of the cleared equation on enclosing rectangles. Compactness
and shrinking diameters ensure eventual strict signs if no contact
exists there. Conversely an unresolved rectangle at every depth
gives a true contact by compactness. The signs and trace-chart
norm comparisons against rational radii are quadratic-field
computations. This is an infinite criterion with finite witnesses
for individual failures. No bound on the lengths in the universal
condition, or on the depth for a second contact, follows here.
