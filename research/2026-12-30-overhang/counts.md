# Counts with a prescribed continuation

Use one of the three original graphs. In a pair of cylinders,
measure widths **after** applying the two summands of the
projection. At each step subdivide the larger width by all
legal next digits, allowing any rule for equal widths. Even
an obligatory digit counts as one step. Keep the pairs whose
closed sum hull contains the target. A pair at step $D$ survives
$J$ further steps if it has a kept descendant at step $D+J$.
We call the following two additional requirements the middle
and ratio tests:
$$
 \frac1{10}\le \frac{z-l_1-l_2}{w_1+w_2}\le\frac9{10},
 \qquad \frac13\le\frac{w_1}{w_2}\le3,                       \tag{13}
$$
where $l_i,w_i$ are the two left endpoints and widths and $z$
is the height. Neither restriction is imposed at intermediate
steps.

Here are two obstructions. The first varies actual periodic
pasts slightly. The [second](fixed.md) keeps the two pasts
equal and fixed. In both cases the normalized root height is
between .08 and .085, the projection misses the target on the
**whole** product, and the counted pairs even have different
prefixes on each separate axis.

## 1. Nearly exponential counts

**For every fixed $p\ge1$**, all sufficiently large integers $D$
and any $0\le J\le D^p$, one can retain at least
$$
                  \exp(c_p D/\log D)
$$
pairs surviving $J$ further steps, for some $c_p>0$.
The two physical widths are comparable by a fixed constant.
For a step $D'\le D$ with $D-D'=O_p(\log D)$, the same lower
bound holds with (13) and survival through step $D+J$. The
projection has realizable periodic pasts converging to $r_*$
and root width ratio tending to one.

### Two estimates for completed blocks

Use row 2 of [the charts](charts.md) in
[the exact construction](mirrors.md). For a product word of
$k$ blocks put $N_k=k(8+4m)$, the number of digits on each
axis. Let $S_\sigma=D_\sigma(0,0)$ from [the radius proof](radius.md).
After composing the two individual summands of $\Phi_m$ with
the respective prefixes, **each** has derivative
$$
                   S_\sigma(1+O(\rho))                       \tag{14}
$$
on the whole unit interval, independently of $k$. For a proof,
differentiate (5) at any exact contact. The derivatives of the
factor multiplying $E$ drop out. Both partial derivatives of $E$
are $1+O(t)$ and the same is true of the derivatives of the
original summands. This proves (14) there. The oscillation of
the logarithm of either prefix derivative is $O(t)$ by geometric
summation of the one-step distortions. Since $t=\rho/\lambda$
this gives (14) everywhere. In particular the widths of the two
completed cylinders are nearly equal regardless of the choices
of preceding bits.

At target $H$ the residual height, after subtracting the two
values at zero of those composed summands and dividing by
$S_\sigma$, is $H+O(\rho)$. This follows from (2) and (5)
at $(0,0)$. It remains so for $H-d_n$ provided $k\le n-1$
and (8) holds, by $d_n/S_\sigma=O(p_-^{n-k})$.

### Split positions near a completed block

The last digit of $B$ is forced at context reached by `313`,
and the hull at `31` has width more than 90 times that at $B$.
See `model` and `greedy` of [the checker](ties.py).
Before the final $B$ the two partial coordinate maps have
log derivative oscillations $O(t)$ for $m$ large. In fact on
the last block they use $f_P$ or $f_Q$ evaluated on
$\tau^{m-1}[0,1]$, and the earlier complete prefix has the
bound used in (14). Thus on either axis the width two digits
before completion exceeds 80 times its completed width.
One digit before completion the width is unchanged. By nested
hulls and (14), the greedy subdivision must reach the pair
$(N_k-1,N_k-1)$ at step $2N_k-2$ before advancing either side
further. This argument holds on any of the proposed paths as
long as it remains in the tree.

Starting there, use orientation $(P,Q)$ at the next block.
An offset $-1$ has the same hull as offset 0. At step $2N_k+r$
the checked offsets on the two axes are as follows.

|$r$|next row|offsets|
|---:|---:|---|
|4|3|$(2,2)$|
|5|2|$(3,2)$|
|6|2|$(3,3)$|
|7|2|$(4,3)$|

Here the row 3 option is for the separate construction in
[the fixed chart](fixed.md). For each line, the comparison uses
the $H$ of the **next row**. The checker allows $10^{-10}$ error
in each normalized hull endpoint and the residual height, takes
both continuations whenever it cannot separate the widths, then
checks (13) even at those errors. In our application the errors
are $O(\rho)$ from (14) and the residual estimate, so this
suffices as $m\to\infty$.

### Selecting the parameters and keeping the paths

Choose $m$ minimally with $\rho\le D^{-p-2}$, so $m=O_p(\log D)$
and $m\to\infty$. Put
$$
 k=\left\lfloor\frac{D-5}{2(8+4m)}\right\rfloor,\qquad
 D'=2N_k+5,\qquad n=D+J+2 .
$$
Then $k\to\infty$, $k\gg_p D/\log D$ and $n$ satisfies (8).
Use the missing height $H-d_n$. At the end of any $n-1$ full
blocks it is strictly inside the sum hull. Indeed the residual
height tends uniformly to $H\in(.16,.17)$ in units in which
both widths tend to one. Every ancestor also contains the target
in its hull. As $n-1>D+J$, a greedy path along these prefixes
is therefore kept at least through step $D+J$, even if the
subdivision always chooses the same axis. Allow arbitrary first
$k$ bits, then use zero bits. The $2^k$ distinct pairs reach
the indicated offsets at step $D'$ and remain distinct at $D$.
For general steps the width ratio stays bounded in both directions.
There is a common positive lower bound for the relative width of
a legal digit child. This follows from the finitely many positive
state widths, past shapes in $[0,1]$, and the derivative formula
for a continued-fraction prefix, proportional to $(1+rx)^{-2}$.
Only the wider side is split. This proves the assertions.

## 2. A lower bound in tubes, for all small scales

Put $\Lambda=\log(1/\eta)$. For all sufficiently small $\eta$
there is a disjoint level and also a boundary level, in the same
chart $\Phi_m$ as each other, for which
$$
 N_\eta\{(x,y)\in C^2:|\Phi_m(x,y)-z|\le\eta\}
 \ \ge\ \exp\left((\log 2-o(1))\frac{\Lambda}{\log\Lambda}\right).
                                                                    \tag{15}
$$
Here $N_\eta$ uses balls of radius $\eta$, and even the projections
to **either** coordinate admit this lower bound. The levels and
parameters are allowed to depend on the scale. The missing level
has distance at least $c\eta/\Lambda$ to the projection.

Choose $m$ minimally with $\tau^m\le1/\Lambda$, then
$\rho\asymp1/\Lambda$ and $L=\log\Lambda+O(1)$. Put
$n=\lceil\Lambda/L\rceil$. Now $n\rho=o(1)$, (8) holds and
$d_n=(\epsilon/8)(1+o(1))\rho^n$ lies between $c\eta/\Lambda$
and $\eta/2$. The missing band of [section 2](radius.md#2-actual-gaps)
gives the first level $H-d_n$, and the smallest attained height
in $[H-d_n,H]$ gives the boundary level. Both tubes contain the
exact fiber at $H$. Choose one point in each of its $2^n$ products.
Pairwise separations on each axis are at least $c\rho^{n-1}\ge
c\eta$ by the digit separation in [the fiber proof](mirrors.md).
An $\eta$-ball thus meets only boundedly many chosen points.

This rules out uniform polynomial bounds in $\log(1/\eta)$ on
these disjoint or boundary tubes. It does **not** rule out a
uniform bound by $\eta^{-u}$ for any particular $u>0$. The
[criterion for (H)](../2026-12-28-boundary-fibers/criterion.md)
involves a power bound on a larger class of tubes.
