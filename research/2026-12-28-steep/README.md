# Zero and infinite slopes at all rationals of denominator at most ten

28 December 2026 UTC. Base `14463e2d61da4e478dee9f3e724f7e512ad4f987`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
This is a proof proposal with two integer replays of the finite inequalities.

For the two-sided shift $X_t=\{H\le t\}$ on positive digits,
$H=\sup_{i\in\mathbb Z} h_i$, $h_i=a_i+[0;a_{i-1},\ldots]+[0;a_{i+1},\ldots]$,
write $d(t)$ for the Hausdorff dimension of its one-sided fractional
projection. Use the ordinary function on both sides of each point,
including at $4.1$. For $r>0$ put
$$
 I_-(q,r)=d(q)-d(q-r),\qquad I_+(q,r)=d(q+r)-d(q).
$$

**Proposition.** At each reduced rational of denominator at most ten
in $[4.1,4.52]$ both quotients $I_\pm(q,r)/r$ have the same limit
in $[0,\infty]$, given in the last column. In fact there is a
$\xi>0$ such that

* in each row marked $0$, $I_-+I_+\ll r^{B+\xi}$,
* in each row marked $\infty$, $I_-,I_+\gg r^{B-\xi}$.

Constants can be chosen uniformly for this finite list. Write
$\delta$ for the Hausdorff dimension of the exact central pairs
$(x,y)$ with $a_0+x+y=H=q$ (empty dimension zero), and
$\delta_2$ for the supremum from [finite families with exits](../2026-12-28-rational-growth/families.md).
The certified inequalities behind $B=2s_*-D_*$ are
$d(q)>s_*,\ \delta<D_*$ in the zero rows and
$d(q)<s_*,\ \delta\ge\delta_2>D_*$ in the infinite rows.

| $q$ | $s_*$ | $D_*$ | $B$ | slope |
|---|---|---|---|---|
| $41/10$ | .645 | .270 | $51/50$ | $0$ |
| $37/9$ | .656 | .360 | $119/125$ | $\infty$ |
| $33/8$ | $19/29$ | .310 | $2901/2900$ | $0$ |
| $29/7$ | .662 | .449 | $7/8$ | $\infty$ |
| $25/6$ | .668 | .358 | $489/500$ | $\infty$ |
| $21/5$ | .674 | .435 | $913/1000$ | $\infty$ |
| $38/9$ | .678 | .388 | $121/125$ | $\infty$ |
| $17/4$ | .674 | .318 | $103/100$ | $0$ |
| $30/7$ | .683 | .444 | $461/500$ | $\infty$ |
| $43/10$ | .680 | .340 | $51/50$ | $0$ |
| $13/3$ | .690 | .470 | $91/100$ | $\infty$ |
| $35/8$ | .696 | .404 | $247/250$ | $\infty$ |
| $22/5$ | .698 | .474 | $461/500$ | $\infty$ |
| $31/7$ | .700 | .510 | $89/100$ | $\infty$ |
| $40/9$ | .702 | .416 | $247/250$ | $\infty$ |
| $9/2$ | .701 | .366 | $259/250$ | $0$ |

In particular **even pointwise** $7/8$-Hölder control fails at
$29/7$. On every neighborhood there, $d$ fails to be in $W^{1,8}$,
since an absolutely continuous representative with derivative
in $L^8$ would give that estimate by Hölder's inequality.
The [general positive result](../2026-12-28-absolutely/README.md)
gives local membership for some $p>1$. At $31/7$ a **single**
finite paired family has projected dimension above $1/2$.
This has a [consequence for differences of its exact arms](difference.md).

## Proof and scope

1. [Graph construction, closure and pressure](graphs.md). The
   zero rows need a cover for *approximate* marks. The infinite
   rows include exits valid for independent choices of arms.
2. [Conversion to both increments](variation.md). The slope
   assertion uses word estimates and the finite inequalities alone.
3. [Parameters, checks and replay](checks.md), including a
   second calculation with weights on only one side of a pair.

For each infinite row we also have $\delta_2=\delta$ by the
[exit thresholds](../2026-12-28-rational-growth/families.md#3-when-all-the-dimension-can-exit),
so both increments are $r^{2d(q)-\delta+o(1)}$ by the
[rational estimates](../2026-12-28-rational-growth/README.md).
For sharper results at two zero rows see
[$4.1$](../2026-12-28-tangent/README.md) and
[$4.3$](../2026-12-28-rational-variation/README.md).

None of these pointwise tests rules out nearby open gaps. An
unresolved question is whether a neighborhood of $29/7$ admits
a lower increment bound at **every center and every sufficiently
small width**, even with a much larger exponent. Such a bound
would give a spectral interval by the [support criterion](../2026-12-28-components/README.md).
