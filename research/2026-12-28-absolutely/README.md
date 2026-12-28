# Upper and lower densities of the variation of arm dimension

28 December 2026. Base `3d48c07afbeb2562f1ce63e6c1deed59251b11fb`.
This is a proposed analytic proof. It covers the conjectured
interval and leaves the possibility of individual gaps open.

For a bilateral sequence of positive integers let
$$
 h_i=a_i+[0;a_{i+1},a_{i+2},\ldots]+[0;a_{i-1},a_{i-2},\ldots],
 \qquad H=\sup_i h_i .
$$
Let $d(t)$ be the Hausdorff dimension of the set of
$[0;a_1,a_2,\ldots]$ from sequences with $H\le t$.
Use $\nu$ for the Stieltjes measure of this nondecreasing
function. This is **arm dimension**. The dimension of a
sublevel of the Lagrange spectrum itself is a different quantity.

## Theorems

1. **For every compact interval in $(4,\infty)$**, for some
   $p>1$ on that interval,
   $$
       d\in W^{1,p},\qquad d(b)-d(a)=\int_a^b d'(x)\,dx.
   $$
   There is a subset of Hausdorff dimension strictly below 1
   outside which the upper pointwise Lipschitz constant is finite.
2. Let $J$ be any compact interval in $(4.082,4.52173)$,
   including $[4.1,4.52]$. Fix $0<r_0\le1$ small enough that
   $J+[-r_0,r_0]\subset(4,5)$. Let $U(x)$ and $V(x)$ be the
   supremum and infimum over both signs and all $0<r\le r_0$
   of the nonnegative quotients
   $$
                          \frac{d(x\pm r)-d(x)}{\pm r}.
   $$
   Then, for some $p>1,\ q>0$,
   $$
        \int_J U^p\,dx+\int_{J\cap M} V^{-q}\,dx<\infty,
        \qquad
        \dim_H\{x\in J\cap M: V(x)=0\text{ or }U(x)=\infty\}<1.
   $$
   In particular, outside this exceptional set **each point**
   $x\in J\cap M$ has two-sided bounds
   $$
             c_x |r|\le |d(x+r)-d(x)|\le C_x |r|
                           \qquad(0<|r|\le r_0)
   $$
   with $0<c_x\le C_x<\infty$. Differentiability at every such
   point is not asserted. The exceptional set can contain points
   of interest, including $4.1$, where
   [the derivative vanishes](../../theory/verified/grid-pressure.md#7-consequences-and-further-exact-replay-at-41).

The exponents are small. They control the size of exceptional
sets and allow inverse moments. We do not obtain a numerical
lower bound on $d'$ throughout the conjectured interval.

## Consequences in the second range

Let $S=\operatorname{supp}\nu$ within $(4.082,4.52173)$.
By [the principal component proof](../2026-12-28-components/support.md)
we have $S\subset L\subset M$. By part 2 and differentiation
almost everywhere, $d'>0$ almost everywhere on $M$ in this range.
Thus $\nu$, Lebesgue measure restricted to $S$, to $L$, and to
$M$ are mutually absolutely continuous here. More quantitatively
for any Borel set $E\subset J$,
$$
 c_J |E\cap M|^{1+1/q}\le\nu(E)\le C_J |E\cap M|^{1-1/p}.
$$
For the lower inequality, on $M$ use Hölder on
$1=(d')^{q/(q+1)}(d')^{-q/(q+1)}$ and the inverse moment.
These powers are qualitative. An estimate on **all Borel sets**
is useful even when there are stronger powers for intervals.

The change of parameter $x\mapsto d(x)$ is bi-Lipschitz on
countably many pieces covering $M\cap J$ up to a set of
Hausdorff dimension strictly below 1. Indeed split $J$ into
intervals shorter than $r_0$, then use $V\ge1/k$, $U\le k$.
The image of the exceptional set also has dimension strictly
below 1. For a set of dimension $s<1$, the $L^p$ derivative
gives an image dimension bound $ps/(p-1+s)$ by applying
Hölder to disjoint interval covers. More explicitly for
$0<z<1$ and disjoint intervals $J_i$,
$$
 \sum_i |d(J_i)|^z\le
  \|d'\|_p^z
   \left(\sum_i |J_i|^{z(p-1)/(p-z)}\right)^{1-z/p}.
$$
Take $z>ps/(p-1+s)$, merging overlapping cover intervals,
which does not increase the sum in parentheses. In particular
$d$ preserves the dimension of every subset of $M\cap J$
whose Hausdorff dimension is sufficiently close to 1.

Since the spectra are closed in this range, Berstein on
$[4.1,4.52]$ is equivalent to **any** of the following
statements there.

* $d'>0$ almost everywhere with respect to ordinary length
  on the entire interval.
* The integral of $V^{-q}$ over the **entire** interval is
  finite for some $q>0$.
* The set of points with $V=0$ in the **entire** interval has
  Hausdorff dimension less than 1.

Necessity uses the theorems on $M$. Sufficiency follows since
an open interval missing $L$ is disjoint from $S$ and $d$ is
constant there. This distinction is essential. An integral
over $M$ alone cannot rule out even a single small open gap.


## Proof map

* [Word bounds](words.md) use independent one-site extremal
  exteriors. They include a pressure gap for arbitrarily large
  finite alphabets and a **fixed-length** upper bound on the
  pressure difference by the mass of a convolution.
* [Slopes](slopes.md) and [smoothing](smoothing.md) give
  power savings in $L^1$ for the high frequencies of finite
  word pairs, also with prescribed end conditions and under
  smooth coordinate changes.
* [Moving the cap](diagonal.md) treats the case where the
  threshold depends on the point of evaluation. A short
  interface localizes the dependence on arbitrarily long
  remaining words. Taking a supremum over those lengths and
  nearby thresholds gives the [upper theorem](upper.md).
* [Safe words on both sides of a marker](lower.md) give
  one-sided lower density bounds at all sufficiently fine
  scales on a large compact set. A common coarse contribution
  survives changes of threshold because every safe prefix
  can be followed by an independently safe suffix.
* [The exceptional set](typical.md) uses a uniform bound on
  the duration of failed attempts. This controls both the
  dimension of points never reached and the integral of
  negative powers of the lower increment ratio.

## Inputs, relation to other proposals and replay

The initial proof of local absolute continuity and positivity
in the ternary regime was proposed in
[PR 132](https://github.com/K-Yamada-2002/Berstein/blob/c171e27885395a2f070b958e0f447074af4b316b/research/2026-12-25-revisable/periodic/README.md)
and [PR 133](https://github.com/K-Yamada-2002/Berstein/blob/e0c2633d757ca630529bfbbdbd02fd6ddf4aea9f/research/2026-12-25-revisable/positive/README.md).
Our slope estimate uses the same finite paired-denominator
argument, and the two cuts build on that positivity proposal
via [the later slice argument](../2026-12-28-slices/checks.md).
The averaging idea also appears in the
[fixed-system estimate](../2026-12-28-slices/renewal.md)
inspired by [Algom, Rodriguez Hertz and Wang](https://arxiv.org/abs/2609.36035).
The proof here needs no periodic-sum limit, differentiated
pressure identity, spectral gap or quantitative renewal input.
It gives no verification of the translation modulus of the
derivative or the proposed profile at $4.1$. No external PR
programs were run.

The upper theorem uses only the binary pressure input from
the repository. The lower theorem uses the cut counts and
comparisons linked in [typical.md](typical.md). On the base
listed above, with upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`
unchanged, the following input replays and integer comparisons
passed using Python 3.12.2. They verify only the indicated finite
ingredients. The proofs of the estimates and limiting passages
are analytic.

```sh
sa=research/2026-12-28-slices
m=research/2026-12-28-components
set -eo pipefail
p=theory/verified
ip="$p/2026-12-27-pressure-support"
python3 -BS "$sa/guards.py" | diff -u "$sa/guards.json" -
python3 -BS "$m/four.py" | diff -u "$m/four.json" -
python3 -BS "$ip/check_independent.py" | diff -u "$ip/independent.json" -
python3 -BS "$p/check-binary-pressure.py" | diff -u "$p/binary-pressure.json" -
python3 -BS - <<'PY'
for a,b,c in ((4,7,55),(8,17,44),(1,2,47),(3,7,40)):
    assert a**11 * 100**10 < b**11 * c**10
print('All four comparisons and four input receipts agree.')
PY
```

The next question for the conjecture is how to control an
individual missing interval. A bound on the inverse moment over
the ambient interval without assuming membership in $M$ would
suffice. Neither the exceptional dimension estimate inside $M$
nor compactness of the spectra supplies this step.
