# One shape can be fixed in the Schecker test

This changes coordinates for the **same target equation** and gives
a smaller grid and an exact successor test. The [automatic entry
argument](#automatic-entry-for-closed-boxes) works even if successors
land on faces. We do not have a closed family at 4.2.

Use the [three-ban chart](https://github.com/K-Yamada-2002/Berstein/blob/efb51a929c03c71fae419a16aa1c85601997d61c/research/2026-12-13-moving-bands/README.md) for
`131,32313,31323`. Keep the context, last two digits and parity
labels on each arm. For a fixed left label let $a$ be the continuation
minimizing the placement, $\epsilon$ its orientation and $r=C/D$
its shape. For a fractional tail $x$ put

$$
 X=\epsilon(x-a),\qquad h=\epsilon r/(1+ra),\qquad
 P_h(X)=X/(1+hX).
$$

Then $X\ge0$ and $P_h(X)$ is precisely the displacement measured in
units of the absolute derivative at $a$. On the right use $Y,g$
in the same way. With derivative ratio $\lambda>0$, the original
question for one target $t$ is

$$
 P_h(X)+\lambda P_g(Y)=t. \tag{1}
$$

Here the two coordinates $X,Y$ range over compact sets depending
only on the two labels. We can work with their full hulls when
checking the transformations.

## The identity

Choose a new left coefficient $m$ and set
$\delta=m-h$, $d=1+\delta t$. Provided $d>0$ and the new denominators
are positive, (1) is equivalent to

$$
 P_m(X)+\mu P_b(Y)=z,\quad
 b=g-\frac{\lambda\delta}{d},\qquad
 \mu=\frac{\lambda}{d^2},\qquad z=\frac{t}{d}. \tag{2}
$$

Indeed, after clearing denominators the matrix of (1) in coordinates
$(X,1)$ and $(Y,1)$ is

$$
 M(h,g,\lambda,t)=
 \begin{pmatrix}
 g+\lambda h-thg & 1-th\\
 \lambda-tg & -t
 \end{pmatrix}.
$$

Direct substitution gives $M(m,b,\mu,z)=M(h,g,\lambda,t)/d$.
This preserves every solution pair, including endpoints. In
particular the choice of $m$ can depend on the side labels.
The three remaining parameters include the target. A change of
$t$ generally moves both $b$ and $\mu$.

## A finite grid covering the old parameter range

For each of the 26 labels $i$ write $I_i$ for an outward enclosure
of $h$, with midpoint $m_i$ and length $\Delta_i$. Let $W_i$ be
the audited upper bound for the corresponding displacement width.
Use $P=509/500$ and $R=P^{155}$. Any original
$\lambda\in[R^{-1},R]$ and $0\le t\le W_i+\lambda W_j$ are allowed.

Exchange arms, replacing $(\lambda,t)$ by
$(1/\lambda,t/\lambda)$, if $\lambda\Delta_i>\Delta_j$.
In the resulting order take $m=m_i$. Set

$$
 H=\min(R,\Delta_j/\Delta_i),\qquad
 E=(\Delta_i W_i+\Delta_j W_j)/2.
$$

Then $|\delta t|\le E$ by the ordering rule. The rational
[checker](atlas.py) gets $E<1/20$ for every pair. Thus

$$
 \frac{1}{R(1+E)^2}\le\mu\le\frac{H}{(1-E)^2}.
$$

This leaves only the bins $[P^k,P^{k+1}]$ meeting the displayed
interval. Within one of them $b$ belongs to $I_j$ enlarged on
each side by

$$
 \frac{\Delta_i}{2}
 \min\!\left(\frac{H}{1-E},P^{k+1}(1+E)\right),
$$

using $\lambda/d=\mu d$. All the resulting coefficients lie
strictly between $-1$ and $1$, so (2) is valid on both hulls.

Split this enlarged interval into equal parts. If the old raw shape
cuts had integer endpoints $l,u$ at scale $U=2^{48}$ and $\bar a$
is an upper bound for the right anchor, take the ceiling of the
length divided by

$$
 \frac{\lfloor(u-l)/8\rfloor-1}{U(1+(u/U)\bar a)^2}.
$$

By the mean value theorem and the verified outward rounding at
the two ends, this is a lower bound on the length of each original
eighth after conversion to the $g$ coordinate. The new $b$ steps
are therefore no larger than that bound.

| Stored indices before target subdivision | Count |
|---|---:|
| [Reached eighths](../2026-12-13-successor-ranges/access.md), with arm exchange | $182^2\cdot155=5,134,220$ |
| Ordered label pairs with their new ratio bins | 106,046 |
| After adding the remaining coefficient cuts | **1,117,399** |

The last number already includes both possible orders after
choosing the fixed coefficient. The largest grid has 17 coefficient
pieces per label pair and ratio bin. Across the whole chart
$-158\le k<157$. The cover includes even the old shapes missed by
the seven-digit reachability test. The reduction of about 78.24%
is in parameter slots. It does not imply the same reduction in
runtime, or that every old table is closed on these new boxes.
The reduced coordinates include extra equations and a fixed target
atom in (1) need not be a fixed atom in (2).

[Exact counts](atlas.json) · [Enumeration](atlas.py).
The generator `charts` yields the two labels, ratio bin, lower and
upper coefficient cuts and the number of equal parts. It does not
materialize a table of claimed intervals.

## Testing a successor with linear inequalities

Normalize $N=M(m,b,\mu,z)/\sqrt\mu$, so $\det N=-1$.
Composition with a continued fraction word on the left or right
acts by $N\mapsto U^\mathsf{T}NV$, where $U,V$ map the new signed
tail coordinates back to the old ones. Explicitly for a left word
$w$, use the matrix of $F_w$ conjugated by the two changes
$X=\epsilon(x-a)$ at the old and new states. Its determinant is
$+1$ because the parity updates, and its denominator is positive.
The analogous statement holds on the right. Exchanging arms is
transposition. No repeated parameter fitting is required.

Write the resulting matrix as
$\left(\begin{smallmatrix}A&B\\ C&D\end{smallmatrix}\right)$
and let $m'$ be the chosen fixed coefficient in the successor. Put
$s=B-m'D$. For $s>0$ the child coordinates are exactly

$$
 \mu'=s^{-2},\qquad b'=(A-m'C)/s,\qquad z'=-D/s .
$$

Indeed these three identities follow from the entries of $N$,
and the last remaining identity follows from the determinant.
Membership in a fixed child box is consequently a list of **linear
inequalities** on the entries. For example, for cuts $b_0,b_1$,
$z_0,z_1$, $\mu_0,\mu_1$ test

$$
 b_0s\le A-m'C\le b_1s,\qquad z_0s\le-D\le z_1s,\qquad
 1/\sqrt{\mu_1}\le s\le1/\sqrt{\mu_0}.
$$

One may also allow target ends affine in $b'$.
For a proposed single successor over a rectangular parent piece
put $v=\sqrt\mu$ and multiply all inequalities by $v>0$.
For fixed $v$ they are separately affine in $b,z$, hence it
suffices to check their four endpoint pairs. At each pair only a
quadratic in $v$ remains. For a nonnegative lower bound check
the two ends and also the vertex when the quadratic is convex
and its vertex belongs to the interval. This is a sufficient test
on each piece of a parent cover. The pieces must still cover the
whole claimed domain. The enumeration above only checks the grid
size and its enclosures.

## What a closed cover would prove

Fix finitely many compact sets of these normalized matrices with
their two labels. Require a real zero in the product of the two
signed tail hulls at every matrix (a corner test). Suppose each
point has some successor in the family, using a legal pair of
words with positive total length. Then **each equation has a zero
in the actual two Cantor sets**. This assertion needs no strict
inequality on the edges.

Indeed follow successors, unfolding arm exchanges. Each finite path
has a zero in its product of cylinders by pulling back a real zero
at the end. For $f(X,Y)=AXY+BX+CY+D$ at any zero,
$$
 f_X f_Y=BC-AD=1 .
$$
Thus the two absolute partial derivatives and their ratio are
bounded above and away from zero throughout the compact family.
At a pulled-back zero the ratio changes by the ratio of the two
absolute derivatives of the prefix maps. Clearing denominators
does not affect this rule since terms multiplying the value of
$f$ vanish there. If just one prefix grew without bound, its
derivative would tend uniformly to zero and the other would stay
bounded away from zero, a contradiction. Both cylinders therefore
shrink to points. The limiting pair is legal and is a zero.

## Automatic entry for closed boxes

For the three bans above, suppose we have such a **nonempty** family
of closed rectangular boxes in $(b,\mu,z)$, all three widths positive,
with a fixed pivot per box, $\mu>0$, and positive denominators in (2)
on the hulls. Assume a finite menu of successor words. Then

$$
 \{21/5,17/4,30/7\}\subset\operatorname{int}(L_3\cap M_3).
$$

The conclusion is conditional on finding a closed cover. **Edges may
land on faces.** There is no demand for a margin on the successors,
rational cuts, or a direct physical entry. The same statement holds
using $\sqrt\mu$ instead of $\mu$. The extra work compared with the
[earlier entry test](../2026-12-13-successor-ranges/access.md) is
that $b$ combines two shapes with the target and ratio.

### Which interior point would suffice?

Call a shape admissible for a label if it is
$F_{\mathrm{rev}(u)}(\tau)$, where $\tau=[0;\overline 2]$ and
$u$ is a legal word of length at least four with the required final
context and last two digits. We can choose signs independently,
as in the [one-band lemma](https://github.com/K-Yamada-2002/Berstein/blob/efb51a929c03c71fae419a16aa1c85601997d61c/research/2026-12-12-period12/near/returns.md#one-band-would-suffice).
For a pair of such shapes take their coefficients $h,g$ in (1).
At fixed $\mu,z$ solve the change of variables backwards. Put
$\delta=m-h$ and $D_*=1-\delta z$. For $D_*>0$ the condition to
obtain the given box coordinates is
$$
 b=\Phi(h,g)=g-\frac{\mu\delta}{D_*},\qquad
 \lambda=\frac{\mu}{D_*^2},\qquad t=\frac z{D_*}.
 \tag{3}
$$
In particular $\Phi_h=\mu/D_*^2$ and $\Phi_g=1$.

It suffices that **$b$ alone** land strictly between the cuts of a
box, with $\mu,z$ anywhere in their closed intervals. Indeed, move
$\mu,z$ slightly into the interior, preserving strictness by (3).
By continuity of (2) there is now an open product of original
shape, ratio and target intervals mapping into the box. Returning
to the uncentered placements
$\epsilon_1 P_r(x)+\lambda_0\epsilon_2P_s(y)$ is a continuous
invertible change of ratio and target for given shapes, by positive
scaling and translation. Shrink the product to keep a common
compact target interval of positive length. Prefix each of the two
words by sufficiently many twos. The entire reversed shape cylinders
then fit in the shape neighborhoods since $F_2^n([0,1])$ shrinks
to $\tau$. No ban starts with 2 and the last four digits already
determine the continuation language. The realized zeros proved
above now give exactly hypothesis (4) of the one-band lemma.

### Late equations are close to admissible shapes

Start at any point of any box and follow successors. Compose the
two original placements with the appended words, retaining the
original denominators throughout. At a later step subtract their
values at the new minimizing anchors and divide by the positive
absolute left derivative there, as in (1), interchanging sides as
needed. Clearing the numerator and normalizing to determinant $-1$
gives exactly the reached matrix. These operations only multiply
the pulled-back numerator by a positive constant, removed by the
normalization. The sign on each arm changes with the parity of
the appended word.

For example let the original left denominator in the raw tail be
$D(x)=1+m\epsilon(x-a)$ and the bottom row of the appended word
$u$ be $(c,d)$. At the new anchor $a'$ with sign $\epsilon'$,
the coefficient of the displacement is
$$
 h'=\epsilon'\left(
 \frac{c}{ca'+d}+\frac{D'(F_u(a'))}{D(F_u(a'))}F_u'(a')\right).
$$
This is the signed logarithmic derivative of the linear denominator
$(cx+d)D(F_u(x))$. The second term tends to zero. Replacing $D$
by $1+\tau x$ therefore changes $h'$ by $o(1)$ and gives exactly
the coefficient for the admissible shape $F_{\mathrm{rev}(u)}(\tau)$.
The same holds for the other arm.

The ratio $\lambda$ of the composed derivatives at the two new
anchors stays bounded above and away from zero. At a zero this
follows from the partial derivative bound above, since the partials
are the placement derivatives times a common factor. Moving to
the anchors changes each by a bounded factor since $0\le c/d\le1$
and the original denominators are bounded above and away from zero.
All bounds are uniform by finiteness and compactness. At the new
box, using $h,g$ for the coefficients just computed, the top-right
entry minus $m$ times the bottom-right entry of the reached matrix is
$(1+(m-h)t)/\sqrt{\lambda}=1/\sqrt\mu$. Thus (3) applies with
$D_*=\sqrt{\mu/\lambda}$ uniformly bounded away from zero. On a
uniform neighborhood of these coefficients both partial derivatives
of $\Phi$ are bounded above and away from zero.

### If entry failed, the arms would have too few possible words

Suppose no point of the kind in (3) enters a box with $b$ strictly
inside. Write $w>0$ for the smallest box width in $b$. At a late
step replacing both coefficients by those of the actual reversed
words with past $\overline 2$ changes $b$ by $o(1)$. Fix $k\ge4$
large enough that even replacing the earlier past of either arm
arbitrarily while preserving its last $k$ digits changes the new
$b$ by less than $w/4$, staying in the above neighborhood. This is
possible by uniform contraction of the reversed cylinders.

Fix any $N>k$. Consider either arm at any sufficiently late step,
and its final $N$ digits. Order all legal $N$-digit words having
the same last $k$ digits by the value of the reversed fraction with
past $\overline 2$. The actual $N$-digit word must be **first or
last**. Indeed distinct reversed $N$-digit cylinders on the invariant
interval $[1/4,4/5]$ are disjoint with positive separation for fixed
$N$. If the word were neither extreme, replacing the arm by one
of these finite words with past $\overline 2$ would allow changes
of either sign from its current admissible shape, bounded below
in absolute value by a positive constant depending on $N$. These
changes preserve its label apart from the freely chosen sign. Use
the original sign. The shape-to-coefficient derivative in absolute
value is $(1+ra)^{-2}$, and both partials in (3) are positive.
Thus $b$ could be moved either way by a distance bounded below for
fixed $N$ and less than $w/4$. Move toward the farther cut from the
original reached $b$. For late enough steps the $o(1)$ error is
smaller than the available motion. This would put $b$ strictly
inside, a contradiction. The argument works on **both** arms,
including when their order changes.

Let $L$ bound the number of digits appended on either arm in one
step. At step ends there are at most $2\cdot 3^k$ possible final
$N$-digit words on either arm. Any sufficiently late block of
length $H=N-L>0$ occurs in such a word. Use the first step reaching
its end, which overshoots by at most $L$. Thus there are at most
$C=2(L+1)3^k$ possible such blocks, independently of $N$.
Choose $N$ so large that $C^2<\varphi^{2H}$, where
$\varphi=(1+\sqrt5)/2$. After any fixed initial pair of prefixes
past the exceptional portion, the next $jH$ digits on both arms
have at most $C^{2j}$ choices. The range of sums in the starting
placements for each choice has diameter $O(\varphi^{-2jH})$
by continuant growth and bounded derivatives. The union has
length zero as $j\to\infty$, even on taking the countable union
over initial prefixes. But fixing $b,\mu$ in a starting box realizes
a whole interval of $z$ in those very placements. This contradiction
proves automatic entry.

## A test at the actual 4.2 equation

Use raw tails after `11 / 11` and write $q=21/5$. The equation
$F_{11}(x)+F_{11}(y)=6/5$ has normalized matrix
$$
 N_*=\frac15\begin{pmatrix}4&3\\3&-4\end{pmatrix}.
$$
At pivot $m=1/2$ this is the point $(b,\sqrt\mu,z)=(1/2,1,4/5)$.
Among the $67^2$ pairs of legal four-digit extensions the ones
satisfying $U^\mathsf{T}N_*V=N_*$ are exactly

```text
1112 / 2111     1122 / 2211     1132 / 2311
2111 / 1112     2211 / 1122     2311 / 1132
```

They concatenate freely. All bans have length at most five, so
the pairwise check and the initial `11` check suffice. Following
these extensions forever realizes $q$, with every other height
at most 4.19761. There are also [other solutions](fiber.md).

Let $B_r$ be the closed cube in these raw coordinates about this
point with radius $r$ in the maximum norm. For **each** of these
six successors the image of $B_{0.000001149025}$ lies strictly
in $B_{0.001}$. The same assertion fails with input radius
$0.000001149026$. For `2311 / 1132` increase $b,z$ by that radius
and decrease $\sqrt\mu$ by it. The child exceeds the upper target
cut. [Rational tests](blocks.py) · [Slacks and counterexample](blocks.json).
This checks one step on whole boxes, with a larger box at the end.

**Why these returns alone cannot close a neighborhood.**
For physical height $q+e$ with the same prefixes the initial matrix
is $N_*-e\,p p^\mathsf{T}$, $p=(1,2)^\mathsf{T}$, still of
determinant $-1$. After any product of returns fixing $N_*$ it is
$$
 N_*-e\,(U^\mathsf{T}p)(V^\mathsf{T}p)^\mathsf{T}.
$$
Here $U,V$ are the full appended word matrices. Transposition
just exchanges arms. The same argument works for returns fixing
$N_*$ up to sign, allowing the whole matrix to change sign.
The perturbation is unbounded along any infinite such path if
$e\ne0$, by nonnegativity and continuant growth on at least one
arm. Thus no compact family using only those returns (in the raw
coordinates at return times) can handle even one nonzero physical
displacement indefinitely. A subsequent move away from the exact
return equation is essential. This leaves open both ordinary
Schecker covers and covers in the reduced coordinates.
