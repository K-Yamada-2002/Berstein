# Local gap estimates, including nonseparable maps

This analytical proposal is independent of the finite [classification](README.md).
It extends the [binary smooth sum argument](../2026-12-28-slices/binary.md)
in three directions. The two arms can be different, the height can
depend nonlinearly on the pair, and the estimate scales with the
length of **any** test interval. Its constants are existential.

## Statement

Take two finite strongly connected directed graphs on bounded
positive continued-fraction digits. Use right resolving graphs
(the next digit determines at most one edge at each state), with
a self-loop at a base vertex in each graph. Let $K_i$ be the
fractional tails read from any specified vertex on side $i$,
and $d_i=\dim_H K_i$. Assume $d_1+d_2>1$. Consider
$$
 P=F(K_1\times K_2),\qquad
 0<c\le|\partial_i F|\le C,\quad
 |\nabla F(x)-\nabla F(y)|\le C |x-y|^\beta
$$
on the square $[0,1]^2$, with fixed $0<\beta\le1$. Constants
below can depend on these bounds and graphs, uniformly over
the vertices. The two copies of [the 9-word model](README.md)
satisfy the hypotheses by the graph check and inclusion of the
[binary system](../2026-12-28-bands/local.md#two-free-arms).
The same holds with [cp35](../2026-12-21-transfer/README.md)
on one or both sides.

**Proposition.** There are $0<s<1$ and $A<\infty$ such that on
every interval $I$ of length $0<R\le1$, the components of
$I\setminus P$ satisfy
$$
                      \sum_U |U|^s\le A R^s.                 \tag{1}
$$
Components truncated at the edges of $I$ are included. At any
$t\in P$ the proportion of $P$ in $[t-R,t+R]$ is bounded below
uniformly for $0<R\le 1$. For each $\epsilon>0$ and each map,
off a subset of $P$ of Hausdorff dimension strictly below 1,
$$
 d_1+d_2-1-\epsilon\le
 \dim_H(F^{-1}(t)\cap(K_1\times K_2))\le
 \overline{\dim}_B(F^{-1}(t)\cap(K_1\times K_2))\le
 d_1+d_2-1+\epsilon.                                      \tag{2}
$$
In particular the middle dimensions equal $d_1+d_2-1$ at
Lebesgue almost every $t$ of the image.

### Uniform smoothing

Every vertex has the same dimension on a given side, by
prepending a connecting word. The upper box dimensions also
equal $d_i$. One justification is the
[continuant proof](../2026-12-28-components/support.md#1-dimension-facts),
applied to the shift whose words are labels of paths in the
graph. Any path has a two-sided extension, and the finite union
of vertex sets has the same dimension as any one.

Choose $0<D_i<d_i$ with $D_1+D_2>1$. For each side take a fixed
equal even length family of loops at the base with
$\sum_w(\min |F_w'|)^{D_i}>1$, where $F_w$ denotes composition
of $x\mapsto 1/(a+x)$ along $w$. Use the corresponding normalized
probabilities on blocks. This is the
[loop construction](../2026-12-28-slices/marked.md#uniform-finite-background-choices),
using the self-loop to equalize the two joining lengths and
retaining distinct labels. Take long enough blocks so that each
family has at least two branches. Denote the independent laws by
$\mu_i$. At a first stop at cylinder length $\le h$, the actual
length is comparable to $h$ and the probability is at most $h^{D_i}$.

First take $f(x)+g(y)$ with the hypotheses of the
[renewal estimate](../2026-12-28-slices/renewal.md). Its proof works
for these two different block systems. The first law alone is
used in the renewal theorem and has the same verification of
nonlinearity by distinct reversed periodic words. The second arm
only needs the stopping, rescaling and ball estimates. In the
final display on averaging slopes use $T^{-D_1}$ for the inner
average and $T^{1-D_2}$ for the outer integral, giving
$T^{1-D_1-D_2}$ in place of $T^{1-2D}$. Thus, for a fixed
Schwartz kernel $\psi$ with transform supported away from zero
in a compact annulus, the convolution of the law with
$\psi_L(x)=L\psi(Lx)$ has $L^1$ norm $O(L^{-\omega})$ for
$L\ge1$ and some $\omega>0$. The external analytic input is as
in that proof, in particular
[Algom, Rodriguez Hertz and Wang, Theorem 3.1](https://arxiv.org/pdf/2306.01275v2#page=33)
with the mixed-norm contour estimate there.

For a general $F$ fix $1/(1+\beta)<a<1$. Stop both arms at
$h=L^{-a}$. On each product linearize $F$ at one point, with
uniform error $O(h^{1+\beta})$. Translating the kernel costs
$O(Lh^{1+\beta})$ in $L^1$. After division by $h$, the affine
approximation composed with the cylinder maps is a constant
plus a sum of two one-variable maps of the preceding class.
Indeed the cylinder derivatives have size comparable to $h$,
and $|F_w''|\le 2|F_w'|$. Hence the bound for the actual law is
$$
                  O\big(Lh^{1+\beta}+(Lh)^{-\omega}\big).
$$
This is a negative power. Averaging over products uses their
probabilities which sum to one. The estimate remains uniform
after any two further initial cylinders with comparable widths
and rescaling by that width, since the normalized map satisfies
the same $C^{1,\beta}$ bounds up to fixed constants.

Dyadic summation and the kernel derivative argument in the
renewal estimate now give an $L^1$ translation modulus $O(r^\gamma)$
for some $\gamma>0$ for the density. Consequently the
[compact slice lemma](../2026-12-28-slices/compact.md) holds
for the present maps whenever the product image is normalized
into the interior of $[0,1]$. In its proof the only changes are
$w_A\le h^{D_1+D_2}$ and the final mass bound
$2h^{D_1+D_2-1-\zeta}$. The proof of the limiting measures uses
only continuity of the height and the nested product partitions.
Fix $0<\zeta<D_1+D_2-1$.

### Restarting on an arbitrary interval

Write $I$ as a closed interval. There are two cases.

* If its closed middle half misses $P$, register the open middle
  half as empty. Restart in the two closed outer quarters.
* Otherwise choose any point in the middle half with a witness
  in $K_1\times K_2$. Follow both prefixes to scale $c'R$
  and append paths of bounded length back to the two bases.
  The resulting two cylinders have lengths comparable to $R$
  by distortion and finite branching. Choose $c'>0$ so small
  that the entire product image lies in the interior of $I$.
  Normalize $I$ to $[0,1]$ and install the two independent
  loop laws there. Keep the compact set given by the lemma
  and restart in its rejected dyadic intervals.

At each restart the sum of relative $s$ powers of the intervals
to visit next is at most a uniform $\theta<1$. Indeed take $s$
at least the exponent in the compact slice lemma and sufficiently
close to 1 that $2\cdot4^{-s}<1$. This choice is uniform even
though the chosen prefix lengths are unbounded. In the second
case the compact set has measure at least a fixed positive
fraction of $R$. This proves the asserted lower density at
points of $P$ by centering $I$ there, with a smaller concentric
interval for the largest radii.

All registered intervals lie off $P$. The sum of their $s$ powers
over the entire tree is at most $R^s/(1-\theta)$. The paths that
never stop have Hausdorff dimension at most $s$ by the geometric
estimate on each generation. There are just countably many
dyadic endpoints to account for. Thus each gap of $I\setminus P$
is filled up to a null set by registered intervals inside it.
Subadditivity gives (1). Each kept height has a slice of dimension
at least $D_1+D_2-1-\zeta$, since the fixed cylinders act
bi-Lipschitzly. Taking $D_i$ close to $d_i$ and $\zeta$ small
proves the lower bound of (2), allowing $s$ to depend on the
tolerance.

For the upper bound cover the product by mesh-$h$ squares at
dyadic scales. Each contributes to boundedly many mesh-$h$
height cells. The total number of incidences is
$O_\epsilon(h^{-d_1-d_2-\epsilon/2})$. Thus at most
$O_\epsilon(h^{-1+\epsilon/2})$ height cells meet more than
$h^{-(d_1+d_2-1+\epsilon)}$ squares by image. Sum over scales for
the limsup bound, reducing $\epsilon$ if needed. Countably many
tolerances give the almost-everywhere assertion.

### Local stability in measure

For $0<r\le R$ a gap of length $h$ in $I$ costs at most
$2\min(h,r)\le2h^s r^{1-s}$ in the outer $r$-neighborhood of $P$,
also for the two possible edge gaps. Thus
$$
 |I\cap(P_r\setminus P)|\le 2 A R^s r^{1-s}.                \tag{3}
$$
This bounds the error when replacing cylinders by their hulls
if the height error is at most $r$. For two maps in the fixed
class, if $\|F-G\|_\infty\le r$, the symmetric difference of the
two images in $I$ has length at most $4 A R^s r^{1-s}$.
This bound depends on the size of the change in values only.
The [configuration space argument](components.md) uses (1) and
(3) at different slopes. Neither proves a common interval.
