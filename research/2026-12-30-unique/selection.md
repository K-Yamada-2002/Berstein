# Reaching two nearly equal scales

Fix either graph throughout this proof. Its one-sided sets are
$K_i\subset[1/4,4/5]$. The intervals for distinct next digits
are disjoint. The value set of a cylinder with word $w$ at $i$
is $F_w K_j$, $F_d(x)=1/(d+x)$, with $j$ the terminal state.
All states are live and the graph is strongly connected.
Both facts are checked in the
[graph construction](../2026-12-29-diagonal/threshold.py).
There is branching, so each cylinder set is perfect, and
cylinder diameters tend to zero.

Let $f$ be $C^1$ on the product of the two hulls, with both
partial derivatives nonzero everywhere. The initial sets may be
at unrelated states of this graph. Suppose a value $t$ at one
end of an open interval disjoint from the range on
$K_i\times K_j$ has exactly one representation. Include the two
outermost values. We will work within an arbitrary neighborhood
of that value.

## Corners and the two cycles

A small enough product of cylinders about the unique pair has $t$
as its minimum or maximum, by continuity and the adjacent gap.
In this product $t$ must occur at the appropriate pair of extreme
points, by strict monotonicity. The rest of the domain outside
this product is compact and its image is separated from $t$.
Throughout this argument such a pair will be called an isolated
corner. The isolation concerns competitors **outside** the
small product. The value is still accumulated by other values
of the product. Changing the sign of $f$ makes the corner a
minimum. Every new isolated corner can be treated in the same
way, keeping its neighborhood within the original one.

Continue each prefix to the extreme point by alternating
minimum and maximum choices. At the maximum the greedy digit
is the smallest available digit. [Following these paths](anchors.py)
from all states in both directions always reaches a maximum at
one of the following two states.

|type|cp35|nine|maximum word repeated|trace|discriminant|
|---|---:|---:|---|---:|---:|
|A|34|7|231113|102|10400|
|B|90|14|1333|53|2805|

The code checks the returns and reaches these states in at most
13 and 9 further digits, respectively. Use $X$ for a type,
$P_X$ for its word, $H_X,L_X$ for the maximum and minimum at
that state, $\bar H_X$ for the conjugate, and
$\Delta_X=H_X-\bar H_X$. If $c$ is the lower left digit-matrix
entry of $P_X$, this last number is the square root of the
discriminant divided by $c$. Define
$$
 R_X=\frac{H_X-L_X}{1-(H_X-L_X)/\Delta_X},\qquad
 Z_X(x)=\frac{H_X-x}{R_X(1-(H_X-x)/\Delta_X)} .
$$
The coordinate is smooth, decreasing, and takes the hull to
$[0,1]$. At the maximum the coordinate is zero. Use $C_X$ for
the transformed Cantor set. We have
$$
 Z_X F_{P_X}=\eta_X Z_X,\qquad
 \eta_X=\left(\frac{2}{\operatorname{tr}[P_X]+
                         \sqrt{\operatorname{tr}[P_X]^2-4}}\right)^2 .
$$
This follows from the fixed points of $F_{P_X}$ and its
derivative at $H_X$. In particular powers of the return are
exact dilations in these coordinates.

## Localization as the two powers grow

Absorb the prefixes reaching the maxima into $f$, using the
inverse coordinates on $[0,1]$. Thus an isolated minimum
is at $(0,0)$ and the two partial derivatives there are some
$a,b>0$. We denote the new function by $h$. Given integers
$m,n$ put
$$
  \lambda=\frac{b\,\eta_Y^n}{a\,\eta_X^m},\qquad
  h_{mn}(\xi,\zeta)=
   \frac{h(\eta_X^m\xi,\eta_Y^n\zeta)-h(0,0)}{a\,\eta_X^m}.
                                                               \tag{1}
$$
As $m,n\to\infty$ with $\lambda\to\lambda_0\in(0,\infty)$,
these functions tend to $\xi+\lambda_0\zeta$ in $C^1$ on the
unit square and on any fixed bounded rectangle of nonnegative
arguments. This uses continuity of the partial derivatives,
with no assumption about a rate.

A point in the original type $X$ set missing one of the first
$m$ copies has normalized distance $\xi>\gamma_X$ where
$\gamma_A=4.38,\gamma_B=2.29$. Indeed enumerate the first
different digit during the first cycle. Its cylinder has
minimum $Z_X$ greater than $\gamma_X\eta_X$ by the
[endpoint check](entry.json), field `outside` in millionths
of the ratio to $\eta_X$. After any $k<m$ full copies the
bound scales by $\eta_X^k$. Do the same on the other side.
Thus any corner in the repeated product with limiting value
$$
              0<s<\min(\gamma_X,\lambda_0\gamma_Y)           \tag{2}
$$
is protected from all such competing points for large powers.
For example when $\xi>\gamma_X$, monotonicity gives the
lower bound $h_{mn}(\gamma_X,0)\to\gamma_X$. Competing points
outside the original product were already separated.

### Equal types

For $X=Y$ subtract exponents and if necessary swap sides so
that $\sqrt{\eta_X}\le\lambda_0\le1$ exactly. Both powers can
still grow without changing the ratio. For type B, if
$\lambda_0=1$, this already gives the required product.
Indeed on all of $[0,1]^2$ both partials of $h_{mn}$ are positive
with the smaller global lower bound at least $.999$ times the
larger global upper bound. The whole image of the selected
product is isolated from the rest, since $1+\lambda_0$ is
strictly less than $2.29\lambda_0$ and $2.29$. The partials in
(1) in fact converge to 1 uniformly on the square. We may restrict
to any required neighborhood of $t$.

The other cases in (1) use the following finite checks of (2).

|types|range of $\lambda_0$|types at new corner|
|---|---|---|
|A,A|$[.0098,.31]$|different|
|A,A|$[.31,1]$|B,B|
|B,B|$[.0188,1)$|different|
|A,B|$[.006,.00602]$|B,B|

The two leftmost limits in the first and third rows are
below $\sqrt{\eta_A},\sqrt{\eta_B}$, respectively. At the new
corner we allow a reversal of the output sign. The A,A to B,B
row thus requires at most one more equal-type step. We impose
no requirement on its new scale ratio.

### Different types

Arrange $X=A,Y=B$. The log ratio of $\eta_A,\eta_B$ is
irrational. Positive powers cannot be equal, since the
quadratic fields $\mathbb Q(\sqrt{26}),\mathbb Q(\sqrt{2805})$
are different and the conjugates are the reciprocal units.
Density of the irrational rotation now allows $m,n\to\infty$
with any prescribed positive limiting ratio in (1).

In the last row take the corner of the product of words
`231113` and `133` with **larger** normalized coordinates.
Following the two minima of the fractions reaches the B maxima
after the words $U=2311133$, $V=133$. Put
$$
 d_U=|(Z_A F_U Z_B^{-1})'(0)|,\qquad
 d_V=|(Z_B F_V Z_B^{-1})'(0)|.
$$
[The check](entry.py) gives
$.006003656470\le d_U/d_V\le .006003656471$. Take
$\lambda_0=d_U/d_V$ in (1). At this corner the two absolute
partials in the new coordinates tend to $d_U,\lambda_0d_V$,
which are equal. Signs agree since both new words are odd.
Take a sequence of such corners and repeat the B cycle on both
sides equally many times after each. By (1) the resulting functions,
with signs chosen and a common positive normalization, tend to
$\xi+\zeta$ in $C^1$. Here the number of B repeats can be taken
sufficiently large at each stage to isolate the whole final product
as in the equal-type case (the ratios now tend to 1). This finishes
the selection in all cases.
In particular there is no assertion about matching the
exact ratios of two arbitrary cylinders at a finite depth.

## Reading the checks

[The interval list](entry.py) in `SWITCH` uses millionths.
In each row $(l,U,V,k)$ the next row gives the right end $r$,
included except for the last B,B row. Partition the Cantor sets by the first
continuant at least 32 for A and 5 for B. The partitions have
137 and 21 members respectively. Use the corner giving the
lower ($k=0$) or upper ($k=1$) end of the sum for the chosen
pair. At both $l,r$ the same side of this value strictly
excludes every other product rectangle. The inequalities
are affine in the ratio, so hold on the closed interval.
The only exception concerns exchanging `1211` and `133` in the
last B,B row. At 1 these two upper ends agree. If $x>y$ are
the two selected upper ends in normalized coordinates, the
difference is exactly $(1-\lambda_0)(x-y)>0$ below 1.
Here `open_end` is true and the recorded margin bounds this
coefficient and the other strict separations from below in the
sense that the margin multiplied by $1-\lambda_0$ is valid.
This also checks (2) and the greedy paths to the next states.
For the second and last rows of the displayed table the chosen
pairs are fixed, with $k=1$. [The output](entry.json)
records both entry paths, the counts on either side, and a
lower bound on the strict margin (with the stated factor) in units of $10^{-18}$. These margins
persist in (1) for sufficiently large powers. Within the chosen
rectangle the attaining pair is still exactly the designated
corner by monotonicity. Its uniqueness and the separation from
every other rectangle give a new isolated corner.

[The coordinate code](anchors.py) uses $Q=2^{55}$,
the [two-tick enclosures](../2026-12-30-chambers/radius.md#exclusion-of-all-other-directions),
and an integer square root for $\Delta_X$. For $0\le y<v$,
$yv/(v-y)$ increases with $y$ and decreases with $v$.
This gives rational enclosures for $Z_X$, rounded outward in
units of $10^{-12}$. The absolute derivative for a word $U$
from $X$ to B, with bottom row $c,d$, is
$$
  \frac{R_B}{R_X(c H_B+d)^2}
              \left(1-\frac{H_X-F_U(H_B)}{\Delta_X}\right)^{-2}.
$$
The two derivatives and their ratio are reported in the same
units. The 118,124 other rectangles counted per graph include
repeated comparisons for different intervals of ratios.
