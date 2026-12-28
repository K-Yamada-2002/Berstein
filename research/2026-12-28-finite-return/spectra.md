# Effective covers of the two paired spectra

Use the [determinant graph](simultaneous.md) for $N,A,T$.
Denote by $\mathcal L_N$ the finite $\Lambda_N$ values and
by $\mathcal M_N$ the joint suprema on two-sided streams with
the future and past relations of [the paired problem](../2026-12-28-double/graph.md).
There are finite rational lists at distance at most $\epsilon$
from the respective spectra which cover all their values below
$T$ to error $\epsilon$. The points on a list need not lie
below $T$. In particular for $N=1$ this gives bounds on the
distance to either classical spectrum throughout the conjectured
interval.

## The two-sided cuts are sufficient

Suppose the two-sided supremum is at most $T$. Both streams
use digits through $A$. At the cut with pasts $p,r$ the dual
relation gives
$$
             c+ar-dp-brp=0.
$$
Consequently at **all** zeros of $P_M$ on the square,
$$
               (cX+d)(1+rY)=(d+rb)(1+pX).
$$
Thus the chosen $D$ and the one at the actual futures differ
by at most a factor four. As long as the actual value is in
$$
       [\sqrt N/(4(A+1)),\,4(A+1)\sqrt N],
$$
it stays there. The rule advances the first stream only when
its actual value is at most $4\sqrt N$, increasing it by a
factor at most $A+1$. It advances the second only at values
at least $\sqrt N/4$, dividing by a factor at most $A+1$.
The partial derivative and entry bounds of the graph now
hold as in [the one-sided argument](simultaneous.md).

One can begin arbitrarily far to the left on both streams
with $D$ in this interval. Move the second cut back first,
making $D$ arbitrarily large, then move the first cut back
to the first crossing below $\sqrt N$. The backward factors
on either stream have size bounded away from one since the
fractions lie in $J$. Both backward distances tend to infinity.
Run the schedule from there. At a prescribed digit on one
stream, the number of preceding edges tends to infinity.
Each finite window there appears on a bi-infinite graph path
by compactness, retaining both past and future of that stream
at the digit. The other stream can shift, still obeying the
same bound everywhere. Allow also a sequence of digits with
heights tending to the supremum. Another limit yields the
entire supremum on a bi-infinite graph path. The converse
holds by both projective relations.

## Finite weighted graphs

Use a radius $b$ in edges and at each middle edge truncate the
height on its stream by setting both free tails to zero outside
that window. By (1) of the [return estimate](coding.md) the
error is at most $2^{3h+2-b/2}$ using $b$ edges on each side.
Choose $b$ to put this below $\epsilon$. Take the graph on
overlapping blocks of $2b$ edges, with each edge a legal path
of $2b+1$ edges weighted by the rational truncated height.
Read entire graph edges including endpoints in each overlap.

* For $\mathcal M_N$, list each weight $w$ occurring on an
  edge of a bi-infinite path with no weight above $w$. This
  is a reachability test from and to cycles in the graph with
  weights at most $w$. Each such path has true supremum within
  $\epsilon$ of $w$. Conversely the truncated supremum of
  every eligible path occurs on an edge since the list of
  weights is finite.
* For $\mathcal L_N$, list each weight $w$ occurring on a
  cycle with no weight above it. Along a right-infinite path
  the largest weight visited infinitely often occurs on such
  a cycle after all larger weights have ceased. For any
  $\Lambda_N(x)\le T$ use eventual graph entry. Truncation
  affects its limsup by less than $\epsilon$. Conversely the
  periodic repetition of a listed cycle yields a joint
  limsup within $\epsilon$ of its largest weight, by
  unimodular reduction at the cut.

In particular an open interval absent from $\mathcal L_N$
can be certified on every compact subinterval by finite tests.
For the distance on a fixed compact range one can take $T$
larger than the range by a known upper bound on that distance.
For example $x=[0;\overline{1}]$ has finite joint limsup:
a rational fractional linear map of a quadratic irrational
is quadratic irrational. Alternatively, from
$|x-p/q|\ge1/(4q^2)$ for this $x$ (multiply by the conjugate
factor in $x^2+x-1$ for approximations within one), one gets
$|Nx-p/q|\ge1/(4Nq^2)$ and hence a ceiling $4N$ by the
convergent formula. These lists give distance approximations
even without deciding membership at exact levels.

For $N=1$, unimodular changes preserve eventual CF tails
and the identity matrix allows identical streams. In particular
$\mathcal L_1=L$ and $\mathcal M_1=M$. Also $d_1(t)=d(t)$ for
the one-arm dimension of the ordinary two-sided sublevel:
one inequality follows by taking futures of sublevel words,
the other from the lower lists of (8) and their bi-infinite
realizations. Thus the finite-return estimate computes this
ordinary dimension as well.
