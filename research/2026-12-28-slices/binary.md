# Eventually binary representations and smooth sums

Two related applications of the argument. The notation for heights
is that of [the statements](README.md). Write $C_2$ for the full
continued-fraction set on digits 1 and 2 and $d_2=\dim_H C_2>1/2$.

## Prescribe both tails outside a finite word

Let $F_t^{(2)}$ denote the subset of $F_t^{*}$ where at most
finitely many digits are different from 1 and 2. Then
$$
             \dim_H F_t^{(2)}=\dim_P F_t^{(2)}=2d_2-1
                \quad\text{for Lebesgue a.e. }t\in J\cap M .
$$
For each positive tolerance the Hausdorff dimension of the set
of exceptions to the corresponding two-sided estimates is strictly
below 1. In particular the set of Markov values in $J$ with
**no** such representation has Hausdorff dimension strictly below 1.

For the lower bound in [the interpolation proof](marked.md)
use all binary words of a long even length instead of the graph
loops. They join any pad of 2s and give only heights below 4
in the new digits. For any $1/2<D<d_2$ the minimum-derivative
sum exceeds 1 for long lengths by the same argument as there.
The strict inequality $d_2>1/2$ follows also from the
[five-digit calculation](../2026-12-28-bands/local.md#two-free-arms).
Take $D$ close enough to $d_2$, then take $\zeta$ small. Apply
the compact set and restart proofs unchanged. For the upper
bound take each fixed pair of finite initial arms and center
digit. The possible pairs are in a bi-Lipschitz image of
$C_2^2$ of upper box dimension $2d_2$. Equality of the one-sided
box and Hausdorff dimensions follows from the
[shift argument](../2026-12-28-components/support.md#1-dimension-facts).
The grid count for the upper bound in [marked.md](marked.md)
therefore has exponent $1-\epsilon/2$ at worst for each such
choice. Take countable unions in exceptional Hausdorff dimension
and fiber packing dimension. An upper box bound on the whole
eventually binary fiber does not follow from this union.

One can contrast this assertion at almost every height with the
[special exact fiber at 4.1](../2026-12-20-fiber/README.md), where
even the smaller family with just the central 3 has dimension
greater than $.1433$. Here $2d_2-1<1/8$ since the sum of
$Q_w^{-9/8}$ on the 256 binary words of length eight is
less than $.983$ by [guards.py](guards.py). Taking products
gives exponential decay at dimension $9/16$ and hence at a
slightly smaller exponent. In particular the exact binary
fiber at $4.1$ is strictly larger in dimension than the
typical eventually binary one.

## Smooth sums of two independent binary sets

Consider
$$
                      A=f(C_2)+g(C_2)
$$
for $C^2$ functions on $[0,1]$ with fixed upper bounds on the
absolute values of their first and second derivatives and a
fixed positive lower bound on the absolute first derivatives.
There are uniform $c,\eta>0$ such that the number of bounded
complementary intervals of $A$ of size at least $r$ is
$\le c r^{-1+\eta}$ for $0<r<1$. In particular this applies
to the unscaled sum and difference.

Indeed, select one binary even block system as above. For a
point of $A$ choose a witness and stop **both** prefixes
in this block system at scale $2^{-k}$. The normalized image of
their product is within a constant times that scale of the point
in the original coordinates. Its law after rescaling is one
of the family in [renewal.md](renewal.md). Thus the flags of
[tree.md](tree.md) exist at *every* sufficiently fine scale,
with a fixed dyadic enlargement depending on the derivative
bounds. Use the three grids, after first translating the output
into a bounded region. No exceptional prefix count or recentering
step is needed. The [gap proof](gaps.md) with $M=S=A$ gives
the claim. The lower slice bound holds off a set of dimension
less than 1 for each tolerance by the same argument, and the
upper follows by the grid count. In particular the planar
slices at almost every point of $A$ have dimension $2d_2-1$.

It follows that the length of $A$ varies Hölder continuously
in the **uniform norm** within this family. Indeed a change
of at most $u$ in each map puts either sum within the other's
$2u$-neighborhood. The measure gained this way is $O(u^\eta)$
by the uniform gap estimate, including the two ends. The same
argument bounds the measure of the symmetric difference.
Replacing both Cantor sets by their outer cylinders of depth $n$
also incurs only $O(e^{-c' n})$ excess length. This is a rate
for the measure of the images, with no interval conclusion.
