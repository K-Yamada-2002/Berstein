# A recursively generated family of exact right endpoints

Throughout, $\mathcal P$ denotes the [marked ternary model](README.md).
Both arms separately avoid `1313`, `3131` and `21312`. The central 3
is a maximum. The statements about endpoints and the boundary in this
file are for $\mathcal P$. We also obtain intervals in $L_3\cap M_3$.

Let $U_j=(12)^j1311$, $j\ge1$, and take **any** finite concatenation
$R=U_{j_1}\cdots U_{j_m}$, allowing the empty word. Use
$x=\sqrt3-1$, $\rho=(2-\sqrt3)^2$, $Y=F_{13}$ and
$D(t)=(t-x)/(t+1+\sqrt3)$ as [before](annuli.md). Define

$$
x_R=F_R(x),\qquad H_R=3+x_R+Y(x_R),\qquad
A_R=(F_R D^{-1})'(0)>0 .
$$

**Theorem.** Each $H_R$ is the right endpoint of a nondegenerate
component of $\mathcal P$. For an infinite sequence of indices the
corresponding $H_R$ converge along its initial segments to a boundary
point of $\mathcal P$ accumulated on **both sides** by gaps and
nondegenerate intervals. The set $E$ of these limits satisfies

$$
0.14686<\dim_{\rm H} E<0.14688 .
$$

The same dimension bounds hold on restricting the first index to
3, which places the resulting set inside the known ordinary interior
of $L$ and $M$. This is a limitation of the marked model.

All finite inequalities in this proof are checked in
[cascade.py](cascade.py), using rational numbers and $\sqrt3$ with
exact signs. The recurrence, height comparisons and padding have
separate checks as described in the [main record](README.md).

## 1. Normalization

Write $z=D(t)$. There are coefficients $b,b',p$ depending on $R$
such that

$$
F_R(t)=x_R+A_R\frac{z}{1+bz},\qquad
Y F_R(t)=Y(x_R)+p A_R\frac{z}{1+b'z},\qquad p=(4+x_R)^{-2}.
$$

We have $.0445=p_0<p<p_1=.0447$. Indeed $x_R$ lies between $x$ and
$F_{12}(.7914)$, since every nonempty $R$ starts with $(12)^j13$
and departs above $\overline{12}$. For the empty prefix,
$b=-1,b'=-(2-\sqrt3)$ and $A_R=2\sqrt3$. Otherwise
$0<b,b'<B_0=.375$. For a matrix with lower-row ratio $r=c/d$,
the corresponding coefficient is
$(r(1+\sqrt3)-1)/(1+rx)$. The last six letters are `121311`, so
$r$ belongs to the image of $[0,1]$ by the reversed six-letter word
for both $R$ and $13R$. Use these two rational endpoints.

In the $D$ coordinate the maps associated to the blocks are
$\psi_j(z)=\rho^j L(z)$ with $L=D F_{1311}D^{-1}$.
Put $d_0=.0012$, $a=L(0)$, $I_0=[0,d_0]$. The estimates include

$$
.0148<a\le L(z)<.0149\quad(z\in I_0),\qquad
\frac{A_{RU_j}}{A_R}=
\frac{\rho^j L'(0)}{(1+b\rho^j a)^2}<.0061\rho^j.
$$

The intervals $\psi_j(I_0)$ are strictly inside $I_0$ and disjoint.

## 2. Entry intervals on both sides

For nonempty $R$ the following intervals consist of marked maxima
and belong to $L_3\cap M_3$. Write the outward arms as
$\xi=F_R(\xi')$, $Y(\eta)=Y F_R(\eta')$. In the table the offsets
are $(T-H_R)/(A_R\rho^n)$.

| Family | $n$ | Prefix of $\xi'$ | Prefix of $\eta'$ | Offset interval |
|---|---:|---|---|---|
| A | $\ge1$ | $(12)^n1$ | $(12)^{n-1}11$ | $[-.038,-.0045]$ |
| B | $\ge1$ | $(12)^n13$ | $(12)^{n-1}111$ | $[-.009,-.0024]$ |
| C | $\ge0$ | $(12)^n132$ | $(12)^n11$ | $[.0095,.0108]$ |

After each whole block the suffix state is `1`. The pairs lead to
the same three rows as [the initial construction](annuli.md), with
the two arms exchanged for B. To see the simultaneous entry test, let
$V,W$ be the remaining suffixes after deleting the displayed powers
of `12`. Write $m=\rho$ for A and B, $m=1$ for C.
For offset $h$ the equation becomes

$$
\frac{D F_V(z)}{1+kD F_V(z)}
+\frac{(p/m)D F_W(w)}{1+lD F_W(w)}=h,
\qquad k=b\rho^n,\quad l=b'\rho^n/m .
$$

Here $z,w$ are the two raw free tails. Enlarge to
$0\le k\le B_0m$, $0\le l\le B_0$. After clearing denominators
and using the two fixed charts, each of the six entry inequalities
is affine in each of $k,l,p,h$ separately. All $3\cdot6\cdot16=288$
corner signs are strictly positive. Convex interpolation proves
the inequalities throughout. [Strict recurrence](cover.md) supplies
the two tails. The competitor at distance two is controlled by
$\xi\ge\eta$, equivalent to $\xi'\ge\eta'$ since $F_R$ is increasing.
The three strict prefix comparisons, the length-five bound for all
other 3's, and padding are just as in [the initial proof](annuli.md).
At the common limiting height take $\xi'=\eta'=x$ directly.

A and B overlap for the same $n$ and $.038\rho>.0024$ joins them
between successive scales. This gives

$$
[H_R-.038\rho A_R,H_R]\subset\mathcal P\cap L_3\cap M_3.
$$

For the empty word use the independently checked slightly different
offsets and starting indices of [the initial proof](annuli.md).

## 3. Which prefixes are forced?

Put $l_*=.0013$, $u_*=.0019$.
For every $R$ we prove two facts.

* Every marked realization of $H_R+A_R h$, $0\le h\le u_*$, can
  be oriented as above with both $\xi,\eta$ beginning in $R$.
* For $k\ge0$ all closed intervals
  $H_R+A_R\rho^k[l_*,u_*]$ are disjoint from $\mathcal P$.

For the empty prefix the first claim means that the two arms can
be written $\xi,Y(\eta)$ with $\xi$ beginning in `12`. This follows
from the first two digits and $J'=[.2637,.7914]$ as in the initial
proof, now checked up to $\beta+2\sqrt3\,u_*$. Maximality at the
mark implies $\xi\ge\eta$, hence $\xi'\ge\eta'$ after every
established common prefix.

Suppose first that the prefix is known and $h>0$. With
$z=D(\xi')$, $w=D(\eta')$ we have

$$
h=\frac{z}{1+bz}+p\frac{w}{1+b'w},\qquad z\ge w,\quad z>0.
$$

By the first departure above $x$, $\xi'$ starts with $(12)^n13$
for some $n\ge0$. Write $r=\rho^n$,
$U_0=D Y(.2637)$, $U_1=D Y(.7914)$,
$u=D F_{1311}(.7914)$ and $v=D F_{132}(.2637)$.
Then $rU_0\le z\le rU_1$. If $n\ge1$, the digit before `13` is
2, so `21312` and `1313` force the continuation to start with
`11`, 2 or 3. In particular $z\le ru$.

Let $l=-D F_{11}(.7914)$ and $h_0=-D(.2637)$.
If $\eta'<x$, then $w=-\rho^m V$ with $l\le V\le h_0$ by the first
departure below $x$. The case $m<n$ is impossible, since it gives

$$
h/r\le u/(1-\rho u)-p_0 l/(\rho(1+l))<0.
$$

For $m\ge n$, or if $w\ge0$, the bound $w\ge-rh_0$ gives

$$
u_*<\frac{U_0}{1+B_0 U_0}-\frac{p_1 h_0}{1-B_0 h_0}
\le h/r\le \frac{(1+p_1)U_1}{1-U_1}<l_*/\rho .
$$

Thus $h$ lies strictly between the excluded windows at scales $n$
and $n-1$, with the same lower bound when $n=0$. This proves
the second claim at the current prefix.

To pass from $R$ to $RU_j$ take a height
$H_{RU_j}+A_{RU_j}\delta$ with $0\le\delta\le u_*$. In the coordinates
at $R$ its offset satisfies

$$
.0154<
\frac{a}{1+b\rho^j a}+\frac{pa}{1+b'\rho^j a}
+\frac{A_{RU_j}}{A_R\rho^j}\delta
=\frac h{\rho^j}<.0156 .
$$

In particular $h<u_*$ and the induction hypothesis applies.
The preceding bounds and $.0156\rho<l_*$ force $n=j$.
If $\xi'$ lacks the full block then $z\le rv$, impossible as
$(1+p_1)v/(1-\rho v)<.0154$. If $\eta'$ lacks it, we also have
$w\le rv$. Indeed a departure above $x$ with fewer copies of `12`
would give $w>z$ by the digit order, and at the same scale the only
remaining continuations start with 2 or 3. A later departure has
$w/r\le\rho U_1<v$. Relative to $z=w=ra$, the largest possible
increase in the first term divided by $r$ is strictly smaller
than the loss in the second,

$$
\frac{u-a}{(1-\rho u)^2}
<\frac{p_0(a-v)}{(1+B_0\rho a)^2}.
$$

This contradicts $\delta\ge0$. Both prefixes therefore extend by the
whole block. This completes the induction.

It follows from the first two sections and the excluded windows
converging from the right that every $H_R$ is the asserted endpoint.
For nonempty $R$ the C intervals lie between successive exclusions
because $.0108\rho<l_*<u_*<.0095$.

## 4. Boundary limits and dimension

For an infinite sequence, its $D$-coordinate limit $z_\infty$ is
given by the nested maps $\psi_j$ on $I_0$. Let $E$ consist of the
corresponding heights $3+D^{-1}(z_\infty)+Y D^{-1}(z_\infty)$.
This transformation is bi-Lipschitz on $I_0$. The limit belongs to
$\mathcal P$ by the two equal outgoing arguments and the same
competitor checks, or by compactness. For each nonempty initial
segment $R$ it lies strictly above $H_R$ by an amount at most

$$
A_R(1+p_1)d_0/(1-d_0)<l_*A_R .
$$

The interval to the left of $H_R$ and a sufficiently small positive
excluded window are below that limit. On the other side one has
the excluded window at $k=0$ and the C interval at $n=0$.
All these distances tend to zero since $A_R$ tends to zero.
This gives the two-sided accumulation by intervals and by open
complementary components. In particular a fixed gap cannot account
for the windows all the way to the limit on either side.

Here is a direct dimension estimate. On $I_0$ the derivatives of the
maps $\psi_j$ are between $a_j=.006049\rho^j$ and
$b_j=.00605531\rho^j$. The two geometric series satisfy

$$
\sum_{j\ge1}a_j^{.14686}>1,\qquad
\sum_{j\ge1}b_j^{.14688}<1.
$$

These strict comparisons use $.07179676<\rho<.07179677$ and integer
powers. For the lower bound take finitely many indices still giving
a sum above 1, then increase the exponent slightly to $s$ keeping
that inequality. Put Bernoulli weights proportional to $a_j^s$.
Stop a word when the product of the $a_j$ first falls below a small
radius $r$. Its interval has length at least $|I_0|r\min a_j$ and
its mass is at most $r^s$. These intervals are disjoint by separation
of the first-level images. A ball of radius $r$ meets only a bounded
number of them, so the mass bound gives dimension at least $s$.
For the upper bound decrease the second exponent slightly, keeping
the sum below 1, and cover by all cylinders of a common length. The
sum of their diameters to this power decays geometrically.

Fixing the first index applies one bi-Lipschitz map to the whole
coordinate limit set. With first index 3 the largest height is below
$4.520771$, strictly inside the [ordinary interval](../2026-11-23-right-of-452/README.md).
Thus these boundary points can all disappear as boundaries on
allowing the full spectrum.

## 5. Another long component

For $R=U_1$, [35 additional entries](higher.txt) extend the left side
of the component of $H_R$ beyond the first C interval of the empty
prefix. The ordinary entry and competitor test checks 427 competitors
and reaches $4.52457937963722\ldots>H_R-.038\rho A_R$. Consequently

$$
\left[4.521750950322,
\frac{24933355}{5508074}-\frac{20117\sqrt3}{16524222}\right]
\subset\mathcal P\cap L_3\cap M_3 .
$$

The upper endpoint $4.524583446888098\ldots$ is exact for this
component of $\mathcal P$. Its left endpoint is undetermined.
The broader ordinary inclusion
[already stated in the pinned source](../../upstream/Markov_interior/old/PROOF.md)
also allows 4 and uses different tail constraints.
