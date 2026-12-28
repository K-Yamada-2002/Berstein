# Paired tails at 4.3 and the sharp cost of mixing arms at 4.1 and 4.3

28 December 2026 UTC. Proposed proofs with exact arithmetic
checks. Neither the paired gap nor the restrictions on mixing
are gaps for the ordinary spectra.

## 1. The paired gap

Let $\mathcal L_N$ consist of the finite values
$\max(\lambda(x),\lambda(Nx))$ and $d_N(t)$ be the Hausdorff
dimension of the corresponding sublevel of irrationals. Write
$\mathcal M_N$ for the [two-sided version](../2026-12-28-double/graph.md).
For $N=100$ the complementary interval containing $4.3$ has the
same endpoints in both spectra:
$$
 \begin{aligned}
   A&=4.2999388905843788790481845216851432633134\ldots,\\
   B&=4.3000522199394054766674430234978886114655\ldots,\\
   [A,B]\cap\mathcal L_{100}&=[A,B]\cap\mathcal M_{100}=\{A,B\}.
 \end{aligned}
$$
The [exact endpoints](joint.md) use periods in the same
quadratic field. At $B$ there is a single high position on
one stream. We give the four possible orientations there and
a construction attaining both endpoints.

Let $D$ denote one fractional arm of words attaining maximum
$4.3$ at the central digit. With $\delta=\dim_H D$ we obtain
$$
       d_{100}(t)=\delta\quad(A\le t\le B),\qquad
       \delta-d_{100}(A-r)\asymp r^{2\delta}
                         \asymp d_{100}(B+r)-\delta .
$$
This is the whole constant interval. For $A\le t<B$ the
corresponding sublevel, up to unimodular changes of variable,
**equals** $D$ up to the same changes. Here
$0.316859440881258<\delta<0.316859440881259$ by the
[earlier dimension calculation](../2026-12-28-rational-variation/README.md).
See [the saturation and dimension proof](gain.md).

## 2. Mixing two different representations

Now take either $q=4.1$ or $4.3$, use its own $D$ and its
own lower paired endpoint $A$. Take the left arm and the right
arm of two independently chosen representations in the marked
fiber, with a central 3. The possible central heights are
$T=3+D+D=q+D-D$. Call the subset with a maximal center $S$.

* Every noncentral height is strictly below $A$, and the
  supremum is sharp even with prescribed compatible initial
  words on both arms.
* The components of the complements containing $A$ are
  $(V,U)$ for $T$ and $(L,U)$ for $S$. Both ends in each
  case belong to the respective set. Moreover
  $S\cap[L,\infty)\subset L_3\cap M_3$.
* At $4.3$, $2.08255\cdot10^{-25}<V-L<2.08256\cdot10^{-25}$.
  The last independent combination before the gap fails
  maximality at another digit. The corrected endpoint $L$
  has a strictly maximal center.

| $q$ | $L$ | $A$ | $U$ |
|---:|---:|---:|---:|
| $4.1$ | $4.099014373787601\ldots$ | $4.099065623213021\ldots$ | $4.099070099411539\ldots$ |
| $4.3$ | $4.299470380822186\ldots$ | $4.299938890584378\ldots$ | $4.299954565371841\ldots$ |

At $4.1$, $V=L$. See [the exact mixtures and proof](mixed.md).
These restrictions apply only to arms selected from the
fixed equality fibers. There is no exclusion of other witnesses.

## 3. The dimension of the constrained sums

Write $T(c)$ for combinations whose heights away from the
center are at most $c$, and
$$
 f(c)=\dim_H\{z:\lambda(z)\le c,\ \lambda(100z)\le q\}.
$$
For each open $I$ meeting $T$ and $c\le A$ sufficiently close
to $A$ depending on $I$,
$$
 \dim_H(I\cap T(c))=\dim_P(I\cap T(c))=2f(c),\qquad
            \delta-f(A-r)\asymp r^{2\delta}.
$$
On the other side of the restricted gap,
$\dim_P(S\cap(-\infty,A))<2\delta$. The
[proof](dimension.md) bounds the dimension lost if no long
binary part of a path can be used to replace its earlier
history. It then applies the dimension theorem for smooth
images of products of regular Cantor sets. In particular the
nearby mixtures give positive-dimensional subsets in the two
ordinary spectra. Since $2\delta<1$, this argument leaves
interiority open.

## Replay

```sh
set -eo pipefail
d=research/2026-12-28-double-430
python3 -BS "$d/gap.py" | diff -u "$d/gap.json" -
python3 -BS "$d/arms.py" | diff -u "$d/arms.json" -
```

[Sources, checks and limitations](experiments.md). The next
unresolved question for Berstein is how to leave these restricted
arms while covering every height in a neighborhood.
