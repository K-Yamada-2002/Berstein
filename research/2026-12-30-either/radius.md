# Distances for the symmetric test

Take $K$ as in [the alternative](alternative.md), and put
$$
 \rho=\sqrt2-1,\qquad \alpha=\rho^2,\qquad
 Z(x)=\frac{1+x-\sqrt2}{1+x+\sqrt2},\qquad C=Z(K).
$$
We have $Z F=-\alpha Z$ and $Z(-2-x)=1/Z(x)$. For any $k>0$ take
$$
                   E_k=kC\ \cup\ 1/(kC)
$$
on the real projective line. For each **fixed** $n\ge1$ and
$k=\alpha^n$, stable contact at identity with $E_k$ is equivalent
to (H). Indeed case 2 of the alternative with $U=K$,
$V=F^{2n-1}K$ gives the two parts $K$ and $J F^{2n+1}K$.
Apply $F^n$, then $Z$, then multiplication by $(-1)^n$.
In particular the exponent used here starts at 1.

We work in the chart
$$
       g_z=\begin{pmatrix}1+t&k u\\-k v&1-t\end{pmatrix},
       \qquad \|z\|^2=2t^2+k^2(u^2+v^2).
$$
Use the infimum of $\|z\|<1/2$ with $g_z E_k\cap E_k=\varnothing$
as the radius $R_k$. Write $R_{k,q}$ if $K$ is replaced by $K[q]$,
the union of the true hulls of all cylinders stopped at the first
continuant $\ge q$. This is an **outer** approximation. As $q$
increases these radii decrease weakly to $R_k$, since any strict
displacement persists at some finite depth by compactness.
The chart and set have changed from the
[earlier radii](../2026-12-30-chambers/radius.md).

## Exact finite answer

Both graphs have the same formulas. Use
$$
 a=Z(-1+\sqrt{26}/4),\quad
 b_6=Z((-7+2\sqrt{26})/5),\quad
 b_{26}=Z((2380-2\sqrt{26})/3707),
 \qquad h_q(k)=\frac{b_q-a}{1-k^2 a b_q}.
$$

|$q$|number of hulls|range|$R_{k,q}$|
|---:|---:|---|---|
|6|28|$0<k\le .17160$|$\sqrt2\, k h_6(k)$|
|26|195|$0<k\le .02944$|$\sqrt2\, k h_{26}(k)$|
|26|195|$k=\alpha$|$R_\circ\in[.0215721859,.0215721860]$|

[The proof for the last row](exception.md) gives the exact expression
and four active pairs. In the first two rows the only limiting
directions, up to inversion, have $t=0,\ u=-v=h_q(k)$.
They have two active pairs, one on each side. **None of the three
rows is exact for the infinite set.** In particular
$$
  0\le R_k\le \sqrt{2}\,k\,(h_{26}(k)-.000003)
       \quad(0<k\le .17160),\qquad R_\alpha<.02099064 .       \tag{6}
$$

## Reduction to two ordinary intervals

It suffices to work with $\|z\|<.04$. All $x$ in the transformed
hulls lie in $[-.10,.125]$. The dilation by $k\le .1716$ puts
them within $.022$ of zero. Maps in the ball cannot send these
points to the reciprocal set, by direct substitution. The same
holds in reverse since group inversion is $z\mapsto-z$.
Within the first copy the equation of contact is
$$
         u=y-x-(x+y)t-xy k^2 v,\qquad x,y\in C.                \tag{7}
$$
For contact within the reciprocal copy exchange $u$ and $v$.
Indeed this is conjugation of the inverse by $z\mapsto1/z$.
In (7) the right hand side decreases strictly with $x$ and
increases strictly with $y$ in the ranges used, giving exactly
one closed interval for each pair of hulls.

Consider one of the first two rows. Set $b=b_q$, $D=b-a$,
$S_1=a+b$, $P_1=ab$. The distinguished pair of words is
`311`, `1113` at 6 and `31113`, `111321` at 26. Its transformed
minimum on the left and maximum on the right are $a,b$.
This follows by [greedy continuation](../2026-12-30-chambers/corner.py)
with alternating extremal direction, using the positive continued
fraction fixed point of the repeating block. These endpoints
are checked in [paired.py](paired.py).

## The lower bound

Suppose there were a displacement of norm at most the claimed
radius. Then $|u|,|v|\le\sqrt2\,D<.178$, $|t|\le kD$. For
the first test we may invert if necessary to take $u\ge0$.
We certify the following uniform covers for that variable.
For $|t|\le t_0$ cover from zero to the **lower** endpoint of
the distinguished interval, which itself gives coverage up to
$D-S_1t-P_1 k^2 v$. For $t_0\le |t|\le t_1$ cover $[0,L]$.

|$q$|$t_0$|$t_1$|$L$|upper bound $d$ on $D$|
|---:|---:|---:|---:|---:|
|6|.0045|.0216|.1235|.1256710|
|26|.001|.0037|.1212|.1255710|

In each row $t_1\ge k d$ and $t_0^2>k^2(d^2-L^2)$. Thus in
the second range of $t$ the two tests give $|u|,|v|>L$ and
the norm is too large. In the first range $u,v$ are nonzero.
Invert both variables together to assume $u>0$.

If $v>0$ as well, both variables miss their respective upper
endpoints on the high side. Adding the two strict inequalities,
$$
       (1+k^2P_1)(u+v)/2+S_1 t>D .
$$
Cauchy gives
$$
       \|z\|^2>\frac{2k^2D^2}{(1+k^2P_1)^2+k^2S_1^2}
                     >2k^2h_q(k)^2,
$$
since $S_1^2+4P_1<0$. If $v<0$, invert for the second test,
so the two $S_1 t$ terms cancel and
$$
                     (1-k^2P_1)(u+|v|)/2>D .
$$
This again contradicts the assumed bound. Equality in the limiting
norm requires $t=0,\ u=-v=h_q(k)$. For the limiting assertion
one may use the same proof for converging displacements since
all auxiliary bounds using $.178,t_1$ hold with strict slack
at the proposed radius (and $D<d$).

## Sharpness and a smaller displacement

Set $t=0,\ u=-v>0$. Inversion and exchange identify the two
tests. Contact reduces to membership in the range of
$$
                    f_k(x,y)=\frac{y-x}{1-k^2xy}.
$$
Its monotone directions are as in (7). The maximum on the
distinguished product is $f_k(a,b)=h_q(k)$. On all other products
$f_k-h_q(k)$ is separated strictly from zero uniformly for
$0\le k\le.1716$. Thus increasing $u$ slightly gives genuine
displacements. The same check for $q=26$, with the distinguished
product subdivided to continuant 150, shows that the entire band
$$
                 [-.0000030,-.0000023]
$$
is omitted by $f_k-h_{26}(k)$ on the true product. This gives the
first upper bound in (6). It also improves on the result for $q=6$,
since $f_k(a,\cdot)$ strictly increases and $b_{26}<b_6$.

## Verification of the bounds

[paired.py](paired.py) produces [these records](paired.json).
The [input endpoints](../2026-12-30-duality/images.py) in units
$1/Q,\ Q=2^{55}$ are within two units of the true endpoints before
applying $Z$. For $S=10^{14}$ the code uses $\lfloor S\sqrt2\rfloor/S$
and floors the transformed result at scale $S$. Three units at
this scale cover the error. Indeed on $[1/4,4/5]$ both partial
derivatives in $x$ and $\sqrt2$ of the expression for $Z$ have
absolute value less than one. The derivative bound also holds
on a small neighborhood.

* `chain` uses inward endpoints. For a tile in $t$, take the
  maximum of each lower endpoint in (7) over this tile and
  $|k^2v|\le .178\,k_{\max}^2$ rounded upwards. Take the minimum
  of the upper endpoint. Both are affine calculations. Merge the
  resulting nonempty intervals starting from zero. The target
  in the middle range is the maximum over the same box of
  the lower endpoint of the **inward** distinguished interval.
  In the outer range it is $L$. A failed check bisects the tile
  and requires both halves. This took at most 40 terminal tiles
  in each test.
* `side` uses the cleared expression
  $$
    (y-x)(1-k^2 ab)-(b-a)(1-k^2xy).
  $$
  It is affine in $k^2$, so both extremes of that parameter
  suffice. At fixed $k^2$ each of the four partials has magnitude
  below 2. Thus 32 ticks cover all endpoint errors, and integer
  division is rounded outwards. For products other than the
  distinguished one we obtain either an upper bound below
  $-5\cdot10^{-5}$ or a lower bound above $4.5\cdot10^{-6}$.
  For the 96 subproducts in the last test the bounds are below
  $-3.01\cdot10^{-6}$ or above $-2.29\cdot10^{-6}$. The product
  of the two denominators lies in $(.999,1.001)$ throughout.
  These comparisons prove the separation claims, including both
  endpoints of the omitted band.
