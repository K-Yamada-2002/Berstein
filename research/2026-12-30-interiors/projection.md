# Intervals containing a given point of a sum

Use the [strict returning cover](../2026-12-28-projective/cover.md) for
the forbidden words `1313`, `3131` and `21312`. Let $K$ be the set of
$[0;a_1,a_2,\ldots]$ with $2a_1a_2\ldots$ legal. In the notation of
[the table](../2026-12-28-projective/ordinary.json) we start at state
3 (the state after a 2). Put
$$
 \alpha=[0;\overline 2]=\sqrt{2}-1,\qquad
 p_r(x)=x/(1+rx),\qquad 0\le r\le1.
$$

**Projection lemma.** For any $r,s\in[0,1]$ and nonzero real
$A,B$, write $D=\min(|A|,|B|)$. The range of
$$
              A p_r(x)+B p_s(y),\qquad x,y\in K
$$
contains the closed interval about its value at $(\alpha,\alpha)$
of radius $D/85000$. With radius $D/(4\cdot10^{12})$ we can
prescribe **either** strict sign of $x-\alpha$, or instead of
$y-\alpha$. For fixed parameters both displacements in this
second conclusion are bounded away from zero uniformly over
the interval.

We give separate small verifications of the two radii. All image
assertions for cells below use the [infinite continuation argument](../2026-12-28-projective/cover.md#why-an-infinite-continuation-exists),
including growth on both arms.

## Reduction to comparable coefficients

Let $F_u$ be the product of $F_j(x)=1/(j+x)$, with matrix
$\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ for
$u$ in reading order. Then
$$
 p_r(F_u x)=\frac b{d+rb}
     +\frac{(-1)^{|u|}}{(d+rb)^2}p_{(c+ra)/(d+rb)}(x).
$$
We may insert any number of copies of 2 on either arm, preserving
the state and the base point. Start with four copies on each arm
for the first radius or eight for the second. In each case the
new shape parameters are in a short interval $I$ about $\alpha$
verified below. Indeed $b=c$ for the repeated digit, and the
parameter update by a single digit 2 is $F_2$. These intervals
are invariant, also directly from $|F_2'|\le1/4$ and the stated
bounds for $\alpha$. Both absolute coefficients are now at least
$D/(c+d)^2$.

While the smaller magnitude is less than a third of the larger,
put one further 2 on the larger arm. That magnitude shrinks by
a factor in $[1/9,1/4]$. Until their order changes, the smaller
is unchanged. At a change of order the new ratio is greater than
$1/3$ and the larger is the old smaller. This process ends and the
final larger magnitude is at least $D/(c+d)^2$, with the original
four- or eight-digit denominator bound. Order the arms and divide by
the larger signed coefficient. Up to constants the expression is now
$p_r(x)+\sigma T p_s(y)$ with $1/3\le T\le1$, $\sigma=\pm1$,
$r,s\in I$. Record the signs and permutations for undoing the change.

## First radius

Take $I=[.413,.415]$, $c+d=41$. To hit
$h=.354(1+\sigma T)+z$, $|z|\le1/40$, clear denominators. The
bilinear matrix (with columns for the second variable and 1) is
$$
 H=\begin{pmatrix}s+\sigma Tr-hrs & 1-hr\\
             \sigma T-hs&-h\end{pmatrix}.
$$
With $C=C_3$ the chart at state 3, let
$$
 \begin{pmatrix}G&P\\Q&-Z\end{pmatrix}
   =(\operatorname{adj}C)^t H(\operatorname{adj}C)
                   \operatorname{diag}(\sigma,1).
$$
Using the notation for cuts, radii and $S=2^{32}$ of the cited
cover, [projection.py](projection.py) checks
$$
 W=P+Q>0,\quad \min(P,Q)>c_3W/S,\quad |G|<R_3W/S,\quad
 -\tfrac{10}{36}W+G(\tfrac{10}{36})^2<Z<
 \tfrac{10}{36}W+G(\tfrac{10}{36})^2 .
$$
Each scalar comparison is multi-affine in $r,s,T,z$, so the
[32 vertex checks](projection.json) suffice for the two signs.
All rows for this state pair, both signs and indices 3 through 11
contain the whole diagonal range $[-10/36,10/36]$. If $Q>P$
exchange them, multiplying $G,Z$ by $\sigma$, which preserves the
test. This gives a legal pair. Throughout $I$ we have
$|p_r(\alpha)-.354|<.001$. Thus a radius $1/50$ in normalized
units is enough for the assertion since $50\cdot41^2<85000$.

## Prescribed sign

Now $I=[r_0-e,r_0+e]$ with $r_0=.414213562373$,
$e=10^{-6}$, and $c+d=1393$. Check the equation
$$
            p_r(x)-z+\sigma T(p_s(y)-w)=0
$$
throughout $|z-z_0|,|w-z_0|\le e$, $z_0=.353553390593$.
For $r\in I$, $|p_r(\alpha)-z_0|<e/2$ by
[sides.py](sides.py). We may therefore take $w=p_s(\alpha)$ and
vary $z$ by $e/2$ about $p_r(\alpha)$. This proves the second
radius after undoing the normalization since $1393^2<2\cdot10^6$.

Here are the checks which allow either sign. Each line of
[moves.txt](moves.txt) proposes $\sigma,u,v,k,a,b$. For each of
$(U,V)=(u,v),(2u,2v)$, let $i,j$ be the states after $2U,2V$.
Put $m=(-1)^{|U|}$, $n=m\sigma(-1)^{|V|}$. Use the preceding
$H$ with $h=z+\sigma T w$ and form
$$
 m(F_U\operatorname{adj}C_i)^t H
             (F_V\operatorname{adj}C_j)\operatorname{diag}(n,1).
$$
The program evaluates its entries directly as constant and linear
terms in $T$, after positive scaling by $(10^{12})^3$. For the raw
columns $(X,Y)^t,(V_1,V_2)^t$ (including the last sign matrix),
the unscaled entry is
$$
 m(X-z(rX+Y))(sV_1+V_2)+
 m\sigma T(rX+Y)(V_1-w(sV_1+V_2)).
$$
Thus for the 16 corners in $r,s,z,w$ we can intersect exact
half-lines for the cell tests. Require positive $P+Q$ and use the
enlarged $Q/(P+Q)$ interval (add $10^{-5}$ at both ends), the
original mixed-coefficient bound, and the original diagonal band
$a,b$ in the stored row. For $k\ge12$ this is the exchanged row
with index $23-k$, so reflect the band about zero for $n=-1$.
All inequalities between corners follow by multi-affinity again.
The intersection uses the same parameters for both prefix pairs.
For each sign 14 intervals cover $[1/3,1]$ without gaps, including
both endpoints, as verified in [sides.json](sides.json).

For either pair both physical prefix images of $[1/4,4/5]$ are
strictly to one side of $\alpha$, at distance greater than $1/300$.
Prepending a 2 changes both sides because $F_2$ is decreasing and
fixes $\alpha$. Consequently either required sign on **one**
specified arm can be obtained even after undoing the initial
prefixes and permutation. These fixed prefixes have positive
minimum derivative magnitudes. This gives the uniform separation
for fixed input parameters, without claiming independent control
of both signs.

[inspect_sides.py](inspect_sides.py) verifies the listed ranges
a second way. For each end of each range it evaluates the equation
at the four pairs of 0 and 1 in the final coordinates (including
an exchange when needed), interpolates the mixed coefficient, and
uses [the second implementation of the enlarged cell planes](../2026-12-28-projective/planes.py).
It also compares both endpoints of each physical cylinder with
$\alpha\pm1/300$ by squaring. The 1,792 corners pass. This
cross-check does not use the interval extraction in `sides.py`.
