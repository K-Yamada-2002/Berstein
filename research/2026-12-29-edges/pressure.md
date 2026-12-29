# Rational certificates for the dimension tests

Use $I=[1/4,4/5]$. It is invariant under each $F_d(r)=1/(d+r)$
for $d=1,2,3$, and the three images are disjoint. For a digit
graph define the positive operator
$$
 (L_s v)_i(r)=\sum_{i\xrightarrow{d}j}(d+r)^{-2s}v_j(F_d(r)).
$$
All graphs tested here are strongly connected and deterministic
on digits from each source. Write $f_n=L_s^n\mathbf 1$. Each path
of length $n$ contributes $(q_n+r p_n)^{-2s}$ where $p_n/q_n$ is
the finite continued fraction with initial zero and the path's
digits. This follows by multiplying the one-step factors.
Here $0\le p_n\le q_n$.

## Strict tests

If $f_n$ decreases to zero exponentially in the uniform norm, the
dimension is strictly below $s$. The actual continued fraction
cylinders have lengths comparable to $q_n^{-2}$ by determinant
one in absolute value. Since $q_n\le4^n$, the same exponential
upper bound with a slightly worse base holds for some smaller
exponent. Cylinder covers prove the claim.

If instead some $N$ has $f_N>1$ everywhere, the dimension is
strictly above $s$. By compactness the same holds at some larger
exponent $t$. Starting at any fixed $r\in I$, choose successive
$N$-edge paths with probabilities proportional to their weights
at $t$, updating $r$ at each digit. The probability of a cylinder
of length a multiple of $N$ is at most $q_n^{-2t}$ since the
normalizations divide by numbers greater than one. The same bound
up to a fixed factor holds at other lengths. At the first length
for which cylinder diameter is below a given scale, diameter is
also bounded below by a positive constant times that scale.
The disjointness for incomparable prefixes and determinism imply
that an interval of that scale meets boundedly many such cylinders.
Consequently the resulting probability measure proves the
dimension lower bound by summing over any cover.

Both criteria apply to a positive continuous vector $v$ with
$L_s v<v$ or $L_s v>v$ respectively, by comparison with constants
and iteration with a uniform strict factor. The dimension from
any vertex is the same since finite paths joining vertices act by
bi-Lipschitz maps.

## Interpolation from above

For the elimination test take $s=7/11$. Every component of $f_n$
is convex, term by term in the path formula. Use the uniform grid
of $m+1$ points of $I$ with spacing $\eta=11/(20m)$. At grid
point $r$ replace the evaluation of $f_n$ at $y=F_d(r)$ by the
linear interpolation from the two surrounding grid points.
For barycentric coordinate $z$ this gives two coefficients
$y^{14/11}(1-z)$ and $y^{14/11}z$.
Round them upwards to form a finite nonnegative matrix $P$.
By convexity the vector of samples of $f_{n+1}$ is bounded above
by $P$ applied to the samples of $f_n$.

[pressure.py](pressure.py) rounds $2^{31} y^{14/11}$ upwards
by comparing eleventh powers using integers, then rounds the
two coefficients upwards. Starting with a constant positive
integer vector it rounds each application upwards. If the
rounded image of some vector is strictly less at every entry,
$Pv<v$ for that vector. Thus the samples and then, by convexity,
the entire functions decay exponentially. The loop limits can
only leave a graph for further testing. The primary elimination
uses $m=12$, with $m=48$ also used in the inclusion descent.

## Interpolation from below

[The cross-check](cross.py) uses a separate consequence of the
same formula for $f_n$. For one component $f$ put $\gamma=14/11$.
On a segment $[l,l+\eta]$,
$$
 \max f''\le\frac{\gamma(\gamma+1)}{(1+l)^2} f(l),\qquad
 f(l)\le(1+\eta/(1+l))^\gamma f(r)
$$
for every $r$ there. Both inequalities follow termwise from
$p_n\le q_n$. With $\eta\le1/10$ the first bound is less than
$8 f(r)$ even after multiplying by the second factor. The linear
interpolation error is at most $\eta^2\max f''/8$. Hence the
interpolant divided by $1+\eta^2$ is a lower bound.

Use this divisor in the matrix, rounding weights downwards at
scale $10^{12}$. A positive vector with strict increase after
rounding down implies exponential growth of the minimum of the
samples. Since $f_n$ is decreasing in $r$ and the last endpoint
is sampled, some $f_N$ is everywhere greater than one. The
grids $m=16,48,144$ certify 29, 27 and 3 graphs respectively.
All 59 pass this independent lower test.

## Polynomial signs

For sharp numerical brackets use the positive polynomials and
[certified coefficient and remainder bounds](../2026-12-20-fiber/transfer.py)
from the [previous transfer calculation](../2026-12-20-levels/README.md).
The variable is $x=1-2r$, so $|x|\le3/5$. In a term of $L_s$
the prefactor is $(2/(h-x))^{2s}$ with $h=2d+1$, and the
transformed variable is $1-4/(h-x)$. Expanding the proposed
polynomial gives precisely the binomial translation and signed
terms in `transfer.verify`. The positivity test bounds all
nonconstant terms of $v$ by their absolute coefficients. For
$L_s v-v$ the constant term of the desired sign must dominate
the absolute values through degree 66 on this interval plus
the rigorous tail. The iterates in `propose` are merely a
deterministic way to produce the integer coefficients.

Use degree 14 and 35 iterations to certify lower bounds at
$7/11$ for the minimal graphs and upper bounds at $16/25$ for
$D,E$. Use degree 34 with 85 iterations for the brackets of
length $10^{-13}$ at $A,B,C$. In particular
$$
 d(B)<0.63685778401830,\qquad
 \max(d(D),d(E))<0.6400<d(C).
$$
The numerical comparisons are with actual finite rational bounds,
as in [the record](report.json).

## Strict decrease in a proper subgraph

Consider the optimizer $C$. At its dimension
$s$, $\max_{i,r}f_n(i,r)$ is between 1 and a uniform constant.
Indeed the maximum cannot be below 1 by the upper test. To see the
upper bound, from every vertex there is a path of a bounded common
length $k$ to the vertex maximizing $f_n$,
since 16 has a 2-loop and can reach and be reached from every
vertex. The variation in $r$ costs a factor at most $2^{2s}$.
Thus a sufficiently large maximum would give $\min f_{n+k}>1$,
contrary to the lower test.

If an edge of $C$ is missing, a path in $C$ of some fixed length
$k'$ from each vertex can be made to use it. The contribution of
such a prefix to $f_{k'+n}$ is bounded below uniformly in $n$,
using the same common-length access bound and $\max f_n\ge1$
to give $\inf_n\min f_n>0$. Therefore the operator for paths
avoiding that edge for $k'$ digits, applied to $f_n$, is bounded
above by $(1-\epsilon)f_{k'+n}$ for a uniform $\epsilon>0$.
Iterate this inequality using positivity. The smaller graph has
exponential decay at $s$ and hence strictly smaller dimension.
This proves uniqueness of the upper plateau optimizer, while the
lower plateau already has a single eligible graph.
