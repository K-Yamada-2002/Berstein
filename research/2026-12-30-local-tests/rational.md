# What finiteness alone gives at a rational height

Prescribe two *finite directed graphs of legal continuations*
after $U,V$, with $s_1,s_2$ states. All labels here are single
ternary digits. Suppose $R\le4$ in the [notation of the test](eight.md).
For the equation at a central 3 with rational height $t=P/q$,
an additional
$$
    n> C s_1s_2\,q^2\sum_{g\mid q^2}\frac1g
$$
digits on each arm suffice: if there are legal extensions of
these lengths for which free ends in $J=[1/4,4/5]$ can give the
exact equality, there are actual legal infinite tails giving it.
The constant is absolute. The graph condition concerns tails from
the two specified initial vertices. It only gives a marked maximum
when the remaining height bounds are ensured separately, for
instance if the two arms are freely available within a fixed
safety margin.

Here are details following the [balanced rational search](../2026-12-14-balanced-rational/README.md).
Read the extensions one digit at a time, always advancing the
smaller denominator. The ratio remains bounded by 4. Before either
side is exhausted we make at least $n$ transitions, each passing
the free-end test since the images of $J$ lie in $J$. At each
step write $u,v$ for the prefixes including $U,V$, and use
$$
 T=[v]^{-1}M[u],\qquad
 M=\begin{pmatrix}-q&P-3q\\0&q\end{pmatrix}.
$$
Up to sign its entries are determinants of a column of $[v]$
and the $M$-image of one of $[u]$. For the exact free-end fractions
$X,Y$ in the original two arms we have $Y=P/q-3-X$.
A column $(b,c)^t$ of $[u]$ satisfies $c\le d_u$ and
$|b-cX|\le1/d_u$ by unimodularity. The analogous bound holds
for $[v]$. The main terms cancel and the two horizontal errors
are parallel even after applying $M$ to one, so
$$
                  |T_{ij}|\le q(d_u/d_v+d_v/d_u)<5q .
$$
The determinant is $\pm q^2$. For first column gcd $g\mid q^2$
write the column as $g$ times a primitive vector of sup norm
$k\le5q/g$. There are at most $8k$ choices for this vector,
and, per sign, at most $1+10q/k$ second columns on the
corresponding affine lattice line. Summing gives the bound
in the assertion with, for example, $C=2000$.

A repeated matrix and pair of graph vertices give an infinite
path by repetition. Both arms grow. Otherwise one matrix factor
would stay fixed and the other become unbounded, inconsistent
with finite repetition and invertibility. At all prefixes along
the repetition the same free-end tests remain feasible, so the
nested cylinders give the equality by continuity. The rule for
choosing a side is needed only before repetition.

In particular, the [long false tests](failure.md) with the two
safe cp35 tails cannot persist at any fixed rational $t$.
At a sufficiently long extension their bracket gives the
free-end feasibility, while the resulting exact legal completion
would be globally safe by the same pads. This argument does
not assume a finite graph for all noncentral restrictions at
an arbitrary rational. The [sharp result at 4.1](eight.md) uses
such an additional reduction specific to that value.
